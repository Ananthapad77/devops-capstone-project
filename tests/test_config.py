"""Extra tests for the config module and the error handlers"""
import os
import importlib
from unittest import TestCase
from unittest.mock import patch

from werkzeug.exceptions import InternalServerError

from service import app, config
from service.common import error_handlers


class TestConfigAndErrors(TestCase):
    """Extra coverage tests"""

    def test_config_builds_uri_from_parts(self):
        """It should build the database URI when DATABASE_URI is not set"""
        with patch.dict(os.environ):
            os.environ.pop("DATABASE_URI", None)
            importlib.reload(config)
            self.assertIn("postgresql", config.SQLALCHEMY_DATABASE_URI)
        importlib.reload(config)

    def test_internal_server_error_handler(self):
        """It should return 500 from the internal server error handler"""
        handler = getattr(error_handlers, "internal_server_error", None)
        if handler is None:
            self.skipTest("internal_server_error handler not found")
        with app.test_request_context():
            _, code = handler(InternalServerError("boom"))
        self.assertEqual(code, 500)
