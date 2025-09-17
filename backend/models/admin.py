"""
Admin model for MongoDB
"""
from datetime import datetime
from bson import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import os
from config.database import get_db

class Admin:
    """Admin model class"""
    
    def __init__(self, username=None, email=None, password=None, role='admin'):
        self.username = username
        self.email = email
        self.password_hash = generate_password_hash(password) if password else None
        self.role = role  # admin, super_admin
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.is_active = True
        self.last_login = None
    
    def to_dict(self):
        """Convert admin object to dictionary"""
        return {
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'is_active': self.is_active,
            'last_login': self.last_login
        }
    
    def save(self):
        """Save admin to database"""
        db = get_db()
        admin_data = self.to_dict()
        admin_data['password_hash'] = self.password_hash
        
        try:
            result = db.admin.insert_one(admin_data)
            return str(result.inserted_id)
        except Exception as e:
            raise Exception(f"Error saving admin: {str(e)}")
    
    def check_password(self, password):
        """Check if provided password matches admin's password"""
        return check_password_hash(self.password_hash, password)
    
    def generate_token(self):
        """Generate JWT token for admin"""
        payload = {
            'admin_id': str(self._id),
            'username': self.username,
            'role': self.role,
            'exp': datetime.utcnow().timestamp() + int(os.getenv('JWT_ACCESS_TOKEN_EXPIRES', 3600))
        }
        return jwt.encode(payload, os.getenv('JWT_SECRET_KEY'), algorithm='HS256')
    
    def update_last_login(self):
        """Update last login timestamp"""
        db = get_db()
        self.last_login = datetime.utcnow()
        try:
            db.admin.update_one(
                {'_id': self._id},
                {'$set': {'last_login': self.last_login}}
            )
            return True
        except Exception as e:
            print(f"Error updating last login: {e}")
            return False
    
    @staticmethod
    def find_by_username(username):
        """Find admin by username"""
        db = get_db()
        admin_data = db.admin.find_one({'username': username})
        
        if admin_data:
            admin = Admin()
            admin._id = admin_data['_id']
            admin.username = admin_data['username']
            admin.email = admin_data['email']
            admin.password_hash = admin_data['password_hash']
            admin.role = admin_data.get('role', 'admin')
            admin.created_at = admin_data['created_at']
            admin.updated_at = admin_data['updated_at']
            admin.is_active = admin_data.get('is_active', True)
            admin.last_login = admin_data.get('last_login')
            return admin
        return None
    
    @staticmethod
    def find_by_email(email):
        """Find admin by email"""
        db = get_db()
        admin_data = db.admin.find_one({'email': email})
        
        if admin_data:
            admin = Admin()
            admin._id = admin_data['_id']
            admin.username = admin_data['username']
            admin.email = admin_data['email']
            admin.password_hash = admin_data['password_hash']
            admin.role = admin_data.get('role', 'admin')
            admin.created_at = admin_data['created_at']
            admin.updated_at = admin_data['updated_at']
            admin.is_active = admin_data.get('is_active', True)
            admin.last_login = admin_data.get('last_login')
            return admin
        return None
    
    @staticmethod
    def find_by_id(admin_id):
        """Find admin by ID"""
        db = get_db()
        try:
            admin_data = db.admin.find_one({'_id': ObjectId(admin_id)})
            
            if admin_data:
                admin = Admin()
                admin._id = admin_data['_id']
                admin.username = admin_data['username']
                admin.email = admin_data['email']
                admin.password_hash = admin_data['password_hash']
                admin.role = admin_data.get('role', 'admin')
                admin.created_at = admin_data['created_at']
                admin.updated_at = admin_data['updated_at']
                admin.is_active = admin_data.get('is_active', True)
                admin.last_login = admin_data.get('last_login')
                return admin
        except Exception as e:
            print(f"Error finding admin by ID: {e}")
        return None
    
    @staticmethod
    def get_all_admins():
        """Get all admin users"""
        db = get_db()
        admins = []
        
        try:
            cursor = db.admin.find({}).sort('created_at', -1)
            for admin_data in cursor:
                admin = Admin()
                admin._id = admin_data['_id']
                admin.username = admin_data['username']
                admin.email = admin_data['email']
                admin.role = admin_data.get('role', 'admin')
                admin.created_at = admin_data['created_at']
                admin.updated_at = admin_data['updated_at']
                admin.is_active = admin_data.get('is_active', True)
                admin.last_login = admin_data.get('last_login')
                admins.append(admin)
        except Exception as e:
            print(f"Error getting admins: {e}")
        
        return admins
    
    def update(self, data):
        """Update admin data"""
        db = get_db()
        update_data = {}
        
        if 'username' in data:
            update_data['username'] = data['username']
            self.username = data['username']
        
        if 'email' in data:
            update_data['email'] = data['email']
            self.email = data['email']
        
        if 'role' in data:
            update_data['role'] = data['role']
            self.role = data['role']
        
        if 'password' in data:
            update_data['password_hash'] = generate_password_hash(data['password'])
            self.password_hash = update_data['password_hash']
        
        update_data['updated_at'] = datetime.utcnow()
        self.updated_at = update_data['updated_at']
        
        try:
            db.admin.update_one(
                {'_id': self._id},
                {'$set': update_data}
            )
            return True
        except Exception as e:
            print(f"Error updating admin: {e}")
            return False
    
    def delete(self):
        """Delete admin from database"""
        db = get_db()
        try:
            result = db.admin.delete_one({'_id': self._id})
            return result.deleted_count > 0
        except Exception as e:
            print(f"Error deleting admin: {e}")
            return False
    
    @staticmethod
    def create_default_admin():
        """Create default admin user if none exists"""
        db = get_db()
        try:
            # Check if any admin exists
            admin_count = db.admin.count_documents({})
            
            if admin_count == 0:
                # Create default admin
                default_admin = Admin(
                    username='admin',
                    email='admin@secpro.com',
                    password='admin123',
                    role='super_admin'
                )
                admin_id = default_admin.save()
                print(f"Default admin created with ID: {admin_id}")
                print("Username: admin, Password: admin123")
                return True
            
            return False
        except Exception as e:
            print(f"Error creating default admin: {e}")
            return False