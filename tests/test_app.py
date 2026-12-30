import unittest
from app import add_task, complete_task


class TaskTests(unittest.TestCase):
    def test_add_task(self):
        tasks = []
        self.assertEqual(add_task(tasks, ' Demo ')['title'], 'Demo')
        self.assertFalse(tasks[0]['done'])

    def test_complete_task(self):
        tasks = []
        add_task(tasks, 'Demo')
        self.assertTrue(complete_task(tasks, 1)['done'])

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            add_task([], '  ')

    def test_missing_task(self):
        with self.assertRaises(ValueError):
            complete_task([], 99)


if __name__ == '__main__':
    unittest.main()
