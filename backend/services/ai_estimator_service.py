import re
from typing import List, Dict, Any

class AIEstimatorService:
    def __init__(self):
        # Common buzzwords associated with synthetic or AI writing style
        self.ai_buzzwords = {
            "delve", "tapestry", "furthermore", "moreover", "testament",
            "groundbreaking", "unprecedented", "in conclusion", "it is important to note",
            "demystify", "revolutionize", "beacon", "cutting-edge"
        }
        
        # Transition words indicating over-structured transitions
        self.transitions = {
            "consequently", "subsequently", "furthermore", "moreover", "on the other hand",
            "firstly", "secondly", "in addition", "therefore", "notably", "significantly",
            "indeed", "crucially"
        }

    def estimate_writing(self, text: str) -> Dict[str, Any]:
        """
        Analyzes writing patterns and estimates the likelihood of synthetic/AI structure.
        """
        # Clean double spaces/tabs
        cleaned_text = re.sub(r'\s+', ' ', text).strip()
        words = [w.lower() for w in re.findall(r'\b\w+\b', cleaned_text)]
        word_count = len(words)

        # Handle very short articles
        if word_count < 15:
            return {
                "score": 0,
                "category": "INSUFFICIENT_TEXT",
                "explanation": "ai_explanation_insufficient",
                "detected_signals": []
            }

        # 1. Sentence-Length Consistency
        sentences = [s.strip() for s in re.split(r'[.!?]+', cleaned_text) if s.strip()]
        sentence_lengths = [len(re.findall(r'\b\w+\b', s)) for s in sentences if len(re.findall(r'\b\w+\b', s)) > 0]
        
        sentence_score = 0.0
        similar_sentences_flag = False
        if len(sentence_lengths) >= 3:
            mean_len = sum(sentence_lengths) / len(sentence_lengths)
            variance = sum((x - mean_len) ** 2 for x in sentence_lengths) / len(sentence_lengths)
            std_dev = variance ** 0.5
            # Lower standard deviation indicates uniform sentence lengths (typical of simple AI text)
            if std_dev < 8.5:
                sentence_score = max(0.0, 30.0 - 3.5 * std_dev)
                if std_dev < 5.0:
                    similar_sentences_flag = True
        else:
            # Not enough sentences for reliable standard deviation, but has enough words
            sentence_score = 15.0

        # 2. Repetitive Phrasing / Vocabulary Diversity
        bigram_score = 0.0
        repetitive_phrasing_flag = False
        if word_count >= 2:
            bigrams = [(words[i], words[i+1]) for i in range(len(words)-1)]
            unique_bigrams = set(bigrams)
            bigram_repetition_rate = (len(bigrams) - len(unique_bigrams)) / len(bigrams)
            if bigram_repetition_rate > 0.10:
                bigram_score = min(30.0, bigram_repetition_rate * 150)
                if bigram_repetition_rate > 0.20:
                    repetitive_phrasing_flag = True

        # 3. Generic & Formulaic AI Words
        buzzword_matches = []
        for word in self.ai_buzzwords:
            # Use regex for whole-word matches or exact phrase search
            count = len(re.findall(rf'\b{re.escape(word)}\b', cleaned_text.lower()))
            if count > 0:
                buzzword_matches.append((word, count))
        
        buzzword_count = sum(c for _, c in buzzword_matches)
        buzzword_score = min(25.0, buzzword_count * 8.0)
        formulaic_flag = len(buzzword_matches) >= 2 or buzzword_count >= 3

        # 4. Repeated Transitions
        transition_matches = []
        for trans in self.transitions:
            count = len(re.findall(rf'\b{re.escape(trans)}\b', cleaned_text.lower()))
            if count > 0:
                transition_matches.append((trans, count))
                
        transition_count = sum(c for _, c in transition_matches)
        transition_score = min(20.0, transition_count * 6.0)
        transitions_flag = len(transition_matches) >= 2 or transition_count >= 3

        # Compute combined score
        final_score = int(min(100.0, sentence_score + bigram_score + buzzword_score + transition_score))

        # Categorize
        if final_score < 35:
            category = "LIKELY_HUMAN"
            explanation = "ai_explanation_natural"
        elif final_score < 65:
            category = "POSSIBLY_AI"
            explanation = "ai_explanation_typical"
        else:
            category = "STRONG_AI_PATTERNS"
            explanation = "ai_explanation_strong"

        # Determine structural signals (to map to frontend translation keys)
        signals = []
        if similar_sentences_flag:
            signals.append("ai_signal_similar_sentences")
        if repetitive_phrasing_flag:
            signals.append("ai_signal_repetitive_phrasing")
        if formulaic_flag:
            signals.append("ai_signal_formulaic_wording")
        if transitions_flag:
            signals.append("ai_signal_repeated_transitions")

        # Default signals if score is high but no specific flag was triggered
        if final_score >= 35 and not signals:
            signals.append("ai_signal_formulaic_wording")

        return {
            "score": final_score,
            "category": category,
            "explanation": explanation,
            "detected_signals": signals
        }

# Global singleton
ai_estimator_service = AIEstimatorService()
