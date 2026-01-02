# PDF to High-Res JPEG Converter

A simple, efficient Python automation tool that converts all PDF files in a directory into high-definition JPEG images, organizing them into specific folders.

## 🚀 Features

- **Batch Processing:** Automatically detects all `.pdf` files in the current directory.
- **High Definition:** Converts pages with a default zoom factor of 3.0 (approx. 200-300 DPI).
- **Automatic Organization:** Creates a separate folder for each PDF file.
- **Naming Convention:** Saves images as `Filename_PageNumber.jpg`.

## 📋 Prerequisites

- Python 3.6 or higher
- `pymupdf` library

## 🛠️ Installation

1. Clone this repository or download the script.
2. Install the required dependency:

```bash
pip install pymupdf
```

## 💻 Usage

1. Place the `pdf_to_jpg.py` script in the folder containing your PDF files.
2. Run the script:

```bash
python pdf_to_jpg.py
```

3. The script will:
   - Create a folder for each PDF found.
   - Convert every page to a high-quality JPEG inside that folder.

### Custom Zoom Level
You can specify a custom zoom level (quality) as an argument (default is 3.0):

```bash
python pdf_to_jpg.py 2.0
```

## 📂 Project Structure

```
.
├── pdf_to_jpg.py         # Main script
├── Document1.pdf         # Source PDF
├── Document1/            # Generated Folder
│   ├── Document1_1.jpg   # Page 1
│   └── Document1_2.jpg   # Page 2
└── README.md
```

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
