"""
Authentication utilities
"""
import jwt
import os
from datetime import datetime
from functools import wraps
from flask import request, jsonify, current_app
from models.user import User
from models.admin import Admin

def decode_token(token):
    """Decode JWT token"""
    try:
        payload = jwt.decode(token, os.getenv('JWT_SECRET_KEY'), algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        return {'error': 'Token has expired'}
    except jwt.InvalidTokenError:
        return {'error': 'Invalid token'}

def require_auth(f):
    """Decorator to require authentication for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = None
        
        # Get token from header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({'error': 'Invalid authorization header format'}), 401
        
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        
        # Decode token
        payload = decode_token(token)
        
        if 'error' in payload:
            return jsonify({'error': payload['error']}), 401
        
        # Check if token is expired
        if payload['exp'] < datetime.utcnow().timestamp():
            return jsonify({'error': 'Token has expired'}), 401
        
        # Get user from token
        if 'user_id' in payload:
            user = User.find_by_id(payload['user_id'])
            if not user or not user.is_active:
                return jsonify({'error': 'User not found or inactive'}), 401
            request.current_user = user
        
        return f(*args, **kwargs)
    
    return decorated_function

def require_admin_auth(f):
    """Decorator to require admin authentication for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = None
        
        # Get token from header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({'error': 'Invalid authorization header format'}), 401
        
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        
        # Decode token
        payload = decode_token(token)
        
        if 'error' in payload:
            return jsonify({'error': payload['error']}), 401
        
        # Check if token is expired
        if payload['exp'] < datetime.utcnow().timestamp():
            return jsonify({'error': 'Token has expired'}), 401
        
        # Get admin from token
        if 'admin_id' in payload:
            admin = Admin.find_by_id(payload['admin_id'])
            if not admin or not admin.is_active:
                return jsonify({'error': 'Admin not found or inactive'}), 401
            request.current_admin = admin
        else:
            return jsonify({'error': 'Invalid admin token'}), 401
        
        return f(*args, **kwargs)
    
    return decorated_function

def require_super_admin(f):
    """Decorator to require super admin authentication for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = None
        
        # Get token from header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({'error': 'Invalid authorization header format'}), 401
        
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        
        # Decode token
        payload = decode_token(token)
        
        if 'error' in payload:
            return jsonify({'error': payload['error']}), 401
        
        # Check if token is expired
        if payload['exp'] < datetime.utcnow().timestamp():
            return jsonify({'error': 'Token has expired'}), 401
        
        # Get admin from token
        if 'admin_id' in payload:
            admin = Admin.find_by_id(payload['admin_id'])
            if not admin or not admin.is_active:
                return jsonify({'error': 'Admin not found or inactive'}), 401
            if admin.role != 'super_admin':
                return jsonify({'error': 'Super admin access required'}), 403
            request.current_admin = admin
        else:
            return jsonify({'error': 'Invalid admin token'}), 401
        
        return f(*args, **kwargs)
    
    return decorated_function

def get_current_user():
    """Get current authenticated user"""
    return getattr(request, 'current_user', None)

def get_current_admin():
    """Get current authenticated admin"""
    return getattr(request, 'current_admin', None)