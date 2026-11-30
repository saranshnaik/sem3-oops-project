"""Headless tests for the voice assistant's command logic.

The assistant itself needs a microphone, speakers and a desktop, which a container does not have.
These tests drive TaskManager with a fake assistant that records what it would say. Only the two
libraries that cannot even be imported without a display (pyautogui, pywhatkit) are replaced by mocks.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for _name in ("pyautogui", "pywhatkit"):
    sys.modules[_name] = mock.MagicMock()

import project  # noqa: E402


class FakeAssistant:
    name = "Zira"

    def __init__(self):
        self.said = []

    def speak(self, text):
        self.said.append(text)


class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        # TaskManager writes logs.txt in the current directory; keep that out of the repo.
        self._cwd = os.getcwd()
        self._tmp = tempfile.TemporaryDirectory()
        os.chdir(self._tmp.name)
        self.assistant = FakeAssistant()
        self.manager = project.TaskManager(self.assistant)

    def tearDown(self):
        os.chdir(self._cwd)
        self._tmp.cleanup()

    def test_introduction(self):
        self.manager.feature("Who are you")
        self.assertIn("I'm Zira", self.assistant.said[0])

    def test_small_talk(self):
        self.manager.feature("how are you")
        self.assertIn("I'm fine", self.assistant.said[0])

    def test_time(self):
        self.manager.feature("what is the time")
        self.assertTrue(self.assistant.said[0].startswith("The current time is"))

    def test_date_has_ordinal_suffix(self):
        self.manager.feature("what is the date")
        spoken = self.assistant.said[0]
        self.assertTrue(spoken.startswith("Today is the"))
        self.assertRegex(spoken, r"\d+(st|nd|rd|th) day of \w+, \d{4}\.")

    def test_unknown_request(self):
        self.manager.feature("blorp")
        self.assertEqual(self.assistant.said, ["I am not sure how to handle that request yet."])

    def test_joke_falls_back_when_offline(self):
        with mock.patch.object(project.requests, "get", side_effect=OSError("offline")):
            self.manager.feature("tell me a joke")
        self.assertIn("couldn't fetch a joke", self.assistant.said[0])

    def test_commands_are_logged(self):
        self.manager.feature("what is the time")
        with open("logs.txt") as handle:
            self.assertIn("[Command] what is the time", handle.read())

    def test_exit_says_goodbye(self):
        with self.assertRaises(SystemExit):
            self.manager.feature("bye")
        self.assertEqual(self.assistant.said[-1], "Going offline. Goodbye!")

    def test_whatsapp_number_validation(self):
        self.assistant.listen = lambda: "9876543210"
        command = project.WhatsAppCommand(self.assistant)
        self.assertEqual(command.check_number("98765 43210"), "+919876543210")
        with self.assertRaises(ValueError):
            command.check_number("12345")
        with self.assertRaises(ValueError):
            command.check_number("+91abcdefghij")


if __name__ == "__main__":
    unittest.main()
