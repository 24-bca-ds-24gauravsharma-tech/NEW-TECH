"""
Project model for MongoDB
"""
from datetime import datetime
from bson import ObjectId
from config.database import get_db

class Project:
    """Project model class"""
    
    def __init__(self, title=None, description=None, technologies=None, 
                 github_url=None, demo_url=None, image_url=None, user_id=None):
        self.title = title
        self.description = description
        self.technologies = technologies or []
        self.github_url = github_url
        self.demo_url = demo_url
        self.image_url = image_url
        self.user_id = user_id
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.is_featured = False
        self.is_published = True
        self.views = 0
        self.likes = 0
    
    def to_dict(self):
        """Convert project object to dictionary"""
        data = {
            'title': self.title,
            'description': self.description,
            'technologies': self.technologies,
            'github_url': self.github_url,
            'demo_url': self.demo_url,
            'image_url': self.image_url,
            'user_id': self.user_id,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'is_featured': self.is_featured,
            'is_published': self.is_published,
            'views': self.views,
            'likes': self.likes
        }
        
        # Include _id if it exists
        if hasattr(self, '_id'):
            data['_id'] = self._id
        
        return data
    
    def save(self):
        """Save project to database"""
        db = get_db()
        project_data = self.to_dict()
        
        try:
            if hasattr(self, '_id') and self._id:
                # Update existing project
                project_data.pop('_id')
                project_data['updated_at'] = datetime.utcnow()
                db.projects.update_one(
                    {'_id': self._id},
                    {'$set': project_data}
                )
                return str(self._id)
            else:
                # Create new project
                result = db.projects.insert_one(project_data)
                self._id = result.inserted_id
                return str(result.inserted_id)
        except Exception as e:
            raise Exception(f"Error saving project: {str(e)}")
    
    @staticmethod
    def find_by_id(project_id):
        """Find project by ID"""
        db = get_db()
        try:
            project_data = db.projects.find_one({'_id': ObjectId(project_id)})
            
            if project_data:
                project = Project()
                project._id = project_data['_id']
                project.title = project_data['title']
                project.description = project_data['description']
                project.technologies = project_data.get('technologies', [])
                project.github_url = project_data.get('github_url')
                project.demo_url = project_data.get('demo_url')
                project.image_url = project_data.get('image_url')
                project.user_id = project_data.get('user_id')
                project.created_at = project_data['created_at']
                project.updated_at = project_data['updated_at']
                project.is_featured = project_data.get('is_featured', False)
                project.is_published = project_data.get('is_published', True)
                project.views = project_data.get('views', 0)
                project.likes = project_data.get('likes', 0)
                return project
        except Exception as e:
            print(f"Error finding project by ID: {e}")
        return None
    
    @staticmethod
    def get_all_projects(skip=0, limit=10, filters=None):
        """Get all projects with pagination and optional filters"""
        db = get_db()
        projects = []
        
        try:
            query = filters or {}
            if 'is_published' not in query:
                query['is_published'] = True
            
            cursor = db.projects.find(query).skip(skip).limit(limit).sort('created_at', -1)
            
            for project_data in cursor:
                project = Project()
                project._id = project_data['_id']
                project.title = project_data['title']
                project.description = project_data['description']
                project.technologies = project_data.get('technologies', [])
                project.github_url = project_data.get('github_url')
                project.demo_url = project_data.get('demo_url')
                project.image_url = project_data.get('image_url')
                project.user_id = project_data.get('user_id')
                project.created_at = project_data['created_at']
                project.updated_at = project_data['updated_at']
                project.is_featured = project_data.get('is_featured', False)
                project.is_published = project_data.get('is_published', True)
                project.views = project_data.get('views', 0)
                project.likes = project_data.get('likes', 0)
                projects.append(project)
                
        except Exception as e:
            print(f"Error getting projects: {e}")
        
        return projects
    
    @staticmethod
    def get_featured_projects(limit=5):
        """Get featured projects"""
        db = get_db()
        projects = []
        
        try:
            cursor = db.projects.find({
                'is_featured': True,
                'is_published': True
            }).limit(limit).sort('created_at', -1)
            
            for project_data in cursor:
                project = Project()
                project._id = project_data['_id']
                project.title = project_data['title']
                project.description = project_data['description']
                project.technologies = project_data.get('technologies', [])
                project.github_url = project_data.get('github_url')
                project.demo_url = project_data.get('demo_url')
                project.image_url = project_data.get('image_url')
                project.user_id = project_data.get('user_id')
                project.created_at = project_data['created_at']
                project.updated_at = project_data['updated_at']
                project.is_featured = project_data.get('is_featured', False)
                project.is_published = project_data.get('is_published', True)
                project.views = project_data.get('views', 0)
                project.likes = project_data.get('likes', 0)
                projects.append(project)
                
        except Exception as e:
            print(f"Error getting featured projects: {e}")
        
        return projects
    
    @staticmethod
    def get_projects_by_user(user_id, skip=0, limit=10):
        """Get projects by user ID"""
        db = get_db()
        projects = []
        
        try:
            cursor = db.projects.find({
                'user_id': user_id,
                'is_published': True
            }).skip(skip).limit(limit).sort('created_at', -1)
            
            for project_data in cursor:
                project = Project()
                project._id = project_data['_id']
                project.title = project_data['title']
                project.description = project_data['description']
                project.technologies = project_data.get('technologies', [])
                project.github_url = project_data.get('github_url')
                project.demo_url = project_data.get('demo_url')
                project.image_url = project_data.get('image_url')
                project.user_id = project_data.get('user_id')
                project.created_at = project_data['created_at']
                project.updated_at = project_data['updated_at']
                project.is_featured = project_data.get('is_featured', False)
                project.is_published = project_data.get('is_published', True)
                project.views = project_data.get('views', 0)
                project.likes = project_data.get('likes', 0)
                projects.append(project)
                
        except Exception as e:
            print(f"Error getting projects by user: {e}")
        
        return projects
    
    @staticmethod
    def search_projects(search_term, skip=0, limit=10):
        """Search projects by title, description, or technologies"""
        db = get_db()
        projects = []
        
        try:
            query = {
                'is_published': True,
                '$or': [
                    {'title': {'$regex': search_term, '$options': 'i'}},
                    {'description': {'$regex': search_term, '$options': 'i'}},
                    {'technologies': {'$regex': search_term, '$options': 'i'}}
                ]
            }
            
            cursor = db.projects.find(query).skip(skip).limit(limit).sort('created_at', -1)
            
            for project_data in cursor:
                project = Project()
                project._id = project_data['_id']
                project.title = project_data['title']
                project.description = project_data['description']
                project.technologies = project_data.get('technologies', [])
                project.github_url = project_data.get('github_url')
                project.demo_url = project_data.get('demo_url')
                project.image_url = project_data.get('image_url')
                project.user_id = project_data.get('user_id')
                project.created_at = project_data['created_at']
                project.updated_at = project_data['updated_at']
                project.is_featured = project_data.get('is_featured', False)
                project.is_published = project_data.get('is_published', True)
                project.views = project_data.get('views', 0)
                project.likes = project_data.get('likes', 0)
                projects.append(project)
                
        except Exception as e:
            print(f"Error searching projects: {e}")
        
        return projects
    
    def update(self, data):
        """Update project data"""
        db = get_db()
        update_data = {}
        
        allowed_fields = ['title', 'description', 'technologies', 'github_url', 
                         'demo_url', 'image_url', 'is_featured', 'is_published']
        
        for field in allowed_fields:
            if field in data:
                update_data[field] = data[field]
                setattr(self, field, data[field])
        
        update_data['updated_at'] = datetime.utcnow()
        self.updated_at = update_data['updated_at']
        
        try:
            db.projects.update_one(
                {'_id': self._id},
                {'$set': update_data}
            )
            return True
        except Exception as e:
            print(f"Error updating project: {e}")
            return False
    
    def increment_views(self):
        """Increment project views"""
        db = get_db()
        try:
            db.projects.update_one(
                {'_id': self._id},
                {'$inc': {'views': 1}}
            )
            self.views += 1
            return True
        except Exception as e:
            print(f"Error incrementing views: {e}")
            return False
    
    def increment_likes(self):
        """Increment project likes"""
        db = get_db()
        try:
            db.projects.update_one(
                {'_id': self._id},
                {'$inc': {'likes': 1}}
            )
            self.likes += 1
            return True
        except Exception as e:
            print(f"Error incrementing likes: {e}")
            return False
    
    def delete(self):
        """Delete project from database"""
        db = get_db()
        try:
            result = db.projects.delete_one({'_id': self._id})
            return result.deleted_count > 0
        except Exception as e:
            print(f"Error deleting project: {e}")
            return False
    
    @staticmethod
    def get_project_count():
        """Get total number of published projects"""
        db = get_db()
        try:
            return db.projects.count_documents({'is_published': True})
        except Exception as e:
            print(f"Error getting project count: {e}")
            return 0