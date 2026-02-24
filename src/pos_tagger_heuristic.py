from indicnlp.tokenize import indic_tokenize
import re
import os

class TeluguHeuristicPOSTagger:
    def __init__(self, stop_words_path=None):
        self.stop_words = set()
        if stop_words_path and os.path.exists(stop_words_path):
            with open(stop_words_path, 'r', encoding='utf-8') as f:
                for line in f:
                    self.stop_words.add(line.strip())
        
        # Suffix-based rules for Telugu POS tagging
        self.noun_suffixes = ['డు', 'ము', 'వు', 'లు', 'ని', 'ను', 'ల', 'కు', 'కి', 'తో', 'నే', 'వల్ల', 'కంటే', 'లో', 'పైన']
        self.verb_suffixes = ['తాను', 'తాము', 'తావు', 'తారు', 'తాడు', 'తది', 'ను', 'ము', 'వు', 'రు', 'డు', 'ది', 'గా', 'డం', 'స్తూ']

    def tag(self, sentence):
        tokens = indic_tokenize.trivial_tokenize(sentence, lang='te')
        tagged_sentence = []
        
        for token in tokens:
            if not re.search(r'[\u0C00-\u0C7F]', token):
                tagged_sentence.append((token, 'PUNC' if re.match(r'[^\w\s]', token) else 'OTHER'))
                continue
                
            if token in self.stop_words:
                tagged_sentence.append((token, 'STOP'))
                continue
            
            # Heuristic rules
            tag = 'NOUN' # Default
            
            for s in self.verb_suffixes:
                if token.endswith(s):
                    tag = 'VERB'
                    break
            
            if tag == 'NOUN':
                for s in self.noun_suffixes:
                    if token.endswith(s):
                        tag = 'NOUN'
                        break
            
            tagged_sentence.append((token, tag))
            
        return tagged_sentence

if __name__ == "__main__":
    tagger = TeluguHeuristicPOSTagger("data/processed/stop_words_te.txt")
    sample = "తెలుగు భాష ఎంతో మధురమైనది."
    results = tagger.tag(sample)
    
    output_path = "data/processed/pos_tagger_sample_output.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"Sample Sentence: {sample}\n")
        f.write("Tagged tokens:\n")
        for token, tag in results:
            f.write(f"{token}\t{tag}\n")
    print(f"POS tagging results saved to {output_path}")
