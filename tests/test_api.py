"""
API endpoint tests
"""
import pytest
from fastapi.testclient import TestClient
from pathlib import Path
import sys

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))

from main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Test health check endpoint"""

    def test_root_endpoint(self):
        """Test root health check"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestLanguagesEndpoint:
    """Test languages endpoint"""

    def test_get_languages(self):
        """Test getting supported languages"""
        response = client.get("/api/languages")
        assert response.status_code == 200
        data = response.json()
        assert "languages" in data
        assert isinstance(data["languages"], dict)
        assert "en" in data["languages"]
        assert "es" in data["languages"]


class TestTranscriptionEndpoint:
    """Test transcription endpoint"""

    def test_transcribe_without_file(self):
        """Test transcription without file should fail"""
        response = client.post("/api/transcribe")
        assert response.status_code == 422  # Validation error

    def test_transcribe_with_invalid_file_type(self):
        """Test transcription with invalid file type"""
        files = {"file": ("test.txt", b"test content", "text/plain")}
        response = client.post("/api/transcribe", files=files)
        assert response.status_code == 400
        assert "Unsupported file type" in response.json()["detail"]


class TestTranslationEndpoint:
    """Test translation endpoint"""

    def test_translate_without_text(self):
        """Test translation without text should fail"""
        response = client.post("/api/translate")
        assert response.status_code == 422

    def test_translate_empty_text(self):
        """Test translation with empty text"""
        data = {
            "text": "",
            "source_language": "en",
            "target_languages": "es",
        }
        response = client.post("/api/translate", data=data)
        assert response.status_code == 400

    def test_translate_valid_request(self):
        """Test valid translation request"""
        data = {
            "text": "Hello, world!",
            "source_language": "en",
            "target_languages": "es",
        }
        response = client.post("/api/translate", data=data)
        assert response.status_code == 200
        result = response.json()
        assert "original_text" in result
        assert "translations" in result
        assert "es" in result["translations"]


class TestProcessEndpoint:
    """Test full processing endpoint"""

    def test_process_without_file(self):
        """Test process endpoint without file"""
        response = client.post("/api/process")
        assert response.status_code == 422
