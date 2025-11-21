"""
Speech-to-Text service using OpenAI Whisper
"""
import whisper
import torch
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class SpeechToTextService:
    """Service for converting speech to text using Whisper"""

    def __init__(self, model_size: str = "base"):
        """
        Initialize Whisper model

        Args:
            model_size: Whisper model size (tiny, base, small, medium, large)
        """
        self.model_size = model_size
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"Loading Whisper model '{model_size}' on {self.device}")
        self.model = whisper.load_model(model_size, device=self.device)
        logger.info("Whisper model loaded successfully")

    async def transcribe(
        self,
        audio_path: str,
        language: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Transcribe audio file to text

        Args:
            audio_path: Path to audio file
            language: Optional language code (e.g., 'en', 'es')

        Returns:
            Dictionary with transcription results
        """
        try:
            logger.info(f"Transcribing audio: {audio_path}")

            # Transcribe with Whisper
            result = self.model.transcribe(
                audio_path,
                language=language,
                fp16=(self.device == "cuda"),
            )

            # Extract segments with timestamps
            segments = []
            if "segments" in result:
                for seg in result["segments"]:
                    segments.append({
                        "start": seg["start"],
                        "end": seg["end"],
                        "text": seg["text"].strip(),
                    })

            logger.info(f"Transcription successful: {len(result['text'])} characters")

            return {
                "text": result["text"].strip(),
                "language": result.get("language", language),
                "segments": segments,
                "duration": segments[-1]["end"] if segments else None,
            }

        except Exception as e:
            logger.error(f"Transcription error: {str(e)}")
            raise Exception(f"Failed to transcribe audio: {str(e)}")

    def change_model(self, model_size: str):
        """Change the Whisper model size"""
        logger.info(f"Changing model from {self.model_size} to {model_size}")
        self.model_size = model_size
        self.model = whisper.load_model(model_size, device=self.device)
        logger.info("Model changed successfully")
