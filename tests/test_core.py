"""Tests para funcionalidad core."""
import unittest
from src.database import init_db
from src.core import add_task, list_tasks

class TestCore(unittest.TestCase):
    def setUp(self):
        init_db()
    
    def test_add_task(self):
        """Test agregar tarea."""
        tid = add_task("Test task", priority="medium", category="test")
        self.assertIsInstance(tid, int)
        self.assertGreater(tid, 0)

if __name__ == '__main__':
    unittest.main()
