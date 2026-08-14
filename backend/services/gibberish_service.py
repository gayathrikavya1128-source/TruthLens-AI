"""
TruthLens AI - Gibberish & Content Quality Detection Service
Detects nonsensical, unreadable, or keyboard-mashed text patterns as an additional linguistic/content-quality signal.
"""

import re
from typing import Dict, Any

class GibberishService:
    def __init__(self):
        # Keyboard mash patterns and common gibberish sequences
        self.keyboard_mash_patterns = [
            r'asdfgh', r'qwerty', r'zxcvbn', r'hjkl;', r'dfghjk',
            r'(.)\1{4,}',  # 5 or more repeated identical characters
        ]

    def detect_gibberish(self, text: str) -> Dict[str, Any]:
        """
        Analyzes article text for gibberish, keyboard mashing, or extreme content quality anomalies.
        
        Returns:
            Dict containing is_gibberish (bool), score (0-100), modifier (0.0 or 30.0),
            warning_signal (str or None), and explanation (str).
        """
        cleaned = text.strip()
        if not cleaned:
            return {
                "is_gibberish": False,
                "score": 0.0,
                "modifier": 0.0,
                "warning_signal": None,
                "explanation": "No text provided for gibberish analysis."
            }

        words = [w.lower() for w in re.findall(r'\b[a-zA-Z0-9]+\b', cleaned)]
        if not words:
            return {
                "is_gibberish": False,
                "score": 0.0,
                "modifier": 0.0,
                "warning_signal": None,
                "explanation": "Insufficient words for gibberish analysis."
            }

        gibberish_flags = 0
        total_words = len(words)

        # 1. Check for keyboard mash regex patterns
        mash_count = 0
        for pattern in self.keyboard_mash_patterns:
            if re.search(pattern, cleaned.lower()):
                mash_count += 1
        if mash_count > 0:
            gibberish_flags += 2

        # 2. Check for low vowel ratio in long words
        long_words = [w for w in words if len(w) >= 5 and w.isalpha()]
        if long_words:
            vowel_pattern = re.compile(r'[aeiouy]')
            low_vowel_words = [w for w in long_words if len(vowel_pattern.findall(w)) / len(w) < 0.15]
            if len(low_vowel_words) / len(long_words) > 0.3:
                gibberish_flags += 2

        # 3. Check for unusually high average word length without punctuation
        avg_word_len = sum(len(w) for w in words) / total_words
        if avg_word_len > 14.0:
            gibberish_flags += 2

        # Determine threshold
        is_gibberish = gibberish_flags >= 2
        score = min(100.0, gibberish_flags * 35.0)

        if is_gibberish:
            warning_signal = (
                "⚠️ Content Quality Alert: High concentration of unreadable character sequences or gibberish text patterns detected."
            )
            explanation = "Article text exhibits low linguistic readability / gibberish features."
            modifier = 30.0
        else:
            warning_signal = None
            explanation = "Text exhibits normal character distribution and word structures."
            modifier = 0.0

        return {
            "is_gibberish": is_gibberish,
            "score": score,
            "modifier": modifier,
            "warning_signal": warning_signal,
            "explanation": explanation
        }

# Global singleton
gibberish_service = GibberishService()
