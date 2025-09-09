from google.adk.tools import tool

@tool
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

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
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