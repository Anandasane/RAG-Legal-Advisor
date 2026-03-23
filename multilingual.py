"""
Multilingual Support Module
============================
Supports 12+ Indian languages for the Cyber Law Chatbot.
Uses free deep-translator (no API key needed).
"""

from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory
from loguru import logger
from typing import Optional
import re

# Ensure consistent language detection
DetectorFactory.seed = 42

# ─────────────────────────────────────────────────────────────────
# Language Configuration
# ─────────────────────────────────────────────────────────────────

SUPPORTED_LANGUAGES = {
    "en": {"name": "English",       "native": "English",    "script": "latin"},
    "hi": {"name": "Hindi",         "native": "हिन्दी",       "script": "devanagari"},
    "bn": {"name": "Bengali",       "native": "বাংলা",        "script": "bengali"},
    "ta": {"name": "Tamil",         "native": "தமிழ்",       "script": "tamil"},
    "te": {"name": "Telugu",        "native": "తెలుగు",      "script": "telugu"},
    "mr": {"name": "Marathi",       "native": "मराठी",       "script": "devanagari"},
    "gu": {"name": "Gujarati",      "native": "ગુજરાતી",     "script": "gujarati"},
    "kn": {"name": "Kannada",       "native": "ಕನ್ನಡ",       "script": "kannada"},
    "ml": {"name": "Malayalam",     "native": "മലയാളം",     "script": "malayalam"},
    "pa": {"name": "Punjabi",       "native": "ਪੰਜਾਬੀ",     "script": "gurmukhi"},
    "ur": {"name": "Urdu",          "native": "اردو",        "script": "arabic"},
    "or": {"name": "Odia",          "native": "ଓଡ଼ିଆ",       "script": "odia"},
}

# Legal terms that should NOT be translated (remain in English)
LEGAL_TERMS_NO_TRANSLATE = [
    "IT Act", "IPC", "CrPC", "FIR", "PIL", "CERT-In",
    "NCIIPC", "DPDPA", "SPDI", "MHA", "TRAI", "RBI",
    "Section", "Article", "Clause", "Schedule",
    "UPI", "BHIM", "KYC", "OTP",
    "WhatsApp", "Facebook", "Google", "YouTube",
]

# ─────────────────────────────────────────────────────────────────
# Core Translation Class
# ─────────────────────────────────────────────────────────────────

