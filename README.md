# JPG File Organizer

A browser-based file automation tool built with Python and Flask. Select multiple `.jpg` images, review the selected files, and download them together inside a neatly organized `organized_jpg/` folder in a ZIP archive.

## Project Overview

Organizing image files manually can become repetitive when many images need to be grouped together. This project automates that workflow: users select JPG files through a web interface, and the Flask application validates the filenames and packages the files into a ZIP archive with a dedicated destination folder.

The application runs locally or on a Python-compatible hosting platform. It does not access arbitrary folders on the visitor's computer. Browsers restrict websites from moving local files directly, so this application uses a safe file-selection and ZIP-download workflow. Original files remain unchanged.

## Features

- Bright white-and-red responsive interface; no dark mode.
- Drag-and-drop JPG file selection.
- Browse and select multiple `.jpg` images.
- Reject non-JPG file types.
- Display selected filenames and file sizes.
- Remove individual files or clear the selection.
- Create an `organized_jpg/` destination folder inside a ZIP archive.
- Automatically resolve duplicate filenames to avoid overwrites.
- Download the organized ZIP with one click.
- 100 MB maximum upload batch size.
- Footer attribution linking SARAT BANIK to LinkedIn.

## Application Overview

### 1. Empty File Selection

The initial interface lets users select or drag and drop JPG images before organizing them.

![JPG organizer - empty file selection](assets/images/01-empty-file-selection.webp)

### 2. JPG Files Selected

The file summary displays the selected images and their combined size before the ZIP archive is created.

![JPG organizer - selected JPG files](assets/images/02-jpg-files-selected.webp)

## Application Workflow

1. Select one or more JPG files from the computer or drag them into the upload area.
2. Review the file list and combined file size.
3. Choose **Organize & Download ZIP**.
4. The application validates the files and places them in an `organized_jpg/` folder in the generated archive.
5. Download and extract `organized-jpg-files.zip` on the computer.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | File validation and ZIP archive generation |
| Flask | Web application and upload endpoints |
| HTML5 | Application structure and file selection |
| CSS3 | Responsive white-and-red user interface |
| JavaScript | Drag-and-drop, file list, and download interaction |
| `zipfile` | Creating the organized ZIP archive |
| `unittest` | Automated tests |

## Project Structure

```text
Task-Automation-with-Python-Scripts/
├── app.py                 # Flask routes and file upload handling
├── organizer.py           # File naming, preview, and ZIP functions
├── requirements.txt       # Flask and Gunicorn dependencies
├── README.md
├── LICENSE
├── .gitignore
├── .env.example
├── assets/
│   └── images/
│       ├── 01-empty-file-selection.webp
│       └── 02-jpg-files-selected.webp
├── templates/
│   └── index.html         # Main web interface
├── static/
│   ├── css/
│   │   └── style.css      # White-and-red responsive design
│   └── js/
│       └── main.js        # Upload and download interactions
└── tests/
    ├── test_organizer.py
    └── test_app.py
```

## Important Notes and Limitations

- Browsers do not allow websites to move or delete arbitrary local files. The project therefore lets users select JPG files and downloads a ZIP containing the organized destination folder.
- Original files on the user's computer are not moved, deleted, or modified.
- Uploads are processed in memory for the current request and are not saved as permanent server files.
- The maximum upload batch size is 100 MB.
- The tool accepts `.jpg` files; `.jpeg` and other formats are not included in this task's selected workflow.
- This project does not scrape websites or extract email addresses; it implements the JPG file organization option.

## Future Improvements

- Add support for `.jpeg` and additional image formats.
- Add optional subfolders based on date or filename patterns.
- Display image thumbnails before packaging.
- Add a progress indicator for large upload batches.
- Offer other automation modes such as email extraction from text files.

---

<div align="center">

**Developed by [SARAT BANIK](https://www.linkedin.com/in/saratbanik/)**

</div>
