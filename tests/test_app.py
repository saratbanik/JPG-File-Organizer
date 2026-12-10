import io
import unittest

from app import app


class AppTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Less clutter", response.data)
        self.assertIn(b"SARAT BANIK", response.data)

    def test_preview_rejects_missing_files(self):
        response = self.client.post("/api/preview", data={})
        self.assertEqual(response.status_code, 400)

    def test_preview_accepts_jpg_and_ignores_png(self):
        response = self.client.post("/api/preview", data={
            "files": [
                (io.BytesIO(b"jpg-data"), "photo.jpg"),
                (io.BytesIO(b"png-data"), "image.png"),
            ]
        }, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["count"], 1)
        self.assertEqual(payload["files"][0]["name"], "photo.jpg")

    def test_organize_returns_zip_download(self):
        response = self.client.post("/api/organize", data={
            "files": [
                (io.BytesIO(b"fake-jpg-content"), "photo.jpg"),
            ]
        }, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "application/zip")
        self.assertIn("organized-jpg-files.zip", response.headers["Content-Disposition"])

    def test_organize_rejects_non_jpg(self):
        response = self.client.post("/api/organize", data={
            "files": [(io.BytesIO(b"png"), "image.png")]
        }, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
