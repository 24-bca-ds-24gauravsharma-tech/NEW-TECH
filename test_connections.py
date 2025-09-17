#!/usr/bin/env python3
"""
SEC-PRO Connection Test Script
Tests all API endpoints and verifies the system is working properly
"""

import requests
import json
import sys
import time
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:5000"
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_header(title):
    print(f"\n{Colors.BLUE}{Colors.BOLD}{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}{Colors.END}")

def print_success(message):
    print(f"{Colors.GREEN}✅ {message}{Colors.END}")

def print_error(message):
    print(f"{Colors.RED}❌ {message}{Colors.END}")

def print_warning(message):
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.END}")

def print_info(message):
    print(f"{Colors.BLUE}ℹ️  {message}{Colors.END}")

def test_endpoint(method, endpoint, data=None, headers=None, expected_status=200):
    """Test an API endpoint and return the response"""
    try:
        url = f"{BASE_URL}{endpoint}"
        
        if method.upper() == "GET":
            response = requests.get(url, headers=headers)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, headers=headers)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data, headers=headers)
        elif method.upper() == "DELETE":
            response = requests.delete(url, headers=headers)
        else:
            print_error(f"Unsupported HTTP method: {method}")
            return None
        
        if response.status_code == expected_status:
            print_success(f"{method} {endpoint} - Status: {response.status_code}")
            return response
        else:
            print_error(f"{method} {endpoint} - Expected: {expected_status}, Got: {response.status_code}")
            if response.text:
                print(f"    Response: {response.text[:200]}...")
            return None
            
    except requests.exceptions.ConnectionError:
        print_error(f"Connection failed to {url}")
        print_warning("Make sure the backend server is running on http://localhost:5000")
        return None
    except Exception as e:
        print_error(f"Error testing {endpoint}: {str(e)}")
        return None

