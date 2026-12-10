"""Flask web interface for a safe JPG file organizer."""
from __future__ import annotations

import io
import os
import uuid
import zipfile
from pathlib import Path
from typing import Iterable

from flask import Flask, jsonify, render_template, request, send_file
from werkzeug.utils import secure_filename

from organizer import build_archive, summarize_files

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024  # 100 MB total request size
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "local-development-key-change-before-deploy")

ALLOWED_EXTENSION = ".jpg"


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/preview")
def preview():
    """Validate selected files and return a preview without storing them."""
    uploads = request.files.getlist("files")
    if not uploads or all(not item.filename for item in uploads):
        return jsonify({"error": "Select one or more JPG files first."}), 400

    rows = []
    for upload in uploads:
        original = upload.filename or ""
        safe_name = secure_filename(Path(original).name)
        if not safe_name or Path(safe_name).suffix.lower() != ALLOWED_EXTENSION:
            continue
        data = upload.read()
        upload.stream.seek(0)
        rows.append({"name": safe_name, "size": len(data), "data": data})

    if not rows:
        return jsonify({"error": "No valid .jpg files were found. Choose JPG files and try again."}), 400

    # Names are made unique in the archive to prevent accidental overwrites.
    preview_rows = summarize_files(rows)
    return jsonify({
        "files": preview_rows,
        "count": len(preview_rows),
        "total_bytes": sum(row["size"] for row in preview_rows),
        "destination": "organized_jpg",
        "note": "Files are prepared in a ZIP download. Your original files on this device are not changed.",
    })


@app.post("/api/organize")
def organize():
    uploads = request.files.getlist("files")
    if not uploads or all(not item.filename for item in uploads):
        return jsonify({"error": "Select one or more JPG files first."}), 400

    file_rows = []
    for upload in uploads:
        original = upload.filename or ""
        safe_name = secure_filename(Path(original).name)
        if not safe_name or Path(safe_name).suffix.lower() != ALLOWED_EXTENSION:
            continue
        data = upload.read()
        if data:
            file_rows.append({"name": safe_name, "data": data, "size": len(data)})

    if not file_rows:
        return jsonify({"error": "No valid, non-empty .jpg files were selected."}), 400

    archive = build_archive(file_rows, folder_name="organized_jpg")
    return send_file(
        io.BytesIO(archive),
        mimetype="application/zip",
        as_attachment=True,
        download_name="organized-jpg-files.zip",
        max_age=0,
    )


@app.errorhandler(413)
def too_large(_error):
    return jsonify({"error": "The selected files exceed the 100 MB upload limit. Try a smaller batch."}), 413


if __name__ == "__main__":
    # Cloud platforms provide PORT; local development defaults to 5000.
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=os.environ.get("FLASK_DEBUG") == "1")
