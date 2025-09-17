"""
Authentication routes for users and admins
"""
from flask import Blueprint, request, jsonify
from models.user import User
from models.admin import Admin
from utils.validators import validate_user_registration, validate_user_login, validate_admin_data
from utils.auth import require_auth, require_admin_auth

auth_bp = Blueprint('auth', __name__)

# User Authentication Routes
@auth_bp.route('/register', methods=['POST'])
def register_user():
    """Register a new user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate input data
        is_valid, errors = validate_user_registration(data)
        if not is_valid:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Check if user already exists
        if User.find_by_email(data['email']):
            return jsonify({'error': 'User with this email already exists'}), 409
        
        if User.find_by_username(data['username']):
            return jsonify({'error': 'User with this username already exists'}), 409
        
        # Create new user
        user = User(
            username=data['username'],
            email=data['email'],
            password=data['password'],
            full_name=data.get('full_name')
        )
        
        user_id = user.save()
        
        # Generate token
        user._id = user_id
        token = user.generate_token()
        
        return jsonify({
            'message': 'User registered successfully',
            'user': user.to_dict(),
            'token': token
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Registration failed: {str(e)}'}), 500

@auth_bp.route('/login', methods=['POST'])
def login_user():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate input data
        is_valid, errors = validate_user_login(data)
        if not is_valid:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Find user by email or username
        user = None
        if data.get('email'):
            user = User.find_by_email(data['email'])
        elif data.get('username'):
            user = User.find_by_username(data['username'])
        
        if not user:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        if not user.is_active:
            return jsonify({'error': 'Account is deactivated'}), 401
        
        # Check password
        if not user.check_password(data['password']):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Generate token
        token = user.generate_token()
        
        return jsonify({
            'message': 'Login successful',
            'user': user.to_dict(),
            'token': token
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Login failed: {str(e)}'}), 500

@auth_bp.route('/profile', methods=['GET'])
@require_auth
def get_user_profile():
    """Get current user profile"""
    try:
        user = request.current_user
        return jsonify({
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get profile: {str(e)}'}), 500

# Admin Authentication Routes
@auth_bp.route('/admin/login', methods=['POST'])
def admin_login():
    """Admin login"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username and password are required'}), 400
        
        # Find admin by username
        admin = Admin.find_by_username(username)
        
        if not admin:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        if not admin.is_active:
            return jsonify({'error': 'Account is deactivated'}), 401
        
        # Check password
        if not admin.check_password(password):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Update last login
        admin.update_last_login()
        
        # Generate token
        token = admin.generate_token()
        
        return jsonify({
            'message': 'Admin login successful',
            'admin': admin.to_dict(),
            'token': token
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Admin login failed: {str(e)}'}), 500

@auth_bp.route('/admin/profile', methods=['GET'])
@require_admin_auth
def get_admin_profile():
    """Get current admin profile"""
    try:
        admin = request.current_admin
        return jsonify({
            'admin': admin.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get admin profile: {str(e)}'}), 500

@auth_bp.route('/admin/create', methods=['POST'])
@require_admin_auth
def create_admin():
    """Create a new admin (admin access required)"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Check if current admin has permission (only super_admin can create admins)
        current_admin = request.current_admin
        if current_admin.role != 'super_admin':
            return jsonify({'error': 'Only super admins can create new admin accounts'}), 403
        
        # Validate input data
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        is_valid, errors = validate_admin_data(data)
        if not is_valid:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Check if admin already exists
        if Admin.find_by_email(data['email']):
            return jsonify({'error': 'Admin with this email already exists'}), 409
        
        if Admin.find_by_username(data['username']):
            return jsonify({'error': 'Admin with this username already exists'}), 409
        
        # Create new admin
        admin = Admin(
            username=data['username'],
            email=data['email'],
            password=data['password'],
            role=data.get('role', 'admin')
        )
        
        admin_id = admin.save()
        
        return jsonify({
            'message': 'Admin created successfully',
            'admin': admin.to_dict()
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Admin creation failed: {str(e)}'}), 500

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout endpoint (client-side token invalidation)"""
    return jsonify({
        'message': 'Logout successful. Please remove the token from client storage.'
    }), 200

@auth_bp.route('/verify-token', methods=['POST'])
def verify_token():
    """Verify if token is valid"""
    try:
        auth_header = request.headers.get('Authorization')
        
        if not auth_header:
            return jsonify({'valid': False, 'error': 'No authorization header'}), 401
        
        try:
            token = auth_header.split(" ")[1]  # Bearer <token>
        except IndexError:
            return jsonify({'valid': False, 'error': 'Invalid header format'}), 401
        
        from utils.auth import decode_token
        payload = decode_token(token)
        
        if 'error' in payload:
            return jsonify({'valid': False, 'error': payload['error']}), 401
        
        return jsonify({
            'valid': True,
            'payload': {
                'user_id': payload.get('user_id'),
                'admin_id': payload.get('admin_id'),
                'username': payload.get('username'),
                'role': payload.get('role')
            }
        }), 200
        
    except Exception as e:
        return jsonify({'valid': False, 'error': str(e)}), 500