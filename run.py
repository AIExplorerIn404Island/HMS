#!/usr/bin/env python3
"""
Hospital Management System - Main Entry Point
Run this file to start the Flask application
"""

import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from config import config

def main():
    """Main entry point"""
    # Get configuration from environment or use default
    config_name = os.environ.get('FLASK_ENV', 'development')
    
    # Create the application using factory pattern
    app = create_app(config_name)
    
    # Run the application
    print(f"Starting Hospital Management System...")
    print(f"Environment: {config_name}")
    print(f"Database: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print("-" * 50)
    
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=config_name == 'development'
    )

if __name__ == '__main__':
    main()