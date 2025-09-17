# SEC-PRO Backend API

A comprehensive Python Flask + MongoDB backend for the SEC-PRO website.

## Features

- **User Management**: Registration, authentication, profile management
- **Project Management**: CRUD operations for projects with search and filtering
- **Admin Panel**: Admin authentication and management dashboard
- **JWT Authentication**: Secure token-based authentication
- **MongoDB Integration**: Robust database operations with proper indexing
- **Data Validation**: Comprehensive input validation and sanitization
- **CORS Support**: Cross-origin resource sharing for frontend integration
- **Error Handling**: Proper error responses and logging

## Technology Stack

- **Framework**: Flask 2.3.3
- **Database**: MongoDB with PyMongo 4.6.0
- **Authentication**: JWT tokens with PyJWT 2.8.0
- **Password Hashing**: bcrypt 4.1.2
- **Validation**: Custom validators with regex patterns
- **CORS**: Flask-CORS 4.0.0
- **Environment**: python-dotenv 1.0.0

## Project Structure

```
backend/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── .env.template         # Environment template
├── config/
│   └── database.py       # MongoDB configuration
├── models/
│   ├── user.py          # User model
│   ├── project.py       # Project model
│   └── admin.py         # Admin model
├── routes/
│   ├── auth_routes.py   # Authentication endpoints
│   ├── user_routes.py   # User management endpoints
│   ├── project_routes.py # Project CRUD endpoints
│   └── admin_routes.py  # Admin panel endpoints
└── utils/
    ├── auth.py          # Authentication utilities
    └── validators.py    # Data validation utilities
```

## Installation & Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. MongoDB Setup

Make sure MongoDB is installed and running on your system:

```bash
# Start MongoDB service (varies by OS)
# Windows: Start MongoDB service from Services
# macOS: brew services start mongodb/brew/mongodb-community
# Linux: sudo systemctl start mongod
```

### 3. Environment Configuration

Copy the environment template and configure your settings:

```bash
cp .env.template .env
```

Edit `.env` file with your MongoDB connection string and other settings:

```env
# MongoDB Configuration
MONGODB_URI=mongodb://localhost:27017/sec_pro_db
MONGODB_DB_NAME=sec_pro_db

# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DEBUG=True

# JWT Configuration
JWT_SECRET_KEY=your-jwt-secret-key-here
JWT_ACCESS_TOKEN_EXPIRES=3600

# CORS Configuration
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:5500

# Server Configuration
HOST=localhost
PORT=5000
```

### 4. Run the Application

```bash
python app.py
```

The API will be available at: `http://localhost:5000`

## API Endpoints

### Authentication (`/api/auth`)

- `POST /register` - Register new user
- `POST /login` - User login
- `GET /profile` - Get current user profile
- `POST /admin/login` - Admin login
- `GET /admin/profile` - Get current admin profile
- `POST /admin/create` - Create new admin (super admin only)
- `POST /logout` - Logout
- `POST /verify-token` - Verify JWT token

### Users (`/api/users`)

- `GET /` - Get all users (admin only)
- `GET /{user_id}` - Get user by ID
- `GET /{user_id}/projects` - Get user's projects
- `GET /me` - Get current user profile
- `PUT /me` - Update current user profile
- `GET /me/projects` - Get current user's projects
- `DELETE /me/delete` - Delete current user account
- `PUT /{user_id}/deactivate` - Deactivate user (admin only)
- `DELETE /{user_id}/delete` - Delete user (admin only)

### Projects (`/api/projects`)

- `GET /` - Get all projects with pagination
- `GET /featured` - Get featured projects
- `GET /search` - Search projects
- `GET /{project_id}` - Get project by ID
- `POST /` - Create new project (auth required)
- `PUT /{project_id}` - Update project (auth required)
- `DELETE /{project_id}` - Delete project (auth required)
- `POST /{project_id}/like` - Like a project
- `PUT /admin/{project_id}/feature` - Toggle featured status (admin only)
- `PUT /admin/{project_id}/publish` - Toggle published status (admin only)

### Admin (`/api/admin`)

- `GET /dashboard` - Get dashboard statistics
- `GET /admins` - Get all admins
- `GET /admins/{admin_id}` - Get admin by ID
- `POST /admins` - Create new admin (super admin only)
- `PUT /admins/{admin_id}` - Update admin (super admin only)
- `DELETE /admins/{admin_id}` - Delete admin (super admin only)
- `GET /users` - Get all users with details
- `GET /projects` - Get all projects with details

### Health Check (`/api`)

- `GET /health` - Health check endpoint
- `GET /` - API information

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

### Default Admin Account

When the application starts, a default admin account is created:

- **Username**: `admin`
- **Password**: `admin123`
- **Role**: `super_admin`

**⚠️ Important**: Change the default admin password immediately in production!

## Database Models

### User Model
- `username` (unique)
- `email` (unique)
- `password_hash`
- `full_name`
- `created_at`
- `updated_at`
- `is_active`

### Project Model
- `title`
- `description`
- `technologies[]`
- `github_url`
- `demo_url`
- `image_url`
- `user_id`
- `created_at`
- `updated_at`
- `is_featured`
- `is_published`
- `views`
- `likes`

### Admin Model
- `username` (unique)
- `email` (unique)
- `password_hash`
- `role` (admin/super_admin)
- `created_at`
- `updated_at`
- `is_active`
- `last_login`

## Data Validation

The API includes comprehensive data validation:

- **Email**: Valid email format
- **Password**: Minimum 6 characters with letters and numbers
- **Username**: 3-50 characters, alphanumeric and underscores only
- **URLs**: Valid HTTP/HTTPS URL format
- **Project Data**: Title and description required, length limits

## Error Handling

The API returns consistent error responses:

```json
{
  "error": "Error Type",
  "message": "Detailed error message",
  "details": ["Validation errors if applicable"]
}
```

HTTP Status Codes:
- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `409` - Conflict
- `500` - Internal Server Error

## Development

### Running in Development Mode

The application automatically runs in development mode when `DEBUG=True` in the `.env` file.

### Testing API Endpoints

You can test the API using tools like:
- **Postman**
- **curl**
- **HTTPie**
- **Insomnia**

Example using curl:

```bash
# Register a new user
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"test123"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"test123"}'
```

### Adding New Features

1. Create/modify models in `models/`
2. Add validation in `utils/validators.py`
3. Create/update routes in `routes/`
4. Register blueprints in `app.py`

## Security Features

- Password hashing with bcrypt
- JWT token expiration
- Input validation and sanitization
- CORS configuration
- Admin role-based access control
- Database indexes for performance

## Production Deployment

For production deployment:

1. Set `DEBUG=False` in environment variables
2. Use strong secret keys
3. Configure proper MongoDB connection
4. Set up reverse proxy (nginx)
5. Use process manager (PM2, supervisord)
6. Configure SSL/HTTPS
7. Set up monitoring and logging

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.