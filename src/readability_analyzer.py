import re

class TeluguReadabilityAnalyzer:
    def analyze(self, text):
        if not text:
            return {"score": 0, "level": "Easy"}
            
        sentences = re.split(r'[.!?|]', text)
        sentences = [s for s in sentences if s.strip()]
        
        words = text.split()
        total_words = len(words)
        total_sentences = len(sentences)
        
        if total_sentences == 0 or total_words == 0:
            return {"score": 0, "level": "Easy"}
            
        avg_sentence_length = total_words / total_sentences
        
        # Heuristic for complex words: words with many conjuncts (othulu)
        complex_words = sum(1 for w in words if len(re.findall(r'[\u0C4D]', w)) > 2)
        complex_word_ratio = complex_words / total_words
        
        # Simple score combining length and complexity
        score = (avg_sentence_length * 0.5) + (complex_word_ratio * 50)
        
        level = "Easy"
        if score > 15:
            level = "Hard"
        elif score > 8:
            level = "Medium"
            
        return {
            "score": round(score, 2),
            "level": level,
            "avg_sentence_length": round(avg_sentence_length, 2),
            "complex_word_ratio": round(complex_word_ratio, 2)
        }

if __name__ == "__main__":
    analyzer = TeluguReadabilityAnalyzer()
    samples = [
        "అమ్మ పాలు ఇచ్చింది.",
        "హైదరాబాద్‌లోని బహుళజాతి సంస్థలలో వేలాది మంది ఉద్యోగులు పనిచేస్తున్నారు."
    ]
    
    for s in samples:
        print(f"Text: {s}")
        print(f"Result: {analyzer.analyze(s)}\n")
