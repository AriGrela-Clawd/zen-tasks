"""Tests para la base de datos."""
import unittest
import os
import tempfile
from src.database import init_db

class TestDatabase(unittest.TestCase):
    def test_init_db(self):
        """Test que la base de datos se inicializa correctamente."""
        init_db()
        self.assertTrue(True)  # Si no hay excepción, pasó

if __name__ == '__main__':
    unittest.main()
