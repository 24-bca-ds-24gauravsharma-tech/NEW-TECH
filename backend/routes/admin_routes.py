"""
Admin routes for admin management and dashboard
"""
from flask import Blueprint, request, jsonify
from bson import ObjectId
from models.admin import Admin
from models.user import User
from models.project import Project
from utils.validators import validate_admin_data, validate_pagination_params
from utils.auth import require_admin_auth, require_super_admin

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/dashboard', methods=['GET'])
@require_admin_auth
def get_dashboard_stats():
    """Get dashboard statistics (admin only)"""
    try:
        # Get various statistics
        from config.database import get_db
        db = get_db()
        
        # Count documents
        total_users = db.users.count_documents({})
        active_users = db.users.count_documents({'is_active': True})
        total_projects = db.projects.count_documents({})
        published_projects = db.projects.count_documents({'is_published': True})
        featured_projects = db.projects.count_documents({'is_featured': True})
        total_admins = db.admin.count_documents({})
        
        # Get recent activities (last 10 users and projects)
        recent_users = []
        recent_projects = []
        
        try:
            # Recent users
            users_cursor = db.users.find({}).sort('created_at', -1).limit(5)
            for user_data in users_cursor:
                recent_users.append({
                    '_id': str(user_data['_id']),
                    'username': user_data['username'],
                    'email': user_data['email'],
                    'created_at': user_data['created_at'],
                    'is_active': user_data.get('is_active', True)
                })
            
            # Recent projects
            projects_cursor = db.projects.find({}).sort('created_at', -1).limit(5)
            for project_data in projects_cursor:
                recent_projects.append({
                    '_id': str(project_data['_id']),
                    'title': project_data['title'],
                    'created_at': project_data['created_at'],
                    'is_published': project_data.get('is_published', True),
                    'is_featured': project_data.get('is_featured', False),
                    'views': project_data.get('views', 0),
                    'likes': project_data.get('likes', 0)
                })
        except Exception as e:
            print(f"Error getting recent activities: {e}")
        
        dashboard_data = {
            'statistics': {
                'users': {
                    'total': total_users,
                    'active': active_users,
                    'inactive': total_users - active_users
                },
                'projects': {
                    'total': total_projects,
                    'published': published_projects,
                    'featured': featured_projects,
                    'unpublished': total_projects - published_projects
                },
                'admins': {
                    'total': total_admins
                }
            },
            'recent_activities': {
                'users': recent_users,
                'projects': recent_projects
            }
        }
        
        return jsonify({
            'dashboard': dashboard_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get dashboard stats: {str(e)}'}), 500

@admin_bp.route('/admins', methods=['GET'])
@require_admin_auth
def get_admins():
    """Get all admin users (admin only)"""
    try:
        admins = Admin.get_all_admins()
        
        # Convert to dict format for JSON response
        admins_data = []
        for admin in admins:
            admin_dict = admin.to_dict()
            admin_dict['_id'] = str(admin._id)
            admins_data.append(admin_dict)
        
        return jsonify({
            'admins': admins_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get admins: {str(e)}'}), 500

@admin_bp.route('/admins/<admin_id>', methods=['GET'])
@require_admin_auth
def get_admin(admin_id):
    """Get a specific admin by ID (admin only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(admin_id):
            return jsonify({'error': 'Invalid admin ID'}), 400
        
        admin = Admin.find_by_id(admin_id)
        
        if not admin:
            return jsonify({'error': 'Admin not found'}), 404
        
        admin_dict = admin.to_dict()
        admin_dict['_id'] = str(admin._id)
        
        return jsonify({
            'admin': admin_dict
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get admin: {str(e)}'}), 500

@admin_bp.route('/admins', methods=['POST'])
@require_super_admin
def create_admin():
    """Create a new admin (super admin only)"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate required fields
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        # Validate input data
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
        
        # Get created admin
        created_admin = Admin.find_by_id(admin_id)
        admin_dict = created_admin.to_dict()
        admin_dict['_id'] = str(created_admin._id)
        
        return jsonify({
            'message': 'Admin created successfully',
            'admin': admin_dict
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Admin creation failed: {str(e)}'}), 500

@admin_bp.route('/admins/<admin_id>', methods=['PUT'])
@require_super_admin
def update_admin(admin_id):
    """Update an admin (super admin only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(admin_id):
            return jsonify({'error': 'Invalid admin ID'}), 400
        
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Find admin
        admin = Admin.find_by_id(admin_id)
        
        if not admin:
            return jsonify({'error': 'Admin not found'}), 404
        
        # Prepare update data
        update_data = {}
        
        if 'username' in data:
            # Check if username is already taken by another admin
            existing_admin = Admin.find_by_username(data['username'])
            if existing_admin and str(existing_admin._id) != str(admin._id):
                return jsonify({'error': 'Username is already taken'}), 409
            update_data['username'] = data['username']
        
        if 'email' in data:
            # Check if email is already taken by another admin
            existing_admin = Admin.find_by_email(data['email'])
            if existing_admin and str(existing_admin._id) != str(admin._id):
                return jsonify({'error': 'Email is already taken'}), 409
            update_data['email'] = data['email']
        
        if 'role' in data:
            if data['role'] not in ['admin', 'super_admin']:
                return jsonify({'error': 'Invalid role. Must be admin or super_admin'}), 400
            update_data['role'] = data['role']
        
        if 'password' in data:
            from utils.validators import validate_password
            is_valid, error = validate_password(data['password'])
            if not is_valid:
                return jsonify({'error': error}), 400
            update_data['password'] = data['password']
        
        # Validate update data
        if update_data:
            is_valid, errors = validate_admin_data(update_data)
            if not is_valid:
                return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Update admin
        success = admin.update(update_data)
        
        if not success:
            return jsonify({'error': 'Failed to update admin'}), 500
        
        # Get updated admin
        updated_admin = Admin.find_by_id(admin_id)
        admin_dict = updated_admin.to_dict()
        admin_dict['_id'] = str(updated_admin._id)
        
        return jsonify({
            'message': 'Admin updated successfully',
            'admin': admin_dict
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to update admin: {str(e)}'}), 500

@admin_bp.route('/admins/<admin_id>', methods=['DELETE'])
@require_super_admin
def delete_admin(admin_id):
    """Delete an admin (super admin only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(admin_id):
            return jsonify({'error': 'Invalid admin ID'}), 400
        
        # Find admin
        admin = Admin.find_by_id(admin_id)
        
        if not admin:
            return jsonify({'error': 'Admin not found'}), 404
        
        # Prevent deleting the current admin
        current_admin = request.current_admin
        if str(admin._id) == str(current_admin._id):
            return jsonify({'error': 'Cannot delete your own admin account'}), 400
        
        # Delete admin
        success = admin.delete()
        
        if not success:
            return jsonify({'error': 'Failed to delete admin'}), 500
        
        return jsonify({
            'message': 'Admin deleted successfully'
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to delete admin: {str(e)}'}), 500

# User management routes for admins
@admin_bp.route('/users', methods=['GET'])
@require_admin_auth
def admin_get_users():
    """Get all users with detailed info (admin only)"""
    try:
        # Get pagination parameters
        page = request.args.get('page', 1)
        limit = request.args.get('limit', 20)
        page, limit, skip = validate_pagination_params(page, limit)
        
        # Get search parameter
        search = request.args.get('search', '').strip()
        
        from config.database import get_db
        db = get_db()
        
        # Build query
        query = {}
        if search:
            query['$or'] = [
                {'username': {'$regex': search, '$options': 'i'}},
                {'email': {'$regex': search, '$options': 'i'}},
                {'full_name': {'$regex': search, '$options': 'i'}}
            ]
        
        # Get users
        users_cursor = db.users.find(query).skip(skip).limit(limit).sort('created_at', -1)
        total_count = db.users.count_documents(query)
        
        users_data = []
        for user_data in users_cursor:
            user_dict = {
                '_id': str(user_data['_id']),
                'username': user_data['username'],
                'email': user_data['email'],
                'full_name': user_data.get('full_name'),
                'created_at': user_data['created_at'],
                'updated_at': user_data['updated_at'],
                'is_active': user_data.get('is_active', True)
            }
            
            # Get user's project count
            project_count = db.projects.count_documents({'user_id': str(user_data['_id'])})
            user_dict['project_count'] = project_count
            
            users_data.append(user_dict)
        
        return jsonify({
            'users': users_data,
            'pagination': {
                'page': page,
                'limit': limit,
                'total': total_count,
                'pages': (total_count + limit - 1) // limit
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get users: {str(e)}'}), 500

# Project management routes for admins
@admin_bp.route('/projects', methods=['GET'])
@require_admin_auth
def admin_get_projects():
    """Get all projects with detailed info (admin only)"""
    try:
        # Get pagination parameters
        page = request.args.get('page', 1)
        limit = request.args.get('limit', 20)
        page, limit, skip = validate_pagination_params(page, limit)
        
        # Get filter parameters
        published = request.args.get('published')
        featured = request.args.get('featured')
        search = request.args.get('search', '').strip()
        
        from config.database import get_db
        db = get_db()
        
        # Build query
        query = {}
        if published is not None:
            query['is_published'] = published.lower() == 'true'
        if featured is not None:
            query['is_featured'] = featured.lower() == 'true'
        if search:
            query['$or'] = [
                {'title': {'$regex': search, '$options': 'i'}},
                {'description': {'$regex': search, '$options': 'i'}},
                {'technologies': {'$regex': search, '$options': 'i'}}
            ]
        
        # Get projects
        projects_cursor = db.projects.find(query).skip(skip).limit(limit).sort('created_at', -1)
        total_count = db.projects.count_documents(query)
        
        projects_data = []
        for project_data in projects_cursor:
            project_dict = {
                '_id': str(project_data['_id']),
                'title': project_data['title'],
                'description': project_data['description'],
                'technologies': project_data.get('technologies', []),
                'github_url': project_data.get('github_url'),
                'demo_url': project_data.get('demo_url'),
                'image_url': project_data.get('image_url'),
                'user_id': project_data.get('user_id'),
                'created_at': project_data['created_at'],
                'updated_at': project_data['updated_at'],
                'is_featured': project_data.get('is_featured', False),
                'is_published': project_data.get('is_published', True),
                'views': project_data.get('views', 0),
                'likes': project_data.get('likes', 0)
            }
            
            # Get user info
            if project_data.get('user_id'):
                user_data = db.users.find_one({'_id': ObjectId(project_data['user_id'])})
                if user_data:
                    project_dict['user'] = {
                        'username': user_data['username'],
                        'full_name': user_data.get('full_name')
                    }
            
            projects_data.append(project_dict)
        
        return jsonify({
            'projects': projects_data,
            'pagination': {
                'page': page,
                'limit': limit,
                'total': total_count,
                'pages': (total_count + limit - 1) // limit
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get projects: {str(e)}'}), 500