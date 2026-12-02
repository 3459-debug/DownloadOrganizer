import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import organizer


class OrganizerTests(unittest.TestCase):
    def test_preview_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            sample = folder / 'photo.jpg'
            sample.write_text('sample')
            self.assertEqual(organizer.organize(folder), 1)
            self.assertTrue(sample.exists())
            self.assertFalse((folder / 'Images' / 'photo.jpg').exists())

    def test_move_sorts_and_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / 'photo.jpg').write_text('new')
            (folder / 'Images').mkdir()
            (folder / 'Images' / 'photo.jpg').write_text('old')
            (folder / 'notes.txt').write_text('notes')
            (folder / 'keep').mkdir()
            (folder / 'keep' / 'inside.png').write_text('nested')
            self.assertEqual(organizer.organize(folder, move=True), 2)
            self.assertEqual((folder / 'Images' / 'photo.jpg').read_text(), 'old')
            self.assertEqual((folder / 'Images' / 'photo (1).jpg').read_text(), 'new')
            self.assertTrue((folder / 'Documents' / 'notes.txt').exists())
            self.assertTrue((folder / 'keep' / 'inside.png').exists())


if __name__ == '__main__':
    unittest.main()
