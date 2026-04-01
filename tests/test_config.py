"""
Unit tests for configuration classes
"""
import pytest
import os
from config import Config, DevelopmentConfig, ProductionConfig, TestingConfig


class TestBaseConfig:
    """Tests for base configuration"""
    
    def test_secret_key_default(self):
        """Test default secret key"""
        assert Config.SECRET_KEY is not None
        assert len(Config.SECRET_KEY) > 0
    
    def test_database_uri_default(self):
        """Test default database URI"""
        assert Config.SQLALCHEMY_DATABASE_URI is not None
        assert 'sqlite' in Config.SQLALCHEMY_DATABASE_URI.lower()
    
    def test_track_modifications_disabled(self):
        """Test that SQLALCHEMY_TRACK_MODIFICATIONS is False"""
        assert Config.SQLALCHEMY_TRACK_MODIFICATIONS is False
    
    def test_items_per_page_default(self):
        """Test default items per page"""
        assert Config.ITEMS_PER_PAGE == 20
    
    def test_upload_folder_exists(self):
        """Test that upload folder is configured"""
        assert Config.UPLOAD_FOLDER is not None


class TestDevelopmentConfig:
    """Tests for development configuration"""
    
    def test_debug_enabled(self):
        """Test that DEBUG is True in development"""
        assert DevelopmentConfig.DEBUG is True
    
    def test_sqlalchemy_echo_disabled(self):
        """Test that SQLALCHEMY_ECHO is False in development"""
        assert DevelopmentConfig.SQLALCHEMY_ECHO is False
    
    def test_inherits_base_config(self):
        """Test that DevelopmentConfig inherits from Config"""
        assert issubclass(DevelopmentConfig, Config)
        assert DevelopmentConfig.SECRET_KEY == Config.SECRET_KEY


class TestProductionConfig:
    """Tests for production configuration"""
    
    def test_debug_disabled(self):
        """Test that DEBUG is False in production"""
        assert ProductionConfig.DEBUG is False
    
    def test_sqlalchemy_echo_disabled(self):
        """Test that SQLALCHEMY_ECHO is False in production"""
        assert ProductionConfig.SQLALCHEMY_ECHO is False
    
    def test_inherits_base_config(self):
        """Test that ProductionConfig inherits from Config"""
        assert issubclass(ProductionConfig, Config)
        assert ProductionConfig.SECRET_KEY == Config.SECRET_KEY


class TestTestingConfig:
    """Tests for testing configuration"""
    
    def test_testing_enabled(self):
        """Test that TESTING is True in testing config"""
        assert TestingConfig.TESTING is True
    
    def test_memory_database(self):
        """Test that testing config uses in-memory database"""
        assert TestingConfig.SQLALCHEMY_DATABASE_URI == 'sqlite:///:memory:'
    
    def test_csrf_disabled(self):
        """Test that CSRF is disabled in testing"""
        assert TestingConfig.WTF_CSRF_ENABLED is False
    
    def test_inherits_base_config(self):
        """Test that TestingConfig inherits from Config"""
        assert issubclass(TestingConfig, Config)
        assert TestingConfig.SECRET_KEY == Config.SECRET_KEY


class TestConfigInstantiation:
    """Tests for configuration instantiation"""
    
    def test_config_creation(self):
        """Test creating config instances"""
        base = Config()
        dev = DevelopmentConfig()
        prod = ProductionConfig()
        test = TestingConfig()
        
        assert base is not None
        assert dev is not None
        assert prod is not None
        assert test is not None
    
    def test_config_attributes(self):
        """Test config has required attributes"""
        config = Config()
        
        assert hasattr(config, 'SECRET_KEY')
        assert hasattr(config, 'SQLALCHEMY_DATABASE_URI')
        assert hasattr(config, 'SQLALCHEMY_TRACK_MODIFICATIONS')
        assert hasattr(config, 'ITEMS_PER_PAGE')
        assert hasattr(config, 'PERMANENT_SESSION_LIFETIME')
        assert hasattr(config, 'UPLOAD_FOLDER')
        assert hasattr(config, 'MAIL_SERVER')
        assert hasattr(config, 'JWT_SECRET_KEY')
        assert hasattr(config, 'LOG_LEVEL')


class TestConfigEnvironmentVariables:
    """Tests for configuration environment variables"""
    
    def test_secret_key_can_be_overridden(self):
        """Test that SECRET_KEY can be overridden via environment"""
        import config
        os.environ['SECRET_KEY'] = 'custom-secret-key'
        # Need to reload the module to pick up the new env var
        import importlib
        importlib.reload(config)
        assert config.Config.SECRET_KEY == 'custom-secret-key'
        # Clean up
        del os.environ['SECRET_KEY']
        importlib.reload(config)
    
    def test_database_uri_can_be_overridden(self):
        """Test that DATABASE_URL can be overridden via environment"""
        import config
        os.environ['DATABASE_URL'] = 'postgresql://localhost/test'
        # Need to reload the module to pick up the new env var
        import importlib
        importlib.reload(config)
        assert config.Config.SQLALCHEMY_DATABASE_URI == 'postgresql://localhost/test'
        # Clean up
        del os.environ['DATABASE_URL']
        importlib.reload(config)
    
    def test_log_level_can_be_overridden(self):
        """Test that LOG_LEVEL can be overridden via environment"""
        import config
        os.environ['LOG_LEVEL'] = 'DEBUG'
        # Need to reload the module to pick up the new env var
        import importlib
        importlib.reload(config)
        assert config.Config.LOG_LEVEL == 'DEBUG'
        # Clean up
        del os.environ['LOG_LEVEL']
        importlib.reload(config)


class TestConfigDefaults:
    """Tests for configuration defaults"""
    
    def test_default_secret_key_length(self):
        """Test default secret key has reasonable length"""
        config = Config()
        assert len(config.SECRET_KEY) >= 10
    
    def test_default_session_lifetime(self):
        """Test default session lifetime is 7 days"""
        config = Config()
        assert config.PERMANENT_SESSION_LIFETIME.days == 7
    
    def test_default_max_content_length(self):
        """Test default max content length is 16MB"""
        config = Config()
        assert config.MAX_CONTENT_LENGTH == 16 * 1024 * 1024
    
    def test_default_json_sort_keys(self):
        """Test default JSON sort keys is False"""
        config = Config()
        assert config.JSON_SORT_KEYS is False


class TestConfigClassSelection:
    """Tests for configuration class selection"""
    
    def test_config_dict_contains_all_configs(self):
        """Test that config dict contains all configuration classes"""
        from config import config
        assert 'development' in config
        assert 'production' in config
        assert 'testing' in config
        assert 'default' in config
    
    def test_default_is_development(self):
        """Test that default config is DevelopmentConfig"""
        from config import config, DevelopmentConfig
        assert config['default'] == DevelopmentConfig
    
    def test_testing_config_exists(self):
        """Test that testing config exists"""
        from config import config, TestingConfig
        assert 'testing' in config
        assert config['testing'] == TestingConfig
