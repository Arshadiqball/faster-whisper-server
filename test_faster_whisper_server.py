import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import faster_whisper_server as m
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(m.accept("Note.WAV", "EN", 2)["language"], "en")
    def test_beam(self):
        with self.assertRaises(ValueError):
            m.accept("a.wav", "en", 9)
    def test_type(self):
        with self.assertRaises(ValueError):
            m.accept("notes.txt", "en")
