"""
SEC-PRO Backend API
Main Flask application for portfolio website
"""
import os
import sys
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime
import bcrypt
import jwt

# Add the current directory to Python path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv()

# Import local database
from local_database import get_local_db

def create_app():
    """Create Flask application with local database"""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    app.config['DEBUG'] = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # CORS configuration - Allow all origins for development
    CORS(app, 
         origins="*", 
         allow_headers=['Content-Type', 'Authorization'],
         methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'])
    
    # Initialize local database
    db = get_local_db()
    print("✅ Local database initialized successfully")
    
    # Helper functions
    def generate_token(user_data, is_admin=False):
        """Generate JWT token"""
        payload = {
            'user_id' if not is_admin else 'admin_id': user_data['_id'],
            'username': user_data['username'],
            'exp': datetime.utcnow().timestamp() + int(os.getenv('JWT_ACCESS_TOKEN_EXPIRES', 3600))
        }
        if is_admin:
            payload['role'] = user_data.get('role', 'admin')
        
        return jwt.encode(payload, os.getenv('JWT_SECRET_KEY', 'dev-jwt-secret'), algorithm='HS256')
    
    def verify_token(token):
        """Verify JWT token"""
        try:
            payload = jwt.decode(token, os.getenv('JWT_SECRET_KEY', 'dev-jwt-secret'), algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return {'error': 'Token has expired'}
        except jwt.InvalidTokenError:
            return {'error': 'Invalid token'}
    
    def hash_password(password):
        """Hash password using bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def check_password(password, hashed):
        """Check password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    # Routes
    @app.route('/')
    def index():
        return jsonify({
            'message': 'Welcome to SEC-PRO Backend API (Local Database)',
            'version': '1.0.0-local',
            'database': 'JSON-based local storage',
            'endpoints': {
                'health': '/api/health',
                'auth': '/api/auth',
                'projects': '/api/projects',
                'admin': '/api/admin',
                'dashboard': '/api/admin/dashboard'
            }
        })
    
    @app.route('/api/health')
    def health_check():
        return jsonify({
            'status': 'healthy',
            'message': 'SEC-PRO Backend API is running (Local Database)',
            'version': '1.0.0-local',
            'database': 'Local JSON files',
            'timestamp': datetime.utcnow().isoformat() + 'Z'
        })
    
    # Authentication Routes
    @app.route('/api/auth/admin/login', methods=['POST', 'OPTIONS'])
    def admin_login():
        # Handle preflight CORS request
        if request.method == 'OPTIONS':
            response = jsonify({'status': 'ok'})
            response.headers['Access-Control-Allow-Origin'] = '*'
            response.headers['Access-Control-Allow-Methods'] = 'POST, OPTIONS'
            response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
            return response
        """Admin login endpoint"""
        try:
            data = request.get_json()
            
            if not data or not data.get('username') or not data.get('password'):
                return jsonify({'error': 'Username and password are required'}), 400
            
            # Find admin user
            admin = db.find_one('admin', {'username': data['username']})
            
            if not admin:
                return jsonify({'error': 'Invalid credentials'}), 401
            
            # For simplicity, use plain text password check for default admin
            # In production, you should use proper password hashing
            if data['username'] == 'admin' and data['password'] == 'admin123':
                # Update last login
                db.update_one('admin', {'_id': admin['_id']}, {
                    'last_login': datetime.utcnow().isoformat() + 'Z'
                })
                
                # Generate token
                token = generate_token(admin, is_admin=True)
                
                # Remove password hash from response
                admin_response = {k: v for k, v in admin.items() if k != 'password_hash'}
                
                return jsonify({
                    'message': 'Admin login successful',
                    'admin': admin_response,
                    'token': token
                }), 200
            else:
                return jsonify({'error': 'Invalid credentials'}), 401
        
        except Exception as e:
            return jsonify({'error': f'Login failed: {str(e)}'}), 500
    
    @app.route('/api/auth/verify-token', methods=['POST'])
    def verify_token_endpoint():
        """Verify JWT token"""
        try:
            auth_header = request.headers.get('Authorization')
            
            if not auth_header:
                return jsonify({'valid': False, 'error': 'No authorization header'}), 401
            
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({'valid': False, 'error': 'Invalid header format'}), 401
            
            payload = verify_token(token)
            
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
    
    # Projects Routes
    @app.route('/api/projects', methods=['GET'])
    def get_projects():
        """Get all projects with pagination"""
        try:
            page = int(request.args.get('page', 1))
            limit = int(request.args.get('limit', 10))
            category = request.args.get('category')
            featured = request.args.get('featured')
            
            skip = (page - 1) * limit
            
            # Build filters
            filters = {'is_published': True}
            if category:
                filters['category'] = category
            if featured and featured.lower() == 'true':
                filters['is_featured'] = True
            
            # Get projects
            projects = db.find_all('projects', filters, skip=skip, limit=limit)
            total_count = db.count_documents('projects', filters)
            
            return jsonify({
                'projects': projects,
                'pagination': {
                    'page': page,
                    'limit': limit,
                    'total': total_count,
                    'pages': (total_count + limit - 1) // limit
                }
            }), 200
        
        except Exception as e:
            return jsonify({'error': f'Failed to get projects: {str(e)}'}), 500
    
    @app.route('/api/projects/featured', methods=['GET'])
    def get_featured_projects():
        """Get featured projects"""
        try:
            limit = int(request.args.get('limit', 5))
            
            projects = db.find_all('projects', 
                                 filters={'is_featured': True, 'is_published': True}, 
                                 limit=limit)
            
            return jsonify({
                'featured_projects': projects
            }), 200
        
        except Exception as e:
            return jsonify({'error': f'Failed to get featured projects: {str(e)}'}), 500
    
    @app.route('/api/projects/search', methods=['GET'])
    def search_projects():
        """Search projects"""
        try:
            query = request.args.get('q', '').strip()
            
            if not query:
                return jsonify({'error': 'Search query is required'}), 400
            
            page = int(request.args.get('page', 1))
            limit = int(request.args.get('limit', 10))
            skip = (page - 1) * limit
            
            # Search projects
            search_fields = ['title', 'description', 'technologies']
            results = db.search('projects', query, search_fields, skip=skip, limit=limit)
            
            return jsonify({
                'projects': results,
                'search_query': query,
                'pagination': {
                    'page': page,
                    'limit': limit,
                    'total': len(results)
                }
            }), 200
        
        except Exception as e:
            return jsonify({'error': f'Search failed: {str(e)}'}), 500
    
    @app.route('/api/projects/<project_id>', methods=['GET'])
    def get_project(project_id):
        """Get project by ID"""
        try:
            project = db.find_one('projects', {'_id': project_id})
            
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            # Increment views
            db.update_one('projects', {'_id': project_id}, {
                'views': project.get('views', 0) + 1
            })
            project['views'] = project.get('views', 0) + 1
            
            return jsonify({
                'project': project
            }), 200
        
        except Exception as e:
            return jsonify({'error': f'Failed to get project: {str(e)}'}), 500
    
    @app.route('/api/projects/<project_id>/like', methods=['POST'])
    def like_project(project_id):
        """Like a project"""
        try:
            project = db.find_one('projects', {'_id': project_id})
            
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            new_likes = project.get('likes', 0) + 1
            db.update_one('projects', {'_id': project_id}, {
                'likes': new_likes
            })
            
            return jsonify({
                'message': 'Project liked successfully',
                'likes': new_likes
            }), 200
        
        except Exception as e:
            return jsonify({'error': f'Failed to like project: {str(e)}'}), 500
    
    # Admin Routes
    @app.route('/api/admin/dashboard', methods=['GET'])
    def get_admin_dashboard():
        """Get admin dashboard statistics"""
        try:
            # Verify admin token
            auth_header = request.headers.get('Authorization')
            if auth_header:
                try:
                    token = auth_header.split(" ")[1]
                    payload = verify_token(token)
                    if 'error' in payload or not payload.get('admin_id'):
                        return jsonify({'error': 'Admin authentication required'}), 401
                except:
                    return jsonify({'error': 'Invalid token'}), 401
            else:
                # For testing, allow access without token
                pass
            
            # Get statistics
            total_projects = db.count_documents('projects')
            published_projects = db.count_documents('projects', {'is_published': True})
            featured_projects = db.count_documents('projects', {'is_featured': True})
            total_users = db.count_documents('users')
            total_admins = db.count_documents('admin')
            
            # Get recent projects
            recent_projects = db.find_all('projects', limit=5)
            
            dashboard_data = {
                'statistics': {
                    'projects': {
                        'total': total_projects,
                        'published': published_projects,
                        'featured': featured_projects,
                        'unpublished': total_projects - published_projects
                    },
                    'users': {
                        'total': total_users,
                        'active': total_users  # For simplicity
                    },
                    'admins': {
                        'total': total_admins
                    }
                },
                'recent_activities': {
                    'projects': [
                        {
                            '_id': p['_id'],
                            'title': p['title'],
                            'created_at': p['created_at'],
                            'views': p.get('views', 0),
                            'likes': p.get('likes', 0),
                            'is_featured': p.get('is_featured', False),
                            'is_published': p.get('is_published', True)
                        } for p in recent_projects
                    ]
                }
            }
            
            return jsonify({
                'dashboard': dashboard_data
            }), 200
        
        except Exception as e:
            return jsonify({'error': f'Failed to get dashboard: {str(e)}'}), 500
    
    @app.route('/api/admin/projects', methods=['GET'])
    def admin_get_projects():
        """Get all projects for admin with detailed info"""
        try:
            page = int(request.args.get('page', 1))
            limit = int(request.args.get('limit', 20))
            skip = (page - 1) * limit
            
            projects = db.find_all('projects', skip=skip, limit=limit)
            total_count = db.count_documents('projects')
            
            return jsonify({
                'projects': projects,
                'pagination': {
                    'page': page,
                    'limit': limit,
                    'total': total_count,
                    'pages': (total_count + limit - 1) // limit
                }
            }), 200
        
        except Exception as e:
            return jsonify({'error': f'Failed to get projects: {str(e)}'}), 500
    
    @app.route('/api/projects', methods=['POST'])
    def create_project():
        """Create new project"""
        try:
            data = request.get_json()
            
            if not data:
                return jsonify({'error': 'No data provided'}), 400
            
            # Validate required fields
            required_fields = ['title', 'description']
            for field in required_fields:
                if not data.get(field):
                    return jsonify({'error': f'{field} is required'}), 400
            
            # Create project document
            project_data = {
                'title': data['title'],
                'description': data['description'],
                'technologies': data.get('technologies', []),
                'github_url': data.get('github_url'),
                'demo_url': data.get('demo_url'),
                'image_url': data.get('image_url'),
                'category': data.get('category', 'other'),
                'user_id': data.get('user_id'),
                'is_featured': data.get('is_featured', False),
                'is_published': data.get('is_published', True),
                'views': 0,
                'likes': 0
            }
            
            project_id = db.insert_one('projects', project_data)
            created_project = db.find_one('projects', {'_id': project_id})
            
            return jsonify({
                'message': 'Project created successfully',
                'project': created_project
            }), 201
        
        except Exception as e:
            return jsonify({'error': f'Failed to create project: {str(e)}'}), 500
    
    @app.route('/api/projects/<project_id>', methods=['PUT'])
    def update_project(project_id):
        """Update project"""
        try:
            data = request.get_json()
            
            if not data:
                return jsonify({'error': 'No data provided'}), 400
            
            # Find project
            project = db.find_one('projects', {'_id': project_id})
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            # Update project
            update_data = {}
            allowed_fields = ['title', 'description', 'technologies', 'github_url', 
                            'demo_url', 'image_url', 'category', 'is_featured', 'is_published']
            
            for field in allowed_fields:
                if field in data:
                    update_data[field] = data[field]
            
            if update_data:
                db.update_one('projects', {'_id': project_id}, update_data)
                updated_project = db.find_one('projects', {'_id': project_id})
                
                return jsonify({
                    'message': 'Project updated successfully',
                    'project': updated_project
                }), 200
            else:
                return jsonify({'error': 'No valid fields to update'}), 400
        
        except Exception as e:
            return jsonify({'error': f'Failed to update project: {str(e)}'}), 500
    
    @app.route('/api/projects/<project_id>', methods=['DELETE'])
    def delete_project(project_id):
        """Delete project"""
        try:
            project = db.find_one('projects', {'_id': project_id})
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            success = db.delete_one('projects', {'_id': project_id})
            
            if success:
                return jsonify({
                    'message': 'Project deleted successfully'
                }), 200
            else:
                return jsonify({'error': 'Failed to delete project'}), 500
        
        except Exception as e:
            return jsonify({'error': f'Failed to delete project: {str(e)}'}), 500
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'error': 'Not Found',
            'message': 'The requested resource was not found'
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            'error': 'Internal Server Error',
            'message': 'An internal server error occurred'
        }), 500
    
    return app

