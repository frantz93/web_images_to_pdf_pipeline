# Web Images to PDF Pipeline

This repository contains a Python script that downloads images from a list of URLs and converts them into a PDF file.

## Prerequisites

- Python 3.7 or higher
- pip

### Directory Structure
This pipeline assumes a specific directory structure where `web_image_downloader` and `image_to_ocr_pdf_converter` are sibling directories to this repository.

```
parent_directory/
├── web_images_to_pdf_pipeline/  (this repo)
│   ├── pipeline.py
│   ├── urls.txt
│   └── ...
├── web_image_downloader/
│   └── download_images.py
└── image_to_ocr_pdf_converter/
    └── image_to_ocr-pdf_converter.py
```

## Installation

1. Clone the repository:

```bash
git clone <repository_url>
cd web_images_to_pdf_pipeline
```

2. Ensure you have the required sibling repositories/directories as described above.
If not, you can clone them from their respective repositories in the same parent directory:

```bash
git clone <repository_url>
```

3. Install any dependencies required by the sibling modules (e.g., `requests`, `fpdf`, `Pillow`, `pytesseract`).

## Usage

Run the `pipeline.py` script with the required arguments.

### Basic Usage

```bash
python pipeline.py --output-pdf-name my_document.pdf
```

This will:
1. Read URLs from `urls.txt` (default).
2. Download images to `temp_images/` (default).
3. Convert images to `output_pdfs/my_document.pdf`.
4. Delete the temporary images.

### Arguments

| Argument | Short | Default | Description |
|----------|-------|---------|-------------|
| `--input` | `-i` | `urls.txt` | Path to input file with image URLs (one per line). |
| `--output-dir` | `-o` | `output_pdfs` | Directory to save the output PDF. |
| `--temp-images-dir` | | `temp_images` | Directory to download images temporarily. |
| `--output-pdf-name` | | **Required** | Name of the output PDF file (e.g., `result.pdf`). |
| `--keep-images` | | `False` | Flag to keep downloaded images after PDF creation. |

### Examples

**Specify a custom input file:**
```bash
python pipeline.py -i my_urls.txt --output-pdf-name custom_input.pdf
```

**Keep downloaded images for inspection:**
```bash
python pipeline.py --output-pdf-name debug.pdf --keep-images
```

**Specify a custom output directory:**
```bash
python pipeline.py -o my_pdfs --output-pdf-name report.pdf
```

## Input File Format
The input file (default `urls.txt`) should contain one URL per line. Lines starting with `#` are ignored.

```text
https://example.com/image1.jpg
https://example.com/image2.png
# This is a comment
https://example.com/image3.jpg
```