import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manager import JobApplicationManager
from storage import JSONStorage


class TestJobApplicationTracker(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = os.path.join(self.temp_dir.name, "applications.json")
        self.manager = JobApplicationManager(JSONStorage(self.file_path))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_valid_application(self):
        app = self.manager.add_application(
            "Salesforce",
            "Software Developer Intern",
            "2026-08-19",
            "Applied",
            "Bangalore",
        )
        self.assertEqual(app.application_id, "APP001")
        self.assertEqual(len(self.manager.get_all()), 1)

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            self.manager.add_application(
                "TCS", "Python Intern", "19-08-2026", "Applied"
            )

    def test_invalid_stage(self):
        with self.assertRaises(ValueError):
            self.manager.add_application(
                "TCS", "Python Intern", "2026-08-19", "Processing"
            )

    def test_duplicate_application(self):
        data = ("Infosys", "Python Intern", "2026-08-19", "Applied")
        self.manager.add_application(*data)

        with self.assertRaises(ValueError):
            self.manager.add_application(*data)

    def test_search_application(self):
        self.manager.add_application(
            "Google", "ML Intern", "2026-08-19", "Applied"
        )
        results = self.manager.search("google")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].company, "Google")

    def test_update_stage(self):
        app = self.manager.add_application(
            "Microsoft", "Developer Intern", "2026-08-19", "Applied"
        )
        updated = self.manager.update_application(
            app.application_id, stage="Interview"
        )
        self.assertEqual(updated.stage, "Interview")

    def test_delete_application(self):
        app = self.manager.add_application(
            "Wipro", "Developer Intern", "2026-08-19", "Applied"
        )
        self.manager.delete_application(app.application_id)
        self.assertEqual(len(self.manager.get_all()), 0)

    def test_persistence(self):
        self.manager.add_application(
            "Amazon", "SDE Intern", "2026-08-19", "Applied"
        )

        new_manager = JobApplicationManager(JSONStorage(self.file_path))
        self.assertEqual(len(new_manager.get_all()), 1)
        self.assertEqual(new_manager.get_all()[0].company, "Amazon")


if __name__ == "__main__":
    unittest.main()
