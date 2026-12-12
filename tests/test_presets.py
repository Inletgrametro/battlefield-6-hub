import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from battlefield_6_hub.presets import PRESETS, names


class PresetTests(unittest.TestCase):
    def test_names(self):
        self.assertEqual(names(), ['No Recoil', 'ESP', 'Aimbot kp4'])

    def test_notes_are_text(self):
        for note in PRESETS.values():
            self.assertIsInstance(note, str)
            self.assertTrue(note.strip())


if __name__ == "__main__":
    unittest.main()
# c2u7-9c35