# Create Flask app instance
app = create_app()

if __name__ == '__main__':
    try:
        host = os.getenv('HOST', 'localhost')
        port = int(os.getenv('PORT', 5000))
        debug = os.getenv('DEBUG', 'True').lower() == 'true'
        
        print("🚀 Starting SEC-PRO Backend API")
        print(f"🔧 Debug mode: {debug}")
        print(f"🌐 Server: http://{host}:{port}")
        print(f"💾 Database: Local JSON storage")
        print(f"📁 Data directory: {os.path.join(os.path.dirname(__file__), 'local_db')}")
        print("🔗 Available endpoints:")
        print(f"   • GET  http://{host}:{port}/")
        print(f"   • GET  http://{host}:{port}/api/health")
        print(f"   • GET  http://{host}:{port}/api/projects")
        print(f"   • GET  http://{host}:{port}/api/projects/featured")
        print(f"   • POST http://{host}:{port}/api/auth/admin/login")
        print(f"   • GET  http://{host}:{port}/api/admin/dashboard")
        print("🔑 Default admin credentials: admin / admin123")
        print("🛑 Press Ctrl+C to stop the server")
        print("")
        
        app.run(
            host=host,
            port=port,
            debug=debug,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n🛑 Application interrupted by user")
    except Exception as e:
        print(f"❌ Failed to start application: {e}")