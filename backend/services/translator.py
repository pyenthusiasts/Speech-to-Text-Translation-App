"""
Translation service using deep-translator
"""
from deep_translator import GoogleTranslator
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


class TranslationService:
    """Service for translating text between languages"""

    # Supported languages mapping
    LANGUAGES = {
        "en": "English",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
        "it": "Italian",
        "pt": "Portuguese",
        "ru": "Russian",
        "ja": "Japanese",
        "ko": "Korean",
        "zh-CN": "Chinese (Simplified)",
        "zh-TW": "Chinese (Traditional)",
        "ar": "Arabic",
        "hi": "Hindi",
        "tr": "Turkish",
        "pl": "Polish",
        "nl": "Dutch",
        "sv": "Swedish",
        "da": "Danish",
        "fi": "Finnish",
        "no": "Norwegian",
        "cs": "Czech",
        "ro": "Romanian",
        "uk": "Ukrainian",
        "vi": "Vietnamese",
        "th": "Thai",
        "id": "Indonesian",
        "ms": "Malay",
        "he": "Hebrew",
        "el": "Greek",
    }

    def __init__(self):
        """Initialize translation service"""
        logger.info("Translation service initialized")

    def get_supported_languages(self) -> Dict[str, str]:
        """Get dictionary of supported languages"""
        return self.LANGUAGES.copy()

    async def translate(
        self,
        text: str,
        source_lang: str,
        target_langs: List[str],
    ) -> Dict[str, str]:
        """
        Translate text to multiple target languages

        Args:
            text: Text to translate
            source_lang: Source language code
            target_langs: List of target language codes

        Returns:
            Dictionary mapping language codes to translated text
        """
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")

        translations = {}

        for target_lang in target_langs:
            try:
                # Skip if source and target are the same
                if source_lang == target_lang:
                    translations[target_lang] = text
                    continue

                # Translate
                translator = GoogleTranslator(source=source_lang, target=target_lang)
                translated = translator.translate(text)
                translations[target_lang] = translated

                logger.info(f"Translated to {target_lang}: {len(translated)} chars")

            except Exception as e:
                logger.error(f"Translation to {target_lang} failed: {str(e)}")
                translations[target_lang] = f"Translation failed: {str(e)}"

        return translations

    def translate_single(
        self,
        text: str,
        source_lang: str,
        target_lang: str,
    ) -> str:
        """
        Translate text to a single target language

        Args:
            text: Text to translate
            source_lang: Source language code
            target_lang: Target language code

        Returns:
            Translated text
        """
        try:
            if source_lang == target_lang:
                return text

            translator = GoogleTranslator(source=source_lang, target=target_lang)
            return translator.translate(text)

        except Exception as e:
            logger.error(f"Translation failed: {str(e)}")
            raise Exception(f"Translation failed: {str(e)}")
