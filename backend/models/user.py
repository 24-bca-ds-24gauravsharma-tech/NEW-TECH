"""
User model for MongoDB
"""
from datetime import datetime
from bson import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import os
from config.database import get_db

class User:
    """User model class"""
    
    def __init__(self, username=None, email=None, password=None, full_name=None):
        self.username = username
        self.email = email
        self.password_hash = generate_password_hash(password) if password else None
        self.full_name = full_name
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.is_active = True
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'is_active': self.is_active
        }
    
    def save(self):
        """Save user to database"""
        db = get_db()
        user_data = self.to_dict()
        user_data['password_hash'] = self.password_hash
        
        try:
            result = db.users.insert_one(user_data)
            return str(result.inserted_id)
        except Exception as e:
            raise Exception(f"Error saving user: {str(e)}")
    
    def check_password(self, password):
        """Check if provided password matches user's password"""
        return check_password_hash(self.password_hash, password)
    
    def generate_token(self):
        """Generate JWT token for user"""
        payload = {
            'user_id': str(self._id),
            'username': self.username,
            'exp': datetime.utcnow().timestamp() + int(os.getenv('JWT_ACCESS_TOKEN_EXPIRES', 3600))
        }
        return jwt.encode(payload, os.getenv('JWT_SECRET_KEY'), algorithm='HS256')
    
    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        db = get_db()
        user_data = db.users.find_one({'email': email})
        
        if user_data:
            user = User()
            user._id = user_data['_id']
            user.username = user_data['username']
            user.email = user_data['email']
            user.password_hash = user_data['password_hash']
            user.full_name = user_data.get('full_name')
            user.created_at = user_data['created_at']
            user.updated_at = user_data['updated_at']
            user.is_active = user_data.get('is_active', True)
            return user
        return None
    
    @staticmethod
    def find_by_username(username):
        """Find user by username"""
        db = get_db()
        user_data = db.users.find_one({'username': username})
        
        if user_data:
            user = User()
            user._id = user_data['_id']
            user.username = user_data['username']
            user.email = user_data['email']
            user.password_hash = user_data['password_hash']
            user.full_name = user_data.get('full_name')
            user.created_at = user_data['created_at']
            user.updated_at = user_data['updated_at']
            user.is_active = user_data.get('is_active', True)
            return user
        return None
    
    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        db = get_db()
        try:
            user_data = db.users.find_one({'_id': ObjectId(user_id)})
            
            if user_data:
                user = User()
                user._id = user_data['_id']
                user.username = user_data['username']
                user.email = user_data['email']
                user.password_hash = user_data['password_hash']
                user.full_name = user_data.get('full_name')
                user.created_at = user_data['created_at']
                user.updated_at = user_data['updated_at']
                user.is_active = user_data.get('is_active', True)
                return user
        except Exception as e:
            print(f"Error finding user by ID: {e}")
        return None
    
    @staticmethod
    def get_all_users(skip=0, limit=10):
        """Get all users with pagination"""
        db = get_db()
        users = []
        
        try:
            cursor = db.users.find({}).skip(skip).limit(limit).sort('created_at', -1)
            for user_data in cursor:
                user = User()
                user._id = user_data['_id']
                user.username = user_data['username']
                user.email = user_data['email']
                user.full_name = user_data.get('full_name')
                user.created_at = user_data['created_at']
                user.updated_at = user_data['updated_at']
                user.is_active = user_data.get('is_active', True)
                users.append(user)
        except Exception as e:
            print(f"Error getting users: {e}")
        
        return users
    
    def update(self, data):
        """Update user data"""
        db = get_db()
        update_data = {}
        
        if 'username' in data:
            update_data['username'] = data['username']
            self.username = data['username']
        
        if 'email' in data:
            update_data['email'] = data['email']
            self.email = data['email']
        
        if 'full_name' in data:
            update_data['full_name'] = data['full_name']
            self.full_name = data['full_name']
        
        if 'password' in data:
            update_data['password_hash'] = generate_password_hash(data['password'])
            self.password_hash = update_data['password_hash']
        
        update_data['updated_at'] = datetime.utcnow()
        self.updated_at = update_data['updated_at']
        
        try:
            db.users.update_one(
                {'_id': self._id},
                {'$set': update_data}
            )
            return True
        except Exception as e:
            print(f"Error updating user: {e}")
            return False
    
    def delete(self):
        """Delete user from database"""
        db = get_db()
        try:
            result = db.users.delete_one({'_id': self._id})
            return result.deleted_count > 0
        except Exception as e:
            print(f"Error deleting user: {e}")
            return False