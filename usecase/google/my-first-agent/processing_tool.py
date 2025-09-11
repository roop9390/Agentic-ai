# tools.py
import os
from dotenv import load_dotenv
import logging
from pathlib import Path
from tempfile import NamedTemporaryFile
from fastapi import HTTPException
from google.cloud import storage, vision, speech
import fitz
from pydub import AudioSegment
from fastapi import UploadFile, HTTPException
from pathlib import Path

load_dotenv()

logger = logging.getLogger(__name__)


# === Google Cloud Clients (lazy initialization) ===
def get_storage_client():
    return storage.Client()

def get_vision_client():
    return vision.ImageAnnotatorClient()

def get_speech_client():
    return speech.SpeechClient()


# === Document Processing ===
def process_document(bucket_name: str, file_paths: list[str]) -> dict:
    """
    Extracts text content from PDF documents in GCS using Cloud Vision OCR.
    """
    storage_client = get_storage_client()
    vision_client = get_vision_client()
    all_texts = []

    for blob_name in file_paths:
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(blob_name)

        if not blob.exists():
            logger.error(f"File not found: {blob_name} in {bucket_name}")
            raise HTTPException(status_code=404, detail=f"{blob_name} not found in {bucket_name}")

        file_bytes = blob.download_as_bytes()

        if blob_name.lower().endswith(".pdf"):
            extracted_text = extract_text_from_pdf(file_bytes, vision_client)
        else:
            extracted_text = f"[Unsupported file type: {blob_name}]"

        all_texts.append({"file": blob_name, "content": extracted_text})

    return {"extracted_documents": all_texts}


def extract_text_from_pdf(pdf_bytes: bytes, vision_client: vision.ImageAnnotatorClient) -> str:
    """
    Extract text from a PDF file using PyMuPDF + Cloud Vision API OCR.
    """
    text = ""
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    except Exception as e:
        logger.exception("Failed to open PDF")
        raise HTTPException(status_code=400, detail="Invalid PDF file") from e

    for page_num, page in enumerate(doc, start=1):
        pix = page.get_pixmap()
        img_bytes = pix.tobytes("png")

        image = vision.Image(content=img_bytes)
        response = vision_client.document_text_detection(image=image)

        if response.error.message:
            logger.error(f"Vision API error: {response.error.message}")
            raise HTTPException(status_code=500, detail=response.error.message)

        text += response.full_text_annotation.text + "\n"

    return text.strip()


# === Audio Transcription ===
def transcribe_audio(
    source_bucket_name: str,
    source_file_name: str,
    output_bucket_name: str,
    output_file_name: str
) -> dict:
    """
    Transcribes MP3 audio from GCS and saves transcript to output bucket.
    """
    storage_client = get_storage_client()
    speech_client = get_speech_client()

    source_bucket = storage_client.bucket(source_bucket_name)
    source_blob = source_bucket.blob(source_file_name)

    if not source_blob.exists():
        logger.error(f"Audio file not found: {source_file_name} in {source_bucket_name}")
        raise HTTPException(status_code=404, detail="MP3 file not found in source bucket.")

    with NamedTemporaryFile(suffix=".mp3") as mp3_file, NamedTemporaryFile(suffix=".wav") as wav_file:
        # Download MP3
        source_blob.download_to_filename(mp3_file.name)

        # Convert MP3 -> WAV
        audio = AudioSegment.from_mp3(mp3_file.name)
        audio.export(wav_file.name, format="wav")

        # Upload temp WAV to GCS
        temp_bucket = storage_client.bucket(output_bucket_name)
        temp_wav_name = f"temp/{Path(wav_file.name).name}"
        temp_blob = temp_bucket.blob(temp_wav_name)
        temp_blob.upload_from_filename(wav_file.name)

        gcs_uri = f"gs://{output_bucket_name}/{temp_wav_name}"

        # Configure recognition
        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
            sample_rate_hertz=audio.frame_rate,
            language_code="en-US",
            enable_automatic_punctuation=True,
        )
        recognition_audio = speech.RecognitionAudio(uri=gcs_uri)

        try:
            operation = speech_client.long_running_recognize(config=config, audio=recognition_audio)
            response = operation.result(timeout=600)
        except Exception as e:
            logger.exception("Speech-to-text failed")
            raise HTTPException(status_code=500, detail="Speech-to-text failed") from e
        finally:
            # Cleanup temporary blob
            temp_blob.delete()

        transcription = " ".join([result.alternatives[0].transcript for result in response.results])

        # Save transcript
        output_bucket = storage_client.bucket(output_bucket_name)
        output_blob = output_bucket.blob(output_file_name)
        output_blob.upload_from_string(transcription.strip(), content_type="text/plain")

    return {
        "message": "Transcription completed successfully.",
        "output_file": f"gs://{output_bucket_name}/{output_file_name}",
    }



def upload_file_to_gcs(bucket_name: str, file: UploadFile, destination_blob_name: str) -> str:
    """
    Uploads a file from FastAPI backend to GCS bucket.

    Args:
        bucket_name: Target GCS bucket name.
        file: FastAPI UploadFile (from request).
        destination_blob_name: Desired path in the bucket.

    Returns:
        str: GCS URI of the uploaded file.
    """
    storage_client = get_storage_client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(destination_blob_name)

    try:
        blob.upload_from_file(file.file, content_type=file.content_type)
    except Exception as e:
        logger.exception("File upload failed")
        raise HTTPException(status_code=500, detail="Failed to upload file to GCS") from e

    return f"gs://{bucket_name}/{destination_blob_name}"
