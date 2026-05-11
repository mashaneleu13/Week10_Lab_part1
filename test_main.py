import unittest
import json
import os
from main import load_tasks, save_tasks, add_task, list_tasks, complete_task, delete_task

class TestTaskTracker(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test"""
        self.test_file = "test_tasks.json"
        # Temporarily change FILE_NAME for testing
        import main
        main.FILE_NAME = self.test_file
        
    def tearDown(self):
        """Clean up after each test"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
    
    def test_load_empty_file(self):
        """Test loading tasks when no file exists"""
        tasks = load_tasks()
        self.assertEqual(tasks, [])
    
    def test_save_and_load_tasks(self):
        """Test saving and loading tasks"""
        test_tasks = [
            {"description": "Buy groceries", "completed": False},
            {"description": "Complete project", "completed": True}
        ]
        save_tasks(test_tasks)
        loaded_tasks = load_tasks()
        self.assertEqual(loaded_tasks, test_tasks)
    
    def test_add_task(self):
        """Test adding a task"""
        tasks = []
        add_task(tasks, "Test task")
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["description"], "Test task")
        self.assertEqual(tasks[0]["completed"], False)
    
    def test_add_multiple_tasks(self):
        """Test adding multiple tasks"""
        tasks = []
        add_task(tasks, "Task 1")
        add_task(tasks, "Task 2")
        add_task(tasks, "Task 3")
        self.assertEqual(len(tasks), 3)
    
    def test_complete_task(self):
        """Test marking a task as complete"""
        tasks = [
            {"description": "Task 1", "completed": False},
            {"description": "Task 2", "completed": False}
        ]
        complete_task(tasks, 0)
        self.assertEqual(tasks[0]["completed"], True)
        self.assertEqual(tasks[1]["completed"], False)
    
    def test_complete_task_invalid_index(self):
        """Test completing a task with invalid index"""
        tasks = [{"description": "Task 1", "completed": False}]
        # Should not raise an error, just print message
        complete_task(tasks, 5)
        self.assertEqual(tasks[0]["completed"], False)
    
    def test_delete_task(self):
        """Test deleting a task"""
        tasks = [
            {"description": "Task 1", "completed": False},
            {"description": "Task 2", "completed": False},
            {"description": "Task 3", "completed": False}
        ]
        delete_task(tasks, 1)
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0]["description"], "Task 1")
        self.assertEqual(tasks[1]["description"], "Task 3")
    
    def test_delete_task_invalid_index(self):
        """Test deleting a task with invalid index"""
        tasks = [{"description": "Task 1", "completed": False}]
        delete_task(tasks, 5)
        self.assertEqual(len(tasks), 1)  # Task should still be there
    
    def test_delete_first_task(self):
        """Test deleting the first task"""
        tasks = [
            {"description": "Task 1", "completed": False},
            {"description": "Task 2", "completed": False}
        ]
        delete_task(tasks, 0)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["description"], "Task 2")
    
    def test_task_persistence(self):
        """Test that tasks are saved and persisted"""
        import main
        main.FILE_NAME = self.test_file
        
        tasks = []
        add_task(tasks, "Persistent task")
        
        # Load in a new list
        new_tasks = load_tasks()
        self.assertEqual(len(new_tasks), 1)
        self.assertEqual(new_tasks[0]["description"], "Persistent task")

if __name__ == "__main__":
    unittest.main()
