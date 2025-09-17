"""
Simple JSON-based local database for development and testing
This provides persistent storage without requiring MongoDB installation
"""
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
import uuid

class LocalDatabase:
    def __init__(self, db_path: str = "local_db"):
        """Initialize local database with JSON files"""
        self.db_path = db_path
        self.data_dir = os.path.join(os.path.dirname(__file__), db_path)
        
        # Ensure database directory exists
        os.makedirs(self.data_dir, exist_ok=True)
        
        # Initialize collections
        self.collections = {
            'users': 'users.json',
            'projects': 'projects.json',
            'admin': 'admin.json',
            'settings': 'settings.json'
        }
        
        # Initialize empty collections if they don't exist
        self._init_collections()
    
    def _init_collections(self):
        """Initialize collections with default data if they don't exist"""
        for collection_name, filename in self.collections.items():
            file_path = os.path.join(self.data_dir, filename)
            
            if not os.path.exists(file_path):
                # Initialize with default data based on collection type
                default_data = self._get_default_data(collection_name)
                self._write_json(file_path, default_data)
    
    def _get_default_data(self, collection_name: str) -> List[Dict]:
        """Get default data for each collection"""
        current_time = datetime.utcnow().isoformat() + 'Z'
        
        if collection_name == 'admin':
            return [{
                "_id": str(uuid.uuid4()),
                "username": "admin",
                "email": "admin@secpro.com",
                "password_hash": "$2b$12$LQv3c1yqBwDTwhs2.ZNMkOqZhxXZ5O5O5kL8VL/7aEQ7Z7Y7WL6Xa",  # admin123
                "role": "super_admin",
                "created_at": current_time,
                "updated_at": current_time,
                "is_active": True,
                "last_login": None
            }]
        
        elif collection_name == 'projects':
            return [
                {
                    "_id": str(uuid.uuid4()),
                    "title": "Smart IoT Home Automation",
                    "description": "A comprehensive home automation system using IoT sensors and devices for intelligent control of lighting, temperature, and security.",
                    "technologies": ["Arduino", "Raspberry Pi", "MQTT", "Node.js", "React"],
                    "github_url": "https://github.com/gaurav/smart-home-iot",
                    "demo_url": "https://smart-home-demo.com",
                    "image_url": "https://via.placeholder.com/400x300/2c3e50/ffffff?text=IoT+Home",
                    "category": "iot",
                    "user_id": None,
                    "created_at": current_time,
                    "updated_at": current_time,
                    "is_featured": True,
                    "is_published": True,
                    "views": 234,
                    "likes": 42
                },
                {
                    "_id": str(uuid.uuid4()),
                    "title": "Autonomous Security Robot",
                    "description": "An autonomous robot equipped with computer vision and AI for intelligent security patrol and threat detection.",
                    "technologies": ["ROS", "Python", "OpenCV", "TensorFlow", "Lidar"],
                    "github_url": "https://github.com/gaurav/security-robot",
                    "demo_url": None,
                    "image_url": "https://via.placeholder.com/400x300/34495e/ffffff?text=Security+Robot",
                    "category": "robotics",
                    "user_id": None,
                    "created_at": current_time,
                    "updated_at": current_time,
                    "is_featured": True,
                    "is_published": True,
                    "views": 189,
                    "likes": 31
                },
                {
                    "_id": str(uuid.uuid4()),
                    "title": "Network Vulnerability Scanner",
                    "description": "Advanced network security scanner that identifies vulnerabilities and provides detailed security assessment reports.",
                    "technologies": ["Python", "Nmap", "Scapy", "Django", "PostgreSQL"],
                    "github_url": "https://github.com/gaurav/vuln-scanner",
                    "demo_url": "https://scanner-demo.com",
                    "image_url": "https://via.placeholder.com/400x300/e74c3c/ffffff?text=Security+Scanner",
                    "category": "cybersecurity",
                    "user_id": None,
                    "created_at": current_time,
                    "updated_at": current_time,
                    "is_featured": False,
                    "is_published": True,
                    "views": 156,
                    "likes": 28
                },
                {
                    "_id": str(uuid.uuid4()),
                    "title": "Industrial IoT Monitoring",
                    "description": "Real-time monitoring system for industrial equipment using IoT sensors and predictive analytics.",
                    "technologies": ["Python", "InfluxDB", "Grafana", "MQTT", "Docker"],
                    "github_url": "https://github.com/gaurav/industrial-iot",
                    "demo_url": None,
                    "image_url": "https://via.placeholder.com/400x300/27ae60/ffffff?text=Industrial+IoT",
                    "category": "iot",
                    "user_id": None,
                    "created_at": current_time,
                    "updated_at": current_time,
                    "is_featured": False,
                    "is_published": True,
                    "views": 198,
                    "likes": 35
                },
                {
                    "_id": str(uuid.uuid4()),
                    "title": "Robotic Arm Control System",
                    "description": "Precise control system for industrial robotic arms with computer vision for object recognition and manipulation.",
                    "technologies": ["C++", "ROS", "OpenCV", "Qt", "Arduino"],
                    "github_url": "https://github.com/gaurav/robotic-arm",
                    "demo_url": "https://robot-arm-demo.com",
                    "image_url": "https://via.placeholder.com/400x300/9b59b6/ffffff?text=Robotic+Arm",
                    "category": "robotics",
                    "user_id": None,
                    "created_at": current_time,
                    "updated_at": current_time,
                    "is_featured": True,
                    "is_published": True,
                    "views": 267,
                    "likes": 48
                },
                {
                    "_id": str(uuid.uuid4()),
                    "title": "Encrypted Communication System",
                    "description": "Secure end-to-end encrypted messaging system with advanced cryptography and zero-knowledge architecture.",
                    "technologies": ["Node.js", "WebRTC", "Cryptography", "React", "WebSocket"],
                    "github_url": "https://github.com/gaurav/secure-chat",
                    "demo_url": "https://secure-chat-demo.com",
                    "image_url": "https://via.placeholder.com/400x300/f39c12/ffffff?text=Secure+Chat",
                    "category": "cybersecurity",
                    "user_id": None,
                    "created_at": current_time,
                    "updated_at": current_time,
                    "is_featured": False,
                    "is_published": True,
                    "views": 145,
                    "likes": 22
                }
            ]
        
        elif collection_name == 'users':
            return [{
                "_id": str(uuid.uuid4()),
                "username": "gaurav",
                "email": "gaurav@example.com",
                "password_hash": "$2b$12$example_hash",
                "full_name": "Gaurav",
                "created_at": current_time,
                "updated_at": current_time,
                "is_active": True
            }]
        
        elif collection_name == 'settings':
            return [{
                "_id": str(uuid.uuid4()),
                "site_title": "Gaurav - IoT, Robotics & Cybersecurity",
                "meta_description": "Portfolio of Gaurav - Specialist in IoT, Robotics, and Cybersecurity solutions.",
                "meta_keywords": "IoT, Robotics, Cybersecurity, Portfolio, Tech",
                "color_scheme": "earth",
                "dark_mode": True,
                "animations": True,
                "contact_form": True,
                "contact_email": "contact@gaurav.dev",
                "email_notifications": True,
                "created_at": current_time,
                "updated_at": current_time
            }]
        
        return []
    
    def _read_json(self, file_path: str) -> List[Dict]:
        """Read JSON file and return data"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def _write_json(self, file_path: str, data: List[Dict]):
        """Write data to JSON file"""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
    
    def get_collection_path(self, collection: str) -> str:
        """Get file path for collection"""
        if collection not in self.collections:
            raise ValueError(f"Collection '{collection}' not found")
        return os.path.join(self.data_dir, self.collections[collection])
    
    # CRUD Operations
    def find_all(self, collection: str, filters: Dict = None, skip: int = 0, limit: int = None) -> List[Dict]:
        """Find all documents in collection with optional filters"""
        file_path = self.get_collection_path(collection)
        data = self._read_json(file_path)
        
        # Apply filters
        if filters:
            filtered_data = []
            for doc in data:
                match = True
                for key, value in filters.items():
                    if key not in doc or doc[key] != value:
                        match = False
                        break
                if match:
                    filtered_data.append(doc)
            data = filtered_data
        
        # Apply pagination
        if skip > 0:
            data = data[skip:]
        if limit:
            data = data[:limit]
        
        return data
    
    def find_one(self, collection: str, filters: Dict) -> Optional[Dict]:
        """Find one document in collection"""
        file_path = self.get_collection_path(collection)
        data = self._read_json(file_path)
        
        for doc in data:
            match = True
            for key, value in filters.items():
                if key not in doc or doc[key] != value:
                    match = False
                    break
            if match:
                return doc
        
        return None
    
    def insert_one(self, collection: str, document: Dict) -> str:
        """Insert one document into collection"""
        file_path = self.get_collection_path(collection)
        data = self._read_json(file_path)
        
        # Add ID and timestamps if not present
        if '_id' not in document:
            document['_id'] = str(uuid.uuid4())
        
        current_time = datetime.utcnow().isoformat() + 'Z'
        if 'created_at' not in document:
            document['created_at'] = current_time
        document['updated_at'] = current_time
        
        data.append(document)
        self._write_json(file_path, data)
        
        return document['_id']
    
    def update_one(self, collection: str, filters: Dict, update_data: Dict) -> bool:
        """Update one document in collection"""
        file_path = self.get_collection_path(collection)
        data = self._read_json(file_path)
        
        for i, doc in enumerate(data):
            match = True
            for key, value in filters.items():
                if key not in doc or doc[key] != value:
                    match = False
                    break
            
            if match:
                # Update document
                data[i].update(update_data)
                data[i]['updated_at'] = datetime.utcnow().isoformat() + 'Z'
                self._write_json(file_path, data)
                return True
        
        return False
    
    def delete_one(self, collection: str, filters: Dict) -> bool:
        """Delete one document from collection"""
        file_path = self.get_collection_path(collection)
        data = self._read_json(file_path)
        
        for i, doc in enumerate(data):
            match = True
            for key, value in filters.items():
                if key not in doc or doc[key] != value:
                    match = False
                    break
            
            if match:
                data.pop(i)
                self._write_json(file_path, data)
                return True
        
        return False
    
    def count_documents(self, collection: str, filters: Dict = None) -> int:
        """Count documents in collection"""
        data = self.find_all(collection, filters)
        return len(data)
    
    def search(self, collection: str, query: str, fields: List[str], skip: int = 0, limit: int = None) -> List[Dict]:
        """Search documents in collection"""
        file_path = self.get_collection_path(collection)
        data = self._read_json(file_path)
        
        # Simple text search
        results = []
        query_lower = query.lower()
        
        for doc in data:
            match = False
            for field in fields:
                if field in doc and doc[field]:
                    field_value = str(doc[field]).lower()
                    if query_lower in field_value:
                        match = True
                        break
                    # Special handling for arrays (like technologies)
                    elif isinstance(doc[field], list):
                        for item in doc[field]:
                            if query_lower in str(item).lower():
                                match = True
                                break
            
            if match:
                results.append(doc)
        
        # Apply pagination
        if skip > 0:
            results = results[skip:]
        if limit:
            results = results[:limit]
        
        return results

# Global database instance
local_db = LocalDatabase()

def get_local_db():
    """Get local database instance"""
    return local_db