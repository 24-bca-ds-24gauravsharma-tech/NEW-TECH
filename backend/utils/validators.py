"""
Data validation utilities
"""
import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    if not email:
        return False, "Email is required"
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False, "Invalid email format"
    
    return True, None

def validate_password(password):
    """Validate password strength"""
    if not password:
        return False, "Password is required"
    
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"
    
    # Check for at least one letter and one number
    if not re.search(r'[A-Za-z]', password):
        return False, "Password must contain at least one letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one number"
    
    return True, None

def validate_username(username):
    """Validate username"""
    if not username:
        return False, "Username is required"
    
    if len(username) < 3:
        return False, "Username must be at least 3 characters long"
    
    if len(username) > 50:
        return False, "Username must be less than 50 characters"
    
    # Only allow alphanumeric characters and underscores
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "Username can only contain letters, numbers, and underscores"
    
    return True, None

def validate_project_data(data):
    """Validate project data"""
    errors = []
    
    # Required fields
    if not data.get('title'):
        errors.append("Project title is required")
    elif len(data['title']) > 200:
        errors.append("Project title must be less than 200 characters")
    
    if not data.get('description'):
        errors.append("Project description is required")
    elif len(data['description']) > 1000:
        errors.append("Project description must be less than 1000 characters")
    
    # Optional fields validation
    if data.get('github_url'):
        if not validate_url(data['github_url']):
            errors.append("Invalid GitHub URL format")
    
    if data.get('demo_url'):
        if not validate_url(data['demo_url']):
            errors.append("Invalid demo URL format")
    
    if data.get('image_url'):
        if not validate_url(data['image_url']):
            errors.append("Invalid image URL format")
    
    if data.get('technologies'):
        if not isinstance(data['technologies'], list):
            errors.append("Technologies must be a list")
        elif len(data['technologies']) > 20:
            errors.append("Maximum 20 technologies allowed")
    
    return len(errors) == 0, errors

def validate_url(url):
    """Validate URL format"""
    if not url:
        return False
    
    pattern = r'^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$'
    return re.match(pattern, url) is not None

def validate_user_registration(data):
    """Validate user registration data"""
    errors = []
    
    # Username validation
    is_valid, error = validate_username(data.get('username'))
    if not is_valid:
        errors.append(error)
    
    # Email validation
    is_valid, error = validate_email(data.get('email'))
    if not is_valid:
        errors.append(error)
    
    # Password validation
    is_valid, error = validate_password(data.get('password'))
    if not is_valid:
        errors.append(error)
    
    # Full name validation (optional)
    if data.get('full_name') and len(data['full_name']) > 100:
        errors.append("Full name must be less than 100 characters")
    
    return len(errors) == 0, errors

def validate_user_login(data):
    """Validate user login data"""
    errors = []
    
    if not data.get('username') and not data.get('email'):
        errors.append("Username or email is required")
    
    if not data.get('password'):
        errors.append("Password is required")
    
    return len(errors) == 0, errors

def validate_admin_data(data):
    """Validate admin data"""
    errors = []
    
    # Username validation
    if data.get('username'):
        is_valid, error = validate_username(data['username'])
        if not is_valid:
            errors.append(error)
    
    # Email validation
    if data.get('email'):
        is_valid, error = validate_email(data['email'])
        if not is_valid:
            errors.append(error)
    
    # Password validation
    if data.get('password'):
        is_valid, error = validate_password(data['password'])
        if not is_valid:
            errors.append(error)
    
    # Role validation
    if data.get('role') and data['role'] not in ['admin', 'super_admin']:
        errors.append("Invalid role. Must be 'admin' or 'super_admin'")
    
    return len(errors) == 0, errors

def sanitize_string(text, max_length=None):
    """Sanitize and trim string input"""
    if not text:
        return ""
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    # Limit length if specified
    if max_length and len(text) > max_length:
        text = text[:max_length]
    
    return text

def validate_pagination_params(page, limit):
    """Validate pagination parameters"""
    try:
        page = int(page) if page else 1
        limit = int(limit) if limit else 10
        
        # Ensure positive values
        page = max(1, page)
        limit = max(1, min(100, limit))  # Max 100 items per page
        
        skip = (page - 1) * limit
        
        return page, limit, skip
    except (ValueError, TypeError):
        return 1, 10, 0

def validate_search_query(query):
    """Validate search query"""
    if not query:
        return False, "Search query is required"
    
    query = query.strip()
    
    if len(query) < 2:
        return False, "Search query must be at least 2 characters long"
    
    if len(query) > 100:
        return False, "Search query must be less than 100 characters"
    
    return True, query