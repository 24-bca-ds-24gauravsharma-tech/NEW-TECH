# SEC-PRO Portfolio

A professional portfolio website with full backend integration, showcasing expertise in IoT, Robotics, and Cybersecurity.

## 🚀 Quick Start

Run the entire application with one command:
```bash
# Windows
start.bat
```

Or manually:
```bash
# Start Backend
cd backend
python app.py

# Start Frontend (new terminal)
cd ..
python -m http.server 8000
```

## 📱 Access

- **Portfolio**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin.html  
- **API**: http://localhost:5000

## 🔐 Admin Credentials

- **Username**: admin
- **Password**: admin123

## 🏗️ Architecture

### Frontend
- **HTML5/CSS3/JavaScript**: Modern responsive design
- **Admin Panel**: Full content management system
- **API Integration**: Real-time data updates

### Backend  
- **Python Flask**: RESTful API server
- **Local Database**: JSON-based persistent storage
- **Authentication**: JWT token-based security

## 📁 Project Structure

```
SEC-PRO/
├── 📄 Frontend Files
│   ├── index.html          # Main portfolio
│   ├── admin.html          # Admin panel  
│   ├── projects.html       # Projects page
│   ├── styles.css          # Main styles
│   ├── admin.css          # Admin styles
│   ├── script.js          # Frontend logic
│   └── api-client.js      # API integration
│
├── 📁 backend/
│   ├── app.py             # Main Flask application
│   ├── local_database.py  # Database management
│   ├── requirements.txt   # Dependencies
│   └── local_db/         # Database files
│
└── start.bat             # One-click startup
```

## ⚡ Features

- ✅ **Responsive Design**: Works on all devices
- ✅ **Admin Panel**: Full content management  
- ✅ **Real Database**: Persistent data storage
- ✅ **Project CRUD**: Add, edit, delete projects
- ✅ **Authentication**: Secure admin access
- ✅ **API Integration**: Frontend ↔ Backend communication
- ✅ **Search & Filter**: Find projects easily
- ✅ **Featured Projects**: Highlight important work

## 🛠️ Development

### Requirements
- Python 3.7+
- Modern web browser

### Setup
1. Clone or download the project
2. Install dependencies: `pip install -r backend/requirements.txt`
3. Run: `start.bat` or follow manual startup

### API Endpoints
- `GET /api/projects` - List projects
- `GET /api/projects/featured` - Featured projects  
- `POST /api/auth/admin/login` - Admin login
- `GET /api/admin/dashboard` - Dashboard data
- `POST /api/projects` - Create project
- `PUT /api/projects/{id}` - Update project
- `DELETE /api/projects/{id}` - Delete project

## 📊 Admin Panel Features

- **Dashboard**: Statistics and overview
- **Project Management**: CRUD operations
- **Profile Settings**: Personal information
- **Skills Management**: Organize technical skills  
- **Site Settings**: Customize appearance

## 🔧 Configuration

Edit `backend/.env` for custom settings:
```env
HOST=localhost
PORT=5000  
DEBUG=True
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
```

## 📈 Production Deployment

For production, consider:
1. Set `DEBUG=False` in environment
2. Use strong secret keys
3. Deploy backend to cloud service (Heroku, Railway, etc.)
4. Deploy frontend to static hosting (Vercel, Netlify, etc.)
5. Use real database (MongoDB, PostgreSQL)

## 🎯 License

MIT License - feel free to customize and use for your own portfolio!

---

**Built with ❤️ for showcasing technical expertise in IoT, Robotics, and Cybersecurity**