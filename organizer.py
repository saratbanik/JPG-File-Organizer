"""Pure functions for validating, summarizing, and packaging JPG files."""
from __future__ import annotations

import io
import zipfile
from pathlib import PurePosixPath


def _unique_name(name: str, seen: set[str]) -> str:
    """Return a safe, unique basename while preserving the .jpg extension."""
    base = PurePosixPath(name.replace("\\", "/")).name
    if not base or base in {".", ".."}:
        base = "image.jpg"
    stem = PurePosixPath(base).stem or "image"
    suffix = PurePosixPath(base).suffix.lower()
    if suffix != ".jpg":
        suffix = ".jpg"
    candidate = f"{stem}{suffix}"
    index = 2
    while candidate.casefold() in seen:
        candidate = f"{stem}_{index}{suffix}"
        index += 1
    seen.add(candidate.casefold())
    return candidate


def summarize_files(files: list[dict]) -> list[dict]:
    """Create an ordered preview with de-duplicated destination filenames."""
    seen: set[str] = set()
    rows = []
    for item in files:
        name = _unique_name(str(item.get("name", "image.jpg")), seen)
        data = item.get("data", b"")
        rows.append({"name": name, "size": len(data) if data else int(item.get("size", 0))})
    return rows


def build_archive(files: list[dict], folder_name: str = "organized_jpg") -> bytes:
    """Build a ZIP containing JPG files inside a destination folder."""
    if not files:
        raise ValueError("At least one file is required.")
    seen: set[str] = set()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for item in files:
            data = item.get("data", b"")
            if not isinstance(data, (bytes, bytearray)) or not data:
                continue
            name = _unique_name(str(item.get("name", "image.jpg")), seen)
            archive.writestr(f"{folder_name}/{name}", data)
    if not seen:
        raise ValueError("No non-empty files were supplied.")
    return buffer.getvalue()
