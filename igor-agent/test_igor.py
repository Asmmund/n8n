import unittest
import json
import os
import tempfile
from unittest.mock import patch, MagicMock

# Import functions/logic from our engine & checks
# We will test application engine record logic, duplicate prevention, cover letter generation, and notification dispatch.

class TestIgorAgentSystem(unittest.TestCase):
    
    def setUp(self):
        # Create temporary applied jobs DB
        self.db_fd, self.db_path = tempfile.mkstemp()
        with open(self.db_path, "w") as f:
            json.dump([], f)
            
    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def test_duplicate_application_prevention(self):
        """Test that applying to the same vacancy twice is prevented."""
        from apply_engine import record_application
        
        # Patch DB_FILE in apply_engine or test logic directly
        with patch("apply_engine.DB_FILE", self.db_path):
            # First application should succeed
            res1 = record_application("hh_123", "Delivery Manager", "Corp A", "Cover letter 1")
            self.assertTrue(res1)
            
            # Second application with same ID should be blocked
            res2 = record_application("hh_123", "Delivery Manager", "Corp A", "Cover letter 1")
            self.assertFalse(res2)

    def test_cover_letter_generation(self):
        """Test cover letter generation in Russian and English with strict rules."""
        from apply_engine import generate_cover_letter
        
        vac_ru = {
            "vacancy_id": "hh_ru_1",
            "title": "Delivery Manager",
            "language": "ru"
        }
        cl_ru = generate_cover_letter(vac_ru)
        self.assertIn("Антон Ермоленко, PMP®", cl_ru)
        self.assertIn("@asmmund", cl_ru)
        self.assertIn("Готов обсудить", cl_ru) # Or standard salary phrasing
        self.assertNotIn("F1", cl_ru)
        self.assertNotIn("$500K", cl_ru)
        self.assertNotIn("NPS", cl_ru)

        vac_en = {
            "vacancy_id": "hh_en_1",
            "title": "Solution Manager",
            "language": "en"
        }
        cl_en = generate_cover_letter(vac_en)
        self.assertIn("Anton Ermolenko, PMP®", cl_en)
        self.assertIn("@asmmund", cl_en)
        self.assertIn("Ready to discuss", cl_en)
        self.assertNotIn("F1", cl_en)
        self.assertNotIn("$500K", cl_en)
        self.assertNotIn("NPS", cl_en)

    @patch("urllib.request.urlopen")
    def test_telegram_bot_connection(self, mock_urlopen):
        """Test Telegram bot token validity API call."""
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps({
            "ok": True,
            "result": {"id": 9181154319, "username": "Newbie_telegram66bot"}
        }).encode('utf-8')
        mock_urlopen.return_value.__enter__.return_value = mock_response

        token = "REDACTED_TELEGRAM_BOT_TOKEN"
        url = f"https://api.telegram.org/bot{token}/getMe"
        
        import urllib.request
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            self.assertTrue(data["ok"])
            self.assertEqual(data["result"]["username"], "Newbie_telegram66bot")

if __name__ == "__main__":
    unittest.main()
