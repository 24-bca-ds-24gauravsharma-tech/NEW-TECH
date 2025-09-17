"""
Project routes for CRUD operations
"""
from flask import Blueprint, request, jsonify
from bson import ObjectId
from models.project import Project
from utils.validators import validate_project_data, validate_pagination_params, validate_search_query
from utils.auth import require_auth, require_admin_auth

project_bp = Blueprint('projects', __name__)

@project_bp.route('/', methods=['GET'])
def get_projects():
    """Get all projects with pagination and optional filters"""
    try:
        # Get pagination parameters
        page = request.args.get('page', 1)
        limit = request.args.get('limit', 10)
        page, limit, skip = validate_pagination_params(page, limit)
        
        # Get filter parameters
        featured = request.args.get('featured')
        user_id = request.args.get('user_id')
        
        filters = {}
        if featured and featured.lower() == 'true':
            filters['is_featured'] = True
        if user_id:
            filters['user_id'] = user_id
        
        # Get projects
        projects = Project.get_all_projects(skip=skip, limit=limit, filters=filters)
        
        # Convert to dict format for JSON response
        projects_data = []
        for project in projects:
            project_dict = project.to_dict()
            project_dict['_id'] = str(project_dict['_id'])
            projects_data.append(project_dict)
        
        # Get total count for pagination
        total_count = Project.get_project_count()
        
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

