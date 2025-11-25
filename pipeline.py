import os
import sys
import argparse

# Add parent directory to sys.path to allow importing sibling modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from web_image_downloader.download_images import download_images
except ImportError as e:
    print(f"Error importing web_image_downloader: {e}")
    print("Please ensure the directory structure is correct.")
    sys.exit(1)

import importlib.util

def import_module_from_path(module_name, file_path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module

# Import image_to_ocr-pdf_converter dynamically because of the hyphen
converter_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "image_to_ocr_pdf_converter", "image_to_ocr-pdf_converter.py"))
if os.path.exists(converter_path):
    converter_module = import_module_from_path("image_to_ocr_pdf_converter", converter_path)
    images_to_pdf_ocr = converter_module.images_to_pdf_ocr
else:
    print(f"Could not find converter script at {converter_path}")
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Web Images to PDF Pipeline")
    parser.add_argument("--input", "-i", default="urls.txt", help="Path to input file with image URLs")
    parser.add_argument("--output-dir", "-o", default="output_pdfs", help="Directory to save the output PDF")
    parser.add_argument("--temp-images-dir", default="temp_images", help="Directory to download images temporarily")
    parser.add_argument("--output-pdf-name", required=True, help="Name of the output PDF")
    parser.add_argument("--keep-images", action="store_true", help="Keep downloaded images after PDF creation")
    
    args = parser.parse_args()

    # 1. Download Images
    print(f"Downloading images from {args.input}...")
    
    # Read URLs
    if not os.path.exists(args.input):
        print(f"Input file not found: {args.input}")
        return

    with open(args.input, "r", encoding="utf-8") as f:
        urls = [ln.strip() for ln in f if ln.strip() and not ln.strip().startswith("#")]

    downloaded_images = download_images(urls, args.temp_images_dir)
    
    if not downloaded_images:
        print("No images downloaded. Exiting.")
        return

    print(f"Downloaded {len(downloaded_images)} images.")

    # 2. Convert to PDF
    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir, exist_ok=True)

    output_pdf_path = os.path.join(args.output_dir, args.output_pdf_name)

    print(f"Converting images to PDF: {output_pdf_path}...")
    images_to_pdf_ocr(args.temp_images_dir, output_pdf_path)

    # 3. Cleanup
    if not args.keep_images:
        print("Cleaning up temporary images...")
        import shutil
        shutil.rmtree(args.temp_images_dir)
    
    print("Pipeline completed successfully.")

if __name__ == "__main__":
    main()