class MultilingualHandler:
    """
    Handles language detection, query translation, and response translation
    for the Indian Cyber Law chatbot.
    """

    def __init__(self):
        self.cache: dict = {}  # Simple in-memory translation cache
        logger.info("MultilingualHandler initialized with {} supported languages", len(SUPPORTED_LANGUAGES))

    def detect_language(self, text: str) -> str:
        """Detect the language of input text. Returns language code (e.g., 'hi', 'en')."""
        try:
            # Only detect if text is meaningful
            if len(text.strip()) < 5:
                return "en"

            detected = detect(text)

            # langdetect uses slightly different codes for some Indian languages
            code_mapping = {
                "zh-cn": "zh",
                "zh-tw": "zh",
            }
            detected = code_mapping.get(detected, detected)

            if detected in SUPPORTED_LANGUAGES:
                logger.debug("Detected language: {} ({})", detected, SUPPORTED_LANGUAGES[detected]["name"])
                return detected
            else:
                logger.debug("Detected unsupported language: {}, defaulting to 'en'", detected)
                return "en"

        except Exception as e:
            logger.warning("Language detection failed: {}. Defaulting to English.", e)
            return "en"

    def _protect_legal_terms(self, text: str) -> tuple[str, dict]:
        """
        Replace legal terms with placeholders before translation,
        so they are preserved exactly in the output.
        """
        placeholders = {}
        protected_text = text

        for i, term in enumerate(LEGAL_TERMS_NO_TRANSLATE):
            if term in protected_text:
                placeholder = f"__LEGAL_{i}__"
                placeholders[placeholder] = term
                protected_text = protected_text.replace(term, placeholder)

        return protected_text, placeholders

    def _restore_legal_terms(self, text: str, placeholders: dict) -> str:
        """Restore legal terms from placeholders after translation."""
        for placeholder, term in placeholders.items():
            text = text.replace(placeholder, term)
        return text

    def translate(
        self,
        text: str,
        target_lang: str,
        source_lang: str = "auto"
    ) -> str:
        """
        Translate text from source_lang to target_lang.
        Returns original text if translation fails.
        """
        # No translation needed
        if target_lang == "en" and source_lang == "en":
            return text
        if target_lang == source_lang:
            return text
        if not text.strip():
            return text

        # Check cache
        cache_key = f"{source_lang}:{target_lang}:{hash(text)}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        try:
            # Protect legal terms
            protected_text, placeholders = self._protect_legal_terms(text)

            # Split long text into chunks (GoogleTranslator has a 5000 char limit)
            chunks = self._split_text(protected_text, max_length=4500)
            translated_chunks = []

            for chunk in chunks:
                translator = GoogleTranslator(
                    source=source_lang if source_lang != "auto" else "auto",
                    target=target_lang
                )
                translated_chunk = translator.translate(chunk)
                translated_chunks.append(translated_chunk or chunk)

            translated = " ".join(translated_chunks)

            # Restore legal terms
            translated = self._restore_legal_terms(translated, placeholders)

            # Cache the result
            self.cache[cache_key] = translated

            logger.debug("Translated from {} to {}: {}...".format(
                source_lang, target_lang, translated[:50]
            ))
            return translated

        except Exception as e:
            logger.error("Translation failed ({}→{}): {}", source_lang, target_lang, e)
            return text  # Return original if translation fails

    def translate_to_english(self, text: str, source_lang: Optional[str] = None) -> tuple[str, str]:
        """
        Translate text to English for processing by the RAG pipeline.
        Returns (translated_text, detected_language_code).
        """
        if source_lang is None:
            source_lang = self.detect_language(text)

        if source_lang == "en":
            return text, "en"

        english_text = self.translate(text, target_lang="en", source_lang=source_lang)
        return english_text, source_lang

    def translate_response(
        self,
        response: str,
        target_lang: str,
        preserve_citations: bool = True
    ) -> str:
        """
        Translate a legal response to the target language.
        Optionally preserves citation patterns like [Section X, IT Act].
        """
        if target_lang == "en":
            return response

        if preserve_citations:
            # Extract citations (e.g., [Source: IT Act 2000, Section: 66])
            citation_pattern = r'\[Source:.*?\]|\[Section:.*?\]|\[Act:.*?\]'
            citations = re.findall(citation_pattern, response)
            for i, citation in enumerate(citations):
                response = response.replace(citation, f"__CITATION_{i}__")

        translated = self.translate(response, target_lang=target_lang, source_lang="en")

        if preserve_citations:
            for i, citation in enumerate(citations):
                translated = translated.replace(f"__CITATION_{i}__", citation)

        return translated

    def _split_text(self, text: str, max_length: int = 4500) -> list[str]:
        """Split text into chunks respecting sentence boundaries."""
        if len(text) <= max_length:
            return [text]

        chunks = []
        sentences = text.split('. ')
        current_chunk = ""

        for sentence in sentences:
            if len(current_chunk) + len(sentence) + 2 <= max_length:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + ". "

        if current_chunk:
            chunks.append(current_chunk.strip())

        return chunks if chunks else [text[:max_length]]

    def get_ui_strings(self, lang: str) -> dict:
        """Return UI strings in the specified language."""
        strings = {
            "en": {
                "title": "Indian Cyber Law Advisor",
                "subtitle": "AI-powered legal guidance on Indian cyber laws",
                "input_placeholder": "Ask your cyber law question...",
                "thinking": "Analyzing your legal query...",
                "disclaimer": "⚠️ This is AI-generated legal information, not formal legal advice. Consult a licensed advocate for your specific case.",
                "sources": "Legal Sources",
                "no_answer": "I couldn't find relevant information in the Indian cyber law database for your query.",
                "language_label": "Select Language",
                "welcome": "Welcome! I can help you understand Indian cyber laws including the IT Act 2000, DPDPA 2023, and related regulations.",
                "error": "An error occurred. Please try again.",
            },
            "hi": {
                "title": "भारतीय साइबर कानून सलाहकार",
                "subtitle": "भारतीय साइबर कानूनों पर AI-आधारित कानूनी मार्गदर्शन",
                "input_placeholder": "अपना साइबर कानून प्रश्न पूछें...",
                "thinking": "आपकी कानूनी जानकारी का विश्लेषण हो रहा है...",
                "disclaimer": "⚠️ यह AI-जनित कानूनी जानकारी है, औपचारिक कानूनी सलाह नहीं। अपने विशिष्ट मामले के लिए एक लाइसेंस प्राप्त वकील से परामर्श करें।",
                "sources": "कानूनी स्रोत",
                "no_answer": "आपकी क्वेरी के लिए भारतीय साइबर कानून डेटाबेस में प्रासंगिक जानकारी नहीं मिली।",
                "language_label": "भाषा चुनें",
                "welcome": "स्वागत है! मैं आपको IT अधिनियम 2000, DPDPA 2023 सहित भारतीय साइबर कानूनों को समझने में मदद कर सकता हूं।",
                "error": "एक त्रुटि हुई। कृपया पुनः प्रयास करें।",
            },
            "ta": {
                "title": "இந்திய சைபர் சட்ட ஆலோசகர்",
                "subtitle": "இந்திய சைபர் சட்டங்களில் AI-ஆதரவு சட்ட வழிகாட்டுதல்",
                "input_placeholder": "உங்கள் சைபர் சட்ட கேள்வியை கேளுங்கள்...",
                "thinking": "உங்கள் சட்ட கேள்வியை பகுப்பாய்வு செய்கிறோம்...",
                "disclaimer": "⚠️ இது AI உருவாக்கிய சட்ட தகவல், முறையான சட்ட ஆலோசனை அல்ல.",
                "sources": "சட்ட ஆதாரங்கள்",
                "no_answer": "உங்கள் கேள்விக்கு இந்திய சைபர் சட்ட தரவுத்தளத்தில் தொடர்புடைய தகவல் கிடைக்கவில்லை.",
                "language_label": "மொழியை தேர்ந்தெடுக்கவும்",
                "welcome": "வணக்கம்! IT சட்டம் 2000, DPDPA 2023 உட்பட இந்திய சைபர் சட்டங்களை புரிந்துகொள்ள உதவுகிறேன்.",
                "error": "பிழை ஏற்பட்டது. மீண்டும் முயற்சிக்கவும்.",
            },
            "te": {
                "title": "భారతీయ సైబర్ చట్ట సలహాదారు",
                "subtitle": "భారతీయ సైబర్ చట్టాలపై AI-ఆధారిత చట్టపరమైన మార్గదర్శకత్వం",
                "input_placeholder": "మీ సైబర్ చట్ట ప్రశ్న అడగండి...",
                "thinking": "మీ చట్టపరమైన ప్రశ్నను విశ్లేషిస్తున్నాం...",
                "disclaimer": "⚠️ ఇది AI-రూపొందించిన చట్టపరమైన సమాచారం, అధికారిక చట్టపరమైన సలహా కాదు.",
                "sources": "చట్టపరమైన మూలాలు",
                "no_answer": "మీ ప్రశ్నకు భారతీయ సైబర్ చట్ట డేటాబేస్‌లో సంబంధిత సమాచారం కనుగొనబడలేదు.",
                "language_label": "భాష ఎంచుకోండి",
                "welcome": "స్వాగతం! IT చట్టం 2000, DPDPA 2023 సహా భారతీయ సైబర్ చట్టాలను అర్థం చేసుకోవడంలో నేను సహాయం చేయగలను.",
                "error": "లోపం సంభవించింది. దయచేసి మళ్ళీ ప్రయత్నించండి.",
            },
            "bn": {
                "title": "ভারতীয় সাইবার আইন উপদেষ্টা",
                "subtitle": "ভারতীয় সাইবার আইনে AI-চালিত আইনি নির্দেশিকা",
                "input_placeholder": "আপনার সাইবার আইনের প্রশ্ন জিজ্ঞাসা করুন...",
                "thinking": "আপনার আইনি প্রশ্ন বিশ্লেষণ করা হচ্ছে...",
                "disclaimer": "⚠️ এটি AI-উত্পন্ন আইনি তথ্য, আনুষ্ঠানিক আইনি পরামর্শ নয়।",
                "sources": "আইনি উৎস",
                "no_answer": "আপনার প্রশ্নের জন্য ভারতীয় সাইবার আইন ডাটাবেসে প্রাসঙ্গিক তথ্য পাওয়া যায়নি।",
                "language_label": "ভাষা নির্বাচন করুন",
                "welcome": "স্বাগতম! IT আইন 2000, DPDPA 2023 সহ ভারতীয় সাইবার আইন বুঝতে আমি সাহায্য করতে পারি।",
                "error": "একটি ত্রুটি ঘটেছে। অনুগ্রহ করে আবার চেষ্টা করুন।",
            },
            "mr": {
                "title": "भारतीय सायबर कायदा सल्लागार",
                "subtitle": "भारतीय सायबर कायद्यांवर AI-आधारित कायदेशीर मार्गदर्शन",
                "input_placeholder": "तुमचा सायबर कायदा प्रश्न विचारा...",
                "thinking": "तुमच्या कायदेशीर प्रश्नाचे विश्लेषण केले जात आहे...",
                "disclaimer": "⚠️ हे AI-निर्मित कायदेशीर माहिती आहे, अधिकृत कायदेशीर सल्ला नाही।",
                "sources": "कायदेशीर स्रोत",
                "no_answer": "तुमच्या प्रश्नासाठी भारतीय सायबर कायदा डेटाबेसमध्ये संबंधित माहिती आढळली नाही.",
                "language_label": "भाषा निवडा",
                "welcome": "स्वागत आहे! IT कायदा 2000, DPDPA 2023 सह भारतीय सायबर कायदे समजून घेण्यात मी मदत करू शकतो.",
                "error": "त्रुटी आली. कृपया पुन्हा प्रयत्न करा.",
            },
        }

        # Default to English if language not in the UI strings dict
        return strings.get(lang, strings["en"])


# ─────────────────────────────────────────────────────────────────
# Singleton instance
# ─────────────────────────────────────────────────────────────────
multilingual_handler = MultilingualHandler()