@project_bp.route('/featured', methods=['GET'])
def get_featured_projects():
    """Get featured projects"""
    try:
        limit = int(request.args.get('limit', 5))
        limit = max(1, min(20, limit))  # Between 1 and 20
        
        projects = Project.get_featured_projects(limit=limit)
        
        # Convert to dict format for JSON response
        projects_data = []
        for project in projects:
            project_dict = project.to_dict()
            project_dict['_id'] = str(project_dict['_id'])
            projects_data.append(project_dict)
        
        return jsonify({
            'featured_projects': projects_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get featured projects: {str(e)}'}), 500

@project_bp.route('/search', methods=['GET'])
def search_projects():
    """Search projects by title, description, or technologies"""
    try:
        query = request.args.get('q', '').strip()
        
        if not query:
            return jsonify({'error': 'Search query is required'}), 400
        
        is_valid, validated_query = validate_search_query(query)
        if not is_valid:
            return jsonify({'error': validated_query}), 400
        
        # Get pagination parameters
        page = request.args.get('page', 1)
        limit = request.args.get('limit', 10)
        page, limit, skip = validate_pagination_params(page, limit)
        
        # Search projects
        projects = Project.search_projects(validated_query, skip=skip, limit=limit)
        
        # Convert to dict format for JSON response
        projects_data = []
        for project in projects:
            project_dict = project.to_dict()
            project_dict['_id'] = str(project_dict['_id'])
            projects_data.append(project_dict)
        
        return jsonify({
            'projects': projects_data,
            'search_query': validated_query,
            'pagination': {
                'page': page,
                'limit': limit,
                'total': len(projects_data)
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Search failed: {str(e)}'}), 500

@project_bp.route('/<project_id>', methods=['GET'])
def get_project(project_id):
    """Get a specific project by ID"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(project_id):
            return jsonify({'error': 'Invalid project ID'}), 400
        
        project = Project.find_by_id(project_id)
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        # Increment views
        project.increment_views()
        
        # Convert to dict format for JSON response
        project_dict = project.to_dict()
        project_dict['_id'] = str(project_dict['_id'])
        
        return jsonify({
            'project': project_dict
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to get project: {str(e)}'}), 500

@project_bp.route('/', methods=['POST'])
@require_auth
def create_project():
    """Create a new project (authentication required)"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate project data
        is_valid, errors = validate_project_data(data)
        if not is_valid:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Get current user
        current_user = request.current_user
        
        # Create new project
        project = Project(
            title=data['title'],
            description=data['description'],
            technologies=data.get('technologies', []),
            github_url=data.get('github_url'),
            demo_url=data.get('demo_url'),
            image_url=data.get('image_url'),
            user_id=str(current_user._id)
        )
        
        project_id = project.save()
        
        # Get the created project with ID
        created_project = Project.find_by_id(project_id)
        project_dict = created_project.to_dict()
        project_dict['_id'] = str(project_dict['_id'])
        
        return jsonify({
            'message': 'Project created successfully',
            'project': project_dict
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Failed to create project: {str(e)}'}), 500

@project_bp.route('/<project_id>', methods=['PUT'])
@require_auth
def update_project(project_id):
    """Update a project (authentication required)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(project_id):
            return jsonify({'error': 'Invalid project ID'}), 400
        
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Find project
        project = Project.find_by_id(project_id)
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        # Check if user owns the project
        current_user = request.current_user
        if project.user_id != str(current_user._id):
            return jsonify({'error': 'You can only update your own projects'}), 403
        
        # Validate project data (allow partial updates)
        update_data = {}
        if 'title' in data:
            update_data['title'] = data['title']
        if 'description' in data:
            update_data['description'] = data['description']
        if 'technologies' in data:
            update_data['technologies'] = data['technologies']
        if 'github_url' in data:
            update_data['github_url'] = data['github_url']
        if 'demo_url' in data:
            update_data['demo_url'] = data['demo_url']
        if 'image_url' in data:
            update_data['image_url'] = data['image_url']
        
        if update_data:
            is_valid, errors = validate_project_data(update_data)
            if not is_valid:
                return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Update project
        success = project.update(update_data)
        
        if not success:
            return jsonify({'error': 'Failed to update project'}), 500
        
        # Get updated project
        updated_project = Project.find_by_id(project_id)
        project_dict = updated_project.to_dict()
        project_dict['_id'] = str(project_dict['_id'])
        
        return jsonify({
            'message': 'Project updated successfully',
            'project': project_dict
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to update project: {str(e)}'}), 500

@project_bp.route('/<project_id>', methods=['DELETE'])
@require_auth
def delete_project(project_id):
    """Delete a project (authentication required)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(project_id):
            return jsonify({'error': 'Invalid project ID'}), 400
        
        # Find project
        project = Project.find_by_id(project_id)
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        # Check if user owns the project
        current_user = request.current_user
        if project.user_id != str(current_user._id):
            return jsonify({'error': 'You can only delete your own projects'}), 403
        
        # Delete project
        success = project.delete()
        
        if not success:
            return jsonify({'error': 'Failed to delete project'}), 500
        
        return jsonify({
            'message': 'Project deleted successfully'
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to delete project: {str(e)}'}), 500

@project_bp.route('/<project_id>/like', methods=['POST'])
def like_project(project_id):
    """Like a project (no authentication required)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(project_id):
            return jsonify({'error': 'Invalid project ID'}), 400
        
        # Find project
        project = Project.find_by_id(project_id)
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        # Increment likes
        project.increment_likes()
        
        return jsonify({
            'message': 'Project liked successfully',
            'likes': project.likes
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to like project: {str(e)}'}), 500

# Admin routes for project management
@project_bp.route('/admin/<project_id>/feature', methods=['PUT'])
@require_admin_auth
def toggle_featured_project(project_id):
    """Toggle featured status of a project (admin only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(project_id):
            return jsonify({'error': 'Invalid project ID'}), 400
        
        data = request.get_json()
        is_featured = data.get('is_featured', False) if data else False
        
        # Find project
        project = Project.find_by_id(project_id)
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        # Update featured status
        success = project.update({'is_featured': is_featured})
        
        if not success:
            return jsonify({'error': 'Failed to update project'}), 500
        
        return jsonify({
            'message': f'Project {"featured" if is_featured else "unfeatured"} successfully',
            'is_featured': is_featured
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to update project: {str(e)}'}), 500

@project_bp.route('/admin/<project_id>/publish', methods=['PUT'])
@require_admin_auth
def toggle_published_project(project_id):
    """Toggle published status of a project (admin only)"""
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(project_id):
            return jsonify({'error': 'Invalid project ID'}), 400
        
        data = request.get_json()
        is_published = data.get('is_published', True) if data else True
        
        # Find project
        project = Project.find_by_id(project_id)
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        # Update published status
        success = project.update({'is_published': is_published})
        
        if not success:
            return jsonify({'error': 'Failed to update project'}), 500
        
        return jsonify({
            'message': f'Project {"published" if is_published else "unpublished"} successfully',
            'is_published': is_published
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to update project: {str(e)}'}), 500