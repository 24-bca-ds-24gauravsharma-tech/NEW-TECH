"""
Database configuration and connection management
"""
import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Database:
    """MongoDB database connection manager"""
    
    def __init__(self):
        self.client = None
        self.db = None
        self.mongodb_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/sec_pro_db')
        self.db_name = os.getenv('MONGODB_DB_NAME', 'sec_pro_db')
    
    def connect(self):
        """Establish connection to MongoDB"""
        try:
            self.client = MongoClient(
                self.mongodb_uri,
                serverSelectionTimeoutMS=5000  # 5 second timeout
            )
            
            # Test the connection
            self.client.admin.command('ismaster')
            
            self.db = self.client[self.db_name]
            logger.info(f"Successfully connected to MongoDB: {self.db_name}")
            
            return self.db
            
        except ConnectionFailure as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
        except ServerSelectionTimeoutError as e:
            logger.error(f"MongoDB server selection timeout: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error connecting to MongoDB: {e}")
            raise
    
    def get_database(self):
        """Get database instance"""
        if self.db is None:
            self.connect()
        return self.db
    
    def close_connection(self):
        """Close MongoDB connection"""
        if self.client:
            self.client.close()
            logger.info("MongoDB connection closed")
    
    def create_indexes(self):
        """Create database indexes for better performance"""
        try:
            db = self.get_database()
            
            # Create indexes for users collection
            db.users.create_index("email", unique=True)
            db.users.create_index("username", unique=True)
            
            # Create indexes for projects collection
            db.projects.create_index("title")
            db.projects.create_index("created_at")
            db.projects.create_index("user_id")
            
            # Create indexes for admin collection
            db.admin.create_index("username", unique=True)
            
            logger.info("Database indexes created successfully")
            
        except Exception as e:
            logger.error(f"Error creating database indexes: {e}")
            raise

# Global database instance
db_instance = Database()

def get_db():
    """Get database instance - used in other modules"""
    return db_instance.get_database()

def init_database():
    """Initialize database connection and create indexes"""
    try:
        db_instance.connect()
        db_instance.create_indexes()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise