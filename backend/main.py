"""
Main FastAPI application for Speech-to-Text & Translation App
"""
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from typing import Optional, List
import os
import tempfile
import uuid
from pathlib import Path

from services.speech_to_text import SpeechToTextService
from services.translator import TranslationService
from models.schemas import (
    TranscriptionResponse,
    TranslationResponse,
    LanguageListResponse,
)

# Initialize FastAPI app
app = FastAPI(
    title="Speech-to-Text & Translation API",
    description="Convert audio to text and translate to multiple languages",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
stt_service = SpeechToTextService()
translation_service = TranslationService()

# Create necessary directories
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Speech-to-Text & Translation API"}


@app.get("/api/languages", response_model=LanguageListResponse)
async def get_supported_languages():
    """Get list of supported languages for translation"""
    languages = translation_service.get_supported_languages()
    return {"languages": languages}


@app.post("/api/transcribe", response_model=TranscriptionResponse)
async def transcribe_audio(
    file: UploadFile = File(...),
    language: Optional[str] = Form(None),
):
    """
    Transcribe audio file to text using Whisper

    Args:
        file: Audio file (wav, mp3, m4a, ogg, etc.)
        language: Optional language code (e.g., 'en', 'es', 'fr')

    Returns:
        Transcription result with text and metadata
    """
    if not file:
        raise HTTPException(status_code=400, detail="No file provided")

    # Validate file type
    allowed_extensions = {".wav", ".mp3", ".m4a", ".ogg", ".flac", ".webm"}
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}",
        )

    # Save uploaded file temporarily
    file_id = str(uuid.uuid4())
    temp_path = UPLOAD_DIR / f"{file_id}{file_ext}"

    try:
        # Save file
        content = await file.read()
        with open(temp_path, "wb") as f:
            f.write(content)

        # Transcribe
        result = await stt_service.transcribe(str(temp_path), language=language)

        return TranscriptionResponse(
            text=result["text"],
            language=result["language"],
            duration=result.get("duration"),
            segments=result.get("segments", []),
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")

    finally:
        # Cleanup
        if temp_path.exists():
            temp_path.unlink()


@app.post("/api/translate", response_model=TranslationResponse)
async def translate_text(
    text: str = Form(...),
    source_language: str = Form(...),
    target_languages: str = Form(...),  # Comma-separated list
):
    """
    Translate text to multiple target languages

    Args:
        text: Text to translate
        source_language: Source language code
        target_languages: Comma-separated target language codes

    Returns:
        Translation results for all target languages
    """
    if not text or not text.strip():
        raise HTTPException(status_code=400, detail="No text provided")

    target_langs = [lang.strip() for lang in target_languages.split(",")]

    if not target_langs:
        raise HTTPException(status_code=400, detail="No target languages provided")

    try:
        translations = await translation_service.translate(
            text, source_language, target_langs
        )

        return TranslationResponse(
            original_text=text,
            source_language=source_language,
            translations=translations,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(e)}")


@app.post("/api/process", response_model=dict)
async def process_audio_full(
    file: UploadFile = File(...),
    source_language: Optional[str] = Form(None),
    target_languages: Optional[str] = Form(None),
):
    """
    Full pipeline: transcribe audio and translate to target languages

    Args:
        file: Audio file
        source_language: Optional source language for transcription
        target_languages: Optional comma-separated target language codes

    Returns:
        Complete transcription and translation results
    """
    # Step 1: Transcribe
    transcription_result = await transcribe_audio(file, source_language)

    # Step 2: Translate if target languages provided
    translations = {}
    if target_languages:
        target_langs = [lang.strip() for lang in target_languages.split(",")]
        translations = await translation_service.translate(
            transcription_result.text,
            transcription_result.language,
            target_langs,
        )

    return {
        "transcription": transcription_result.dict(),
        "translations": translations,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
