import re

class TeluguLanguageDetector:
    def detect(self, text):
        if not text:
            return "UNKNOWN", 0.0
            
        # Count Telugu characters
        telugu_chars = len(re.findall(r'[\u0C00-\u0C7F]', text))
        total_chars = len(re.sub(r'\s+', '', text))
        
        if total_chars == 0:
            return "UNKNOWN", 0.0
            
        confidence = telugu_chars / total_chars
        
        if confidence > 0.5:
            return "TELUGU", confidence
        elif confidence > 0.1:
            return "PARTIAL_TELUGU", confidence
        else:
            return "OTHER", 1.0 - confidence

if __name__ == "__main__":
    detector = TeluguLanguageDetector()
    samples = [
        "తెలుగు భాష ఎంతో మధురమైనది.",
        "Hello, how are you?",
        "This is a mix of English and తెలుగు."
    ]
    
    output_path = "data/processed/lang_detector_sample_output.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        for s in samples:
            lang, conf = detector.detect(s)
            f.write(f"Text: {s}\nDetected: {lang} (Confidence: {conf:.2f})\n\n")
    print(f"Language detection results saved to {output_path}")
