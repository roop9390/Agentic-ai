# from google.adk.tools import tool
import os
from dotenv import load_dotenv
from google.cloud import storage, vision
import fitz

load_dotenv()


def process_document(bucket_name: str, file_paths: list[str]) -> dict:
    """
    Extracts text content from PDF documents in GCS using Cloud Vision.
    Args:
        bucket_name: GCS bucket name
        file_paths: List of file paths in the bucket
    Returns:
        dict: { "extracted_documents": [{ "file": str, "content": str }] }
    """
    all_texts = []

    for blob_name in file_paths:
        file_bytes = download_file_bytes(bucket_name, blob_name)

        if blob_name.lower().endswith(".pdf"):
            extracted_text = extract_text_from_pdf(file_bytes)
        else:
            extracted_text = f"[Unsupported file type: {blob_name}]"

        all_texts.append({"file": blob_name, "content": extracted_text})

    return {"extracted_documents": all_texts}

storage_client = storage.Client()
vision_client = vision.ImageAnnotatorClient()

# === Helper functions ===
def download_file_bytes(bucket_name: str, file_path: str) -> bytes:
    """Download file from GCS bucket as bytes"""
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(file_path)

    if not blob.exists():
        raise FileNotFoundError(f"{file_path} not found in {bucket_name}")

    return blob.download_as_bytes()

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """
    Extract text from a PDF file (as bytes) using PyMuPDF + Cloud Vision API.
    Each page is rendered as an image and sent to Vision for OCR.
    """

    text = ""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")

    for page_num, page in enumerate(doc, start=1):
        pix = page.get_pixmap()  # render page to image
        img_bytes = pix.tobytes("png")

        image = vision.Image(content=img_bytes)
        response = vision_client.document_text_detection(image=image)

        if response.error.message:
            return f"Cloud Vision API error: {response.error.message}"

        text += response.full_text_annotation.text + "\n"

    return text