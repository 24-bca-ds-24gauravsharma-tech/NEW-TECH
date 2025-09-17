#!/usr/bin/env python3
"""
SEC-PRO Portfolio Diagnostic Script
Helps identify and resolve 404 errors and connection issues
"""

import http.server
import socketserver
import os
import sys
import time
import webbrowser
from threading import Thread
import requests
import subprocess

def print_header(title):
    print(f"\n{'='*50}")
    print(f"  {title}")
    print(f"{'='*50}")

def print_status(message, status="INFO"):
    colors = {
        "SUCCESS": "\033[92m✅",
        "ERROR": "\033[91m❌", 
        "WARNING": "\033[93m⚠️",
        "INFO": "\033[94mℹ️"
    }
    print(f"{colors.get(status, colors['INFO'])} {message}\033[0m")

def check_files():
    """Check if all required files exist"""
    print_header("File System Check")
    
    required_files = [
        "index.html",
        "admin.html", 
        "projects.html",
        "styles.css",
        "admin.css",
        "projects.css",
        "script.js",
        "admin.js",
        "api-client.js"
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print_status(f"Found: {file}", "SUCCESS")
        else:
            print_status(f"Missing: {file}", "ERROR")
            all_exist = False
    
    return all_exist

def test_backend():
    """Test if backend is running"""
    print_header("Backend Connection Test")
    
    try:
        response = requests.get("http://localhost:5000/api/health", timeout=5)
        if response.status_code == 200:
            print_status("Backend is running on port 5000", "SUCCESS")
            data = response.json()
            print_status(f"API Status: {data.get('status', 'unknown')}", "INFO")
            return True
        else:
            print_status(f"Backend responded with status {response.status_code}", "WARNING")
            return False
    except requests.exceptions.ConnectionError:
        print_status("Backend is not running on port 5000", "ERROR")
        return False
    except Exception as e:
        print_status(f"Error testing backend: {str(e)}", "ERROR")
        return False

def test_frontend():
    """Test if frontend is accessible"""
    print_header("Frontend Connection Test")
    
    try:
        response = requests.get("http://localhost:8000", timeout=5)
        if response.status_code == 200:
            print_status("Frontend is running on port 8000", "SUCCESS")
            return True
        else:
            print_status(f"Frontend responded with status {response.status_code}", "WARNING")
            return False
    except requests.exceptions.ConnectionError:
        print_status("Frontend is not running on port 8000", "ERROR")
        return False
    except Exception as e:
        print_status(f"Error testing frontend: {str(e)}", "ERROR")
        return False

def start_frontend_server():
    """Start the frontend HTTP server"""
    print_header("Starting Frontend Server")
    
    try:
        # Change to the directory containing the HTML files
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        print_status(f"Starting server in: {os.getcwd()}", "INFO")
        
        # Start HTTP server
        handler = http.server.SimpleHTTPRequestHandler
        
        with socketserver.TCPServer(("", 8000), handler) as httpd:
            print_status("Frontend server starting on http://localhost:8000", "SUCCESS")
            print_status("Press Ctrl+C to stop the server", "INFO")
            print()
            print("Available URLs:")
            print("  • Portfolio: http://localhost:8000/index.html")
            print("  • Admin Panel: http://localhost:8000/admin.html")
            print("  • Projects: http://localhost:8000/projects.html")
            print()
            
            # Open browser
            try:
                webbrowser.open("http://localhost:8000/index.html")
                print_status("Opened browser to portfolio", "SUCCESS")
            except:
                print_status("Could not open browser automatically", "WARNING")
            
            # Serve forever
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print_status("\nServer stopped by user", "INFO")
    except OSError as e:
        if "Address already in use" in str(e):
            print_status("Port 8000 is already in use", "ERROR")
            print_status("Try stopping other servers or use a different port", "INFO")
        else:
            print_status(f"Error starting server: {str(e)}", "ERROR")
    except Exception as e:
        print_status(f"Unexpected error: {str(e)}", "ERROR")

def start_backend_server():
    """Start the backend server"""
    print_header("Starting Backend Server")
    
    backend_path = os.path.join("backend", "app.py")
    if not os.path.exists(backend_path):
        print_status("Backend app.py not found", "ERROR")
        return False
    
    try:
        print_status("Starting backend server...", "INFO")
        # Start backend server in background
        process = subprocess.Popen([sys.executable, backend_path], 
                                 cwd="backend",
                                 stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE)
        
        # Give it a moment to start
        time.sleep(3)
        
        # Check if it's running
        if test_backend():
            print_status("Backend started successfully", "SUCCESS")
            return True
        else:
            print_status("Backend failed to start properly", "ERROR")
            return False
            
    except Exception as e:
        print_status(f"Error starting backend: {str(e)}", "ERROR")
        return False

def main():
    print_header("SEC-PRO Portfolio Diagnostic Tool")
    
    # Check current directory
    print_status(f"Current directory: {os.getcwd()}", "INFO")
    
    # Check files
    files_ok = check_files()
    if not files_ok:
        print_status("Some required files are missing!", "ERROR")
        return
    
    # Test current servers
    backend_running = test_backend()
    frontend_running = test_frontend()
    
    if backend_running and frontend_running:
        print_header("System Status")
        print_status("Both servers are already running!", "SUCCESS")
        print_status("Portfolio: http://localhost:8000/index.html", "INFO")
        print_status("Admin Panel: http://localhost:8000/admin.html", "INFO")
        return
    
    # Show options
    print_header("Available Options")
    print("1. Start Frontend Server Only (Port 8000)")
    print("2. Start Backend Server Only (Port 5000)")
    print("3. Start Both Servers")
    print("4. Test Connections Only")
    print("5. Exit")
    
    try:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            start_frontend_server()
        elif choice == "2":
            start_backend_server()
        elif choice == "3":
            print_status("Starting both servers...", "INFO")
            backend_ok = start_backend_server()
            if backend_ok:
                time.sleep(2)
                start_frontend_server()
        elif choice == "4":
            test_backend()
            test_frontend()
        elif choice == "5":
            print_status("Goodbye!", "INFO")
        else:
            print_status("Invalid choice", "ERROR")
            
    except KeyboardInterrupt:
        print_status("\nOperation cancelled by user", "INFO")
    except Exception as e:
        print_status(f"Error: {str(e)}", "ERROR")

if __name__ == "__main__":
    main()