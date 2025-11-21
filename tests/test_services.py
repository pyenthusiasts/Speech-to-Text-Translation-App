"""
Service layer tests
"""
import pytest
from pathlib import Path
import sys

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))

from services.translator import TranslationService


class TestTranslationService:
    """Test translation service"""

    @pytest.fixture
    def translation_service(self):
        """Create translation service instance"""
        return TranslationService()

    def test_get_supported_languages(self, translation_service):
        """Test getting supported languages"""
        languages = translation_service.get_supported_languages()
        assert isinstance(languages, dict)
        assert len(languages) > 0
        assert "en" in languages
        assert "es" in languages
        assert languages["en"] == "English"

    @pytest.mark.asyncio
    async def test_translate_single_language(self, translation_service):
        """Test translating to a single language"""
        result = await translation_service.translate(
            text="Hello",
            source_lang="en",
            target_langs=["es"]
        )
        assert isinstance(result, dict)
        assert "es" in result
        assert len(result["es"]) > 0

    @pytest.mark.asyncio
    async def test_translate_multiple_languages(self, translation_service):
        """Test translating to multiple languages"""
        result = await translation_service.translate(
            text="Hello",
            source_lang="en",
            target_langs=["es", "fr", "de"]
        )
        assert isinstance(result, dict)
        assert len(result) == 3
        assert all(lang in result for lang in ["es", "fr", "de"])

    @pytest.mark.asyncio
    async def test_translate_same_language(self, translation_service):
        """Test translating to same language returns original"""
        text = "Hello, world!"
        result = await translation_service.translate(
            text=text,
            source_lang="en",
            target_langs=["en"]
        )
        assert result["en"] == text

    @pytest.mark.asyncio
    async def test_translate_empty_text(self, translation_service):
        """Test translating empty text raises error"""
        with pytest.raises(ValueError):
            await translation_service.translate(
                text="",
                source_lang="en",
                target_langs=["es"]
            )

    def test_translate_single_sync(self, translation_service):
        """Test synchronous single translation"""
        result = translation_service.translate_single(
            text="Hello",
            source_lang="en",
            target_lang="es"
        )
        assert isinstance(result, str)
        assert len(result) > 0
