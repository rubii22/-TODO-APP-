"""Unit tests for TaskService methods."""

import unittest
from src.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    """Unit tests for the TaskService class."""

    def setUp(self):
        """Set up a fresh TaskService for each test."""
        self.task_service = TaskService()

    def test_add_task_with_title_only(self):
        """Test adding a task with only a title."""
        task = self.task_service.add_task("Test task")

        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test task")
        self.assertIsNone(task.description)
        self.assertFalse(task.completed)

    def test_add_task_with_title_and_description(self):
        """Test adding a task with both title and description."""
        task = self.task_service.add_task("Test task", "Test description")

        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)

    def test_add_task_with_empty_title_raises_error(self):
        """Test that adding a task with an empty title raises an error."""
        with self.assertRaises(ValueError):
            self.task_service.add_task("")

    def test_add_task_with_long_title_raises_error(self):
        """Test that adding a task with a title longer than 255 chars raises an error."""
        long_title = "A" * 256  # 256 characters, exceeding the limit
        with self.assertRaises(ValueError):
            self.task_service.add_task(long_title)

    def test_add_task_with_long_description_raises_error(self):
        """Test that adding a task with a description longer than 1000 chars raises an error."""
        long_description = "A" * 1001  # 1001 characters, exceeding the limit
        with self.assertRaises(ValueError):
            self.task_service.add_task("Test task", long_description)

    def test_add_multiple_tasks_get_sequential_ids(self):
        """Test that multiple tasks get sequential IDs."""
        task1 = self.task_service.add_task("First task")
        task2 = self.task_service.add_task("Second task")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)

    def test_add_task_preserves_completion_status_false_by_default(self):
        """Test that added tasks have completion status set to False by default."""
        task = self.task_service.add_task("Test task")

        self.assertFalse(task.completed)

    def test_get_all_tasks_empty_when_no_tasks(self):
        """Test that get_all_tasks returns an empty list when there are no tasks."""
        tasks = self.task_service.get_all_tasks()

        self.assertEqual(len(tasks), 0)

    def test_get_all_tasks_returns_all_added_tasks(self):
        """Test that get_all_tasks returns all added tasks."""
        task1 = self.task_service.add_task("First task")
        task2 = self.task_service.add_task("Second task")

        tasks = self.task_service.get_all_tasks()

        self.assertEqual(len(tasks), 2)
        self.assertIn(task1, tasks)
        self.assertIn(task2, tasks)

    def test_get_all_tasks_sorted_by_id(self):
        """Test that get_all_tasks returns tasks sorted by ID."""
        task3 = self.task_service.add_task("Third task")  # ID: 3
        task1 = self.task_service.add_task("First task")  # ID: 1
        task2 = self.task_service.add_task("Second task")  # ID: 2

        tasks = self.task_service.get_all_tasks()

        # Should be sorted by ID: 1, 2, 3
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)

    def test_update_task_success(self):
        """Test that updating a task works correctly."""
        task = self.task_service.add_task("Original title", "Original description")

        updated_task = self.task_service.update_task(task.id, "New title", "New description")

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "New description")
        # Completion status should be preserved
        self.assertFalse(updated_task.completed)

    def test_update_task_preserves_completion_status(self):
        """Test that updating a task preserves the completion status."""
        task = self.task_service.add_task("Original title")
        # Mark as complete
        self.task_service.mark_complete(task.id)

        # Update the task
        updated_task = self.task_service.update_task(task.id, "New title")

        self.assertIsNotNone(updated_task)
        # Completion status should be preserved
        self.assertTrue(updated_task.completed)

    def test_update_nonexistent_task_returns_none(self):
        """Test that updating a non-existent task returns None."""
        result = self.task_service.update_task(999, "New title")

        self.assertIsNone(result)

    def test_update_task_with_empty_title_raises_error(self):
        """Test that updating a task with an empty title raises an error."""
        task = self.task_service.add_task("Original title")

        with self.assertRaises(ValueError):
            self.task_service.update_task(task.id, "")

    def test_update_task_with_long_title_raises_error(self):
        """Test that updating a task with a long title raises an error."""
        task = self.task_service.add_task("Original title")

        long_title = "A" * 256  # 256 characters, exceeding the limit
        with self.assertRaises(ValueError):
            self.task_service.update_task(task.id, long_title)

    def test_delete_task_success(self):
        """Test that deleting a task works correctly."""
        task = self.task_service.add_task("Task to delete")

        result = self.task_service.delete_task(task.id)

        self.assertTrue(result)
        # Verify the task is no longer in the list
        tasks = self.task_service.get_all_tasks()
        self.assertNotIn(task, tasks)

    def test_delete_nonexistent_task_returns_false(self):
        """Test that deleting a non-existent task returns False."""
        result = self.task_service.delete_task(999)

        self.assertFalse(result)

    def test_delete_task_then_cannot_get_it(self):
        """Test that a deleted task cannot be retrieved."""
        task = self.task_service.add_task("Task to delete")

        self.task_service.delete_task(task.id)

        # Verify the task cannot be retrieved
        retrieved_task = self.task_service.get_task(task.id)
        self.assertIsNone(retrieved_task)

    def test_mark_complete_success(self):
        """Test that marking a task as complete works correctly."""
        task = self.task_service.add_task("Test task")
        self.assertFalse(task.completed)  # Initially incomplete

        result = self.task_service.mark_complete(task.id)

        self.assertTrue(result)
        # Verify the task is now complete
        updated_task = self.task_service.get_task(task.id)
        self.assertTrue(updated_task.completed)

    def test_mark_incomplete_success(self):
        """Test that marking a task as incomplete works correctly."""
        task = self.task_service.add_task("Test task")
        # First mark as complete
        self.task_service.mark_complete(task.id)
        self.assertTrue(task.completed)

        result = self.task_service.mark_incomplete(task.id)

        self.assertTrue(result)
        # Verify the task is now incomplete
        updated_task = self.task_service.get_task(task.id)
        self.assertFalse(updated_task.completed)

    def test_mark_nonexistent_task_returns_false(self):
        """Test that marking a non-existent task returns False."""
        result = self.task_service.mark_complete(999)
        self.assertFalse(result)

        result = self.task_service.mark_incomplete(999)
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()