def main():
    print_header("SEC-PRO Portfolio System Connection Test")
    print(f"Testing API endpoints at: {BASE_URL}")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test results
    total_tests = 0
    passed_tests = 0
    
    # 1. Test Health Check
    print_header("1. Health Check")
    total_tests += 1
    response = test_endpoint("GET", "/api/health")
    if response:
        passed_tests += 1
        try:
            data = response.json()
            print_info(f"API Status: {data.get('status', 'unknown')}")
            print_info(f"Database: {data.get('database', 'unknown')}")
        except:
            pass
    
    # 2. Test Basic Routes
    print_header("2. Basic Routes")
    
    total_tests += 1
    response = test_endpoint("GET", "/")
    if response:
        passed_tests += 1
    
    # 3. Test Authentication
    print_header("3. Authentication Tests")
    
    # Test admin login
    total_tests += 1
    login_data = {
        "username": ADMIN_USERNAME,
        "password": ADMIN_PASSWORD
    }
    response = test_endpoint("POST", "/api/auth/admin/login", data=login_data)
    
    admin_token = None
    if response:
        passed_tests += 1
        try:
            data = response.json()
            admin_token = data.get('token')
            if admin_token:
                print_success(f"Admin login successful - Token received")
            else:
                print_error("No token received from login")
        except:
            print_error("Failed to parse login response")
    
    # Test token verification
    if admin_token:
        total_tests += 1
        headers = {"Authorization": f"Bearer {admin_token}"}
        response = test_endpoint("POST", "/api/auth/verify-token", headers=headers)
        if response:
            passed_tests += 1
    
    # 4. Test Project Endpoints
    print_header("4. Project Endpoints")
    
    # Get all projects
    total_tests += 1
    response = test_endpoint("GET", "/api/projects")
    if response:
        passed_tests += 1
        try:
            data = response.json()
            projects = data.get('projects', [])
            print_info(f"Found {len(projects)} projects")
            pagination = data.get('pagination', {})
            print_info(f"Pagination: Page {pagination.get('page', 1)} of {pagination.get('pages', 1)}")
        except:
            pass
    
    # Get featured projects
    total_tests += 1
    response = test_endpoint("GET", "/api/projects/featured")
    if response:
        passed_tests += 1
        try:
            data = response.json()
            featured = data.get('featured_projects', [])
            print_info(f"Found {len(featured)} featured projects")
        except:
            pass
    
    # Search projects
    total_tests += 1
    response = test_endpoint("GET", "/api/projects/search?q=IoT")
    if response:
        passed_tests += 1
        try:
            data = response.json()
            results = data.get('projects', [])
            print_info(f"Search for 'IoT' returned {len(results)} results")
        except:
            pass
    
    # 5. Test Admin Endpoints
    print_header("5. Admin Endpoints")
    
    # Get admin dashboard
    total_tests += 1
    headers = {"Authorization": f"Bearer {admin_token}"} if admin_token else None
    response = test_endpoint("GET", "/api/admin/dashboard", headers=headers)
    if response:
        passed_tests += 1
        try:
            data = response.json()
            dashboard = data.get('dashboard', {})
            stats = dashboard.get('statistics', {})
            projects_stats = stats.get('projects', {})
            print_info(f"Dashboard - Total Projects: {projects_stats.get('total', 0)}")
            print_info(f"Dashboard - Published Projects: {projects_stats.get('published', 0)}")
            print_info(f"Dashboard - Featured Projects: {projects_stats.get('featured', 0)}")
        except:
            pass
    
    # Get admin projects
    total_tests += 1
    response = test_endpoint("GET", "/api/admin/projects", headers=headers)
    if response:
        passed_tests += 1
        try:
            data = response.json()
            projects = data.get('projects', [])
            print_info(f"Admin view - {len(projects)} projects loaded")
        except:
            pass
    
    # 6. Test CRUD Operations
    print_header("6. CRUD Operations Test")
    
    # Create a test project
    total_tests += 1
    test_project = {
        "title": "Test Project",
        "description": "This is a test project created by the connection test script",
        "technologies": ["Python", "Testing"],
        "category": "test",
        "is_published": False
    }
    response = test_endpoint("POST", "/api/projects", data=test_project, headers=headers, expected_status=201)
    
    created_project_id = None
    if response:
        passed_tests += 1
        try:
            data = response.json()
            created_project_id = data.get('project', {}).get('_id')
            print_success(f"Test project created with ID: {created_project_id}")
        except:
            pass
    
    # Update the test project
    if created_project_id:
        total_tests += 1
        update_data = {
            "title": "Updated Test Project",
            "description": "This project has been updated by the test script"
        }
        response = test_endpoint("PUT", f"/api/projects/{created_project_id}", 
                                data=update_data, headers=headers)
        if response:
            passed_tests += 1
    
    # Delete the test project
    if created_project_id:
        total_tests += 1
        response = test_endpoint("DELETE", f"/api/projects/{created_project_id}", headers=headers)
        if response:
            passed_tests += 1
            print_success("Test project cleaned up successfully")
    
    # 7. Test Frontend Files
    print_header("7. Frontend Files Check")
    
    import os
    frontend_files = [
        "index.html",
        "admin.html", 
        "projects.html",
        "styles.css",
        "admin.css",
        "projects.css",
        "script.js",
        "admin.js",
        "api-client.js",
        "start.bat"
    ]
    
    for file in frontend_files:
        total_tests += 1
        if os.path.exists(file):
            passed_tests += 1
            print_success(f"Frontend file exists: {file}")
        else:
            print_error(f"Frontend file missing: {file}")
    
    # 8. Test Database Files
    print_header("8. Database Files Check")
    
    db_files = [
        "backend/local_db/admin.json",
        "backend/local_db/projects.json",
        "backend/local_db/users.json",
        "backend/local_db/settings.json"
    ]
    
    for file in db_files:
        total_tests += 1
        if os.path.exists(file):
            passed_tests += 1
            print_success(f"Database file exists: {file}")
            
            # Check if file has valid JSON content
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    print_info(f"  Contains {len(data)} records")
            except:
                print_warning(f"  File exists but contains invalid JSON")
        else:
            print_error(f"Database file missing: {file}")
    
    # Summary
    print_header("Test Summary")
    
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {Colors.GREEN}{passed_tests}{Colors.END}")
    print(f"Failed: {Colors.RED}{total_tests - passed_tests}{Colors.END}")
    print(f"Success Rate: {Colors.GREEN if success_rate >= 80 else Colors.YELLOW if success_rate >= 60 else Colors.RED}{success_rate:.1f}%{Colors.END}")
    
    if success_rate >= 80:
        print_success("System is working well! ✨")
        print_info("You can start both frontend and backend using: start.bat")
        print_info("Frontend: http://localhost:8000")
        print_info("Backend API: http://localhost:5000")
        print_info("Admin Panel: http://localhost:8000/admin.html")
    elif success_rate >= 60:
        print_warning("System is partially working. Some issues need attention.")
    else:
        print_error("System has significant issues that need to be resolved.")
    
    print_header("Connection Analysis")
    
    # Connection verification
    connections = {
        "Backend API": passed_tests >= 5,
        "Database": os.path.exists("backend/local_db/admin.json"),
        "Frontend Files": all(os.path.exists(f) for f in ["index.html", "admin.html", "api-client.js"]),
        "Admin Authentication": admin_token is not None,
        "Project Management": created_project_id is not None
    }
    
    print("\nConnection Status:")
    for component, status in connections.items():
        if status:
            print_success(f"{component}: Connected/Working")
        else:
            print_error(f"{component}: Issues detected")
    
    # Recommendations
    print("\nRecommendations:")
    if not connections["Backend API"]:
        print("• Start the backend server: python backend/app.py")
    if not connections["Frontend Files"]:
        print("• Ensure all frontend files are in the project root directory")
    if not connections["Database"]:
        print("• Run the backend once to initialize the database")
    
    return success_rate >= 80

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print_warning("\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        sys.exit(1)