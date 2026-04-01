"""
Flask Application Factory for Hospital Management System
Creates and configures the Flask application instance.
"""

import os
from flask import Flask, jsonify, request, g
from functools import wraps
from datetime import datetime

# Import config
from config import config

# Import extensions
from app.extensions import db, login_manager, migrate, cors

# Import models
from models.base import Base
from models.user import User


def create_app(config_class=None):
    """
    Application factory function.
    
    Args:
        config_class: Configuration class to use (default: ProductionConfig)
                     Can also be a string name from config dict
    
    Returns:
        Flask application instance
    """
    # Resolve config class if string name provided
    if config_class is None:
        config_class = config['production']
    elif isinstance(config_class, str):
        # Convert string name to config class
        config_class = config.get(config_class, config['production'])
    
    # Create Flask app
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config_class)
    
    # Initialize extensions
    init_extensions(app)
    
    # Register blueprints
    register_blueprints(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register context processors
    register_context_processors(app)
    
    return app


def init_extensions(app):
    """
    Initialize all Flask extensions with the app.
    
    Args:
        app: Flask application instance
    """
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)
    
    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'


def register_blueprints(app):
    """
    Register all blueprints with the app.
    
    Args:
        app: Flask application instance
    """
    # Import and register route blueprints
    from routes import get_blueprints
    
    for blueprint in get_blueprints():
        if blueprint:
            app.register_blueprint(blueprint)


def register_error_handlers(app):
    """
    Register error handlers for the app.
    
    Args:
        app: Flask application instance
    """
    @app.errorhandler(404)
    def not_found_error(error):
        """Handle 404 Not Found errors"""
        return jsonify({
            'error': 'Not Found',
            'message': str(error),
            'timestamp': datetime.utcnow().isoformat()
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 Internal Server Error"""
        db.session.rollback()
        return jsonify({
            'error': 'Internal Server Error',
            'message': 'An unexpected error occurred',
            'timestamp': datetime.utcnow().isoformat()
        }), 500
    
    @app.errorhandler(400)
    def bad_request_error(error):
        """Handle 400 Bad Request errors"""
        return jsonify({
            'error': 'Bad Request',
            'message': str(error),
            'timestamp': datetime.utcnow().isoformat()
        }), 400
    
    @app.errorhandler(401)
    def unauthorized_error(error):
        """Handle 401 Unauthorized errors"""
        return jsonify({
            'error': 'Unauthorized',
            'message': 'Authentication required',
            'timestamp': datetime.utcnow().isoformat()
        }), 401
    
    @app.errorhandler(403)
    def forbidden_error(error):
        """Handle 403 Forbidden errors"""
        return jsonify({
            'error': 'Forbidden',
            'message': 'Access denied',
            'timestamp': datetime.utcnow().isoformat()
        }), 403


def register_context_processors(app):
    """
    Register context processors for the app.
    
    Args:
        app: Flask application instance
    """
    @app.context_processor
    def inject_globals():
        """Inject global variables into all templates"""
        return {
            'app_name': 'Hospital Management System',
            'current_year': datetime.utcnow().year
        }


# Initialize the app when module is imported
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)