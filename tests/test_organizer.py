import io
import unittest
import zipfile

from organizer import build_archive, summarize_files


class OrganizerTests(unittest.TestCase):
    def test_summarizes_names_and_sizes(self):
        result = summarize_files([
            {"name": "photo.jpg", "data": b"abc"},
            {"name": "second.JPG", "data": b"12345"},
        ])
        self.assertEqual(result, [
            {"name": "photo.jpg", "size": 3},
            {"name": "second.jpg", "size": 5},
        ])

    def test_duplicate_names_are_made_unique(self):
        result = summarize_files([
            {"name": "photo.jpg", "data": b"a"},
            {"name": "photo.jpg", "data": b"b"},
            {"name": "PHOTO.JPG", "data": b"c"},
        ])
        self.assertEqual([row["name"] for row in result], ["photo.jpg", "photo_2.jpg", "PHOTO_3.jpg"])

    def test_archive_contains_files_in_destination_folder(self):
        data = build_archive([
            {"name": "one.jpg", "data": b"image-one"},
            {"name": "two.jpg", "data": b"image-two"},
        ])
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            self.assertEqual(archive.namelist(), ["organized_jpg/one.jpg", "organized_jpg/two.jpg"])
            self.assertEqual(archive.read("organized_jpg/one.jpg"), b"image-one")

    def test_empty_archive_raises(self):
        with self.assertRaises(ValueError):
            build_archive([])

    def test_empty_file_entries_are_skipped(self):
        data = build_archive([
            {"name": "empty.jpg", "data": b""},
            {"name": "valid.jpg", "data": b"valid"},
        ])
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            self.assertEqual(archive.namelist(), ["organized_jpg/valid.jpg"])


if __name__ == "__main__":
    unittest.main()
