"""
User routes for user management
"""
from flask import Blueprint, request, jsonify
from bson import ObjectId
from models.user import User
from models.project import Project
from utils.validators import validate_pagination_params
from utils.auth import require_auth, require_admin_auth

user_bp = Blueprint('users', __name__)

@user_bp.route('/', methods=['GET'])
@require_admin_auth
def get_users():
    """Get all users (admin only)"""
    try:
        # Get pagination parameters
        page = request.args.get('page', 1)
        limit = request.args.get('limit', 10)
        page, limit, skip = validate_pagination_params(page, limit)
        
        # Get users
        users = User.get_all_users(skip=skip, limit=limit)
        
        # Convert to dict format for JSON response
        users_data = []
        for user in users:
            user_dict = user.to_dict()
            user_dict['_id'] = str(user._id)
            users_data.append(user_dict)
        
        return jsonify({
            'users': users_data,
            'pagination': {
                'page': page,
                'limit': limit,
                'total': len(users_data)
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get users: {str(e)}'}), 500

@user_bp.route('/<user_id>', methods=['GET'])
def get_user(user_id):
    """Get a specific user by ID (public info only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(user_id):
            return jsonify({'error': 'Invalid user ID'}), 400
        
        user = User.find_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        if not user.is_active:
            return jsonify({'error': 'User account is deactivated'}), 404
        
        # Return only public information
        user_data = {
            '_id': str(user._id),
            'username': user.username,
            'full_name': user.full_name,
            'created_at': user.created_at
        }
        
        return jsonify({
            'user': user_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get user: {str(e)}'}), 500

@user_bp.route('/<user_id>/projects', methods=['GET'])
def get_user_projects(user_id):
    """Get projects by user ID"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(user_id):
            return jsonify({'error': 'Invalid user ID'}), 400
        
        # Check if user exists
        user = User.find_by_id(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        if not user.is_active:
            return jsonify({'error': 'User account is deactivated'}), 404
        
        # Get pagination parameters
        page = request.args.get('page', 1)
        limit = request.args.get('limit', 10)
        page, limit, skip = validate_pagination_params(page, limit)
        
        # Get user's projects
        projects = Project.get_projects_by_user(user_id, skip=skip, limit=limit)
        
        # Convert to dict format for JSON response
        projects_data = []
        for project in projects:
            project_dict = project.to_dict()
            project_dict['_id'] = str(project_dict['_id'])
            projects_data.append(project_dict)
        
        return jsonify({
            'projects': projects_data,
            'user': {
                '_id': str(user._id),
                'username': user.username,
                'full_name': user.full_name
            },
            'pagination': {
                'page': page,
                'limit': limit,
                'total': len(projects_data)
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get user projects: {str(e)}'}), 500

@user_bp.route('/me', methods=['GET'])
@require_auth
def get_my_profile():
    """Get current user's full profile"""
    try:
        user = request.current_user
        user_dict = user.to_dict()
        user_dict['_id'] = str(user._id)
        
        return jsonify({
            'user': user_dict
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get profile: {str(e)}'}), 500

@user_bp.route('/me', methods=['PUT'])
@require_auth
def update_my_profile():
    """Update current user's profile"""
    try:
        user = request.current_user
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Allowed fields for update
        update_data = {}
        
        if 'full_name' in data:
            if data['full_name'] and len(data['full_name']) > 100:
                return jsonify({'error': 'Full name must be less than 100 characters'}), 400
            update_data['full_name'] = data['full_name']
        
        if 'email' in data:
            from utils.validators import validate_email
            is_valid, error = validate_email(data['email'])
            if not is_valid:
                return jsonify({'error': error}), 400
            
            # Check if email is already taken by another user
            existing_user = User.find_by_email(data['email'])
            if existing_user and str(existing_user._id) != str(user._id):
                return jsonify({'error': 'Email is already taken'}), 409
            
            update_data['email'] = data['email']
        
        if 'username' in data:
            from utils.validators import validate_username
            is_valid, error = validate_username(data['username'])
            if not is_valid:
                return jsonify({'error': error}), 400
            
            # Check if username is already taken by another user
            existing_user = User.find_by_username(data['username'])
            if existing_user and str(existing_user._id) != str(user._id):
                return jsonify({'error': 'Username is already taken'}), 409
            
            update_data['username'] = data['username']
        
        if 'password' in data:
            from utils.validators import validate_password
            is_valid, error = validate_password(data['password'])
            if not is_valid:
                return jsonify({'error': error}), 400
            update_data['password'] = data['password']
        
        if not update_data:
            return jsonify({'error': 'No valid fields provided for update'}), 400
        
        # Update user
        success = user.update(update_data)
        
        if not success:
            return jsonify({'error': 'Failed to update profile'}), 500
        
        # Get updated user data
        updated_user = User.find_by_id(str(user._id))
        user_dict = updated_user.to_dict()
        user_dict['_id'] = str(updated_user._id)
        
        return jsonify({
            'message': 'Profile updated successfully',
            'user': user_dict
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to update profile: {str(e)}'}), 500

@user_bp.route('/me/projects', methods=['GET'])
@require_auth
def get_my_projects():
    """Get current user's projects"""
    try:
        user = request.current_user
        
        # Get pagination parameters
        page = request.args.get('page', 1)
        limit = request.args.get('limit', 10)
        page, limit, skip = validate_pagination_params(page, limit)
        
        # Get user's projects (including unpublished ones)
        projects = Project.get_projects_by_user(str(user._id), skip=skip, limit=limit)
        
        # Convert to dict format for JSON response
        projects_data = []
        for project in projects:
            project_dict = project.to_dict()
            project_dict['_id'] = str(project_dict['_id'])
            projects_data.append(project_dict)
        
        return jsonify({
            'projects': projects_data,
            'pagination': {
                'page': page,
                'limit': limit,
                'total': len(projects_data)
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get projects: {str(e)}'}), 500

@user_bp.route('/me/delete', methods=['DELETE'])
@require_auth
def delete_my_account():
    """Delete current user's account"""
    try:
        user = request.current_user
        
        # Optional: Delete user's projects first
        # This is a design decision - you might want to keep projects even after user deletion
        user_projects = Project.get_projects_by_user(str(user._id), skip=0, limit=1000)
        for project in user_projects:
            project.delete()
        
        # Delete user account
        success = user.delete()
        
        if not success:
            return jsonify({'error': 'Failed to delete account'}), 500
        
        return jsonify({
            'message': 'Account deleted successfully'
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to delete account: {str(e)}'}), 500

# Admin routes for user management
@user_bp.route('/<user_id>/deactivate', methods=['PUT'])
@require_admin_auth
def deactivate_user(user_id):
    """Deactivate/reactivate a user account (admin only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(user_id):
            return jsonify({'error': 'Invalid user ID'}), 400
        
        data = request.get_json()
        is_active = data.get('is_active', False) if data else False
        
        # Find user
        user = User.find_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Update user status
        success = user.update({'is_active': is_active})
        
        if not success:
            return jsonify({'error': 'Failed to update user status'}), 500
        
        return jsonify({
            'message': f'User account {"activated" if is_active else "deactivated"} successfully',
            'is_active': is_active
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to update user status: {str(e)}'}), 500

@user_bp.route('/<user_id>/delete', methods=['DELETE'])
@require_admin_auth
def admin_delete_user(user_id):
    """Delete a user account (admin only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(user_id):
            return jsonify({'error': 'Invalid user ID'}), 400
        
        # Find user
        user = User.find_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Optional: Delete user's projects first
        user_projects = Project.get_projects_by_user(user_id, skip=0, limit=1000)
        for project in user_projects:
            project.delete()
        
        # Delete user account
        success = user.delete()
        
        if not success:
            return jsonify({'error': 'Failed to delete user'}), 500
        
        return jsonify({
            'message': 'User deleted successfully'
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to delete user: {str(e)}'}), 500