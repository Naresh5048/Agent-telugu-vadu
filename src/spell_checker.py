import pandas as pd
import os
import difflib

class TeluguSpellChecker:
    def __init__(self, unigram_path):
        self.vocabulary = set()
        if os.path.exists(unigram_path):
            df = pd.read_csv(unigram_path, sep='\t')
            self.vocabulary = set(df['Word'].astype(str))
            
    def check(self, word):
        return word in self.vocabulary
        
    def suggest(self, word, n=5):
        if self.check(word):
            return [word]
        # Use difflib to find closest matches
        return difflib.get_close_matches(word, list(self.vocabulary), n=n, cutoff=0.6)

if __name__ == "__main__":
    unigram_file = "data/processed/unigrams.txt"
    checker = TeluguSpellChecker(unigram_file)
    word = "తల్గు" # Misspelled 'తెలుగు'
    print(f"Checking word: {word}")
    if not checker.check(word):
        print(f"Suggestions: {checker.suggest(word)}")
    else:
        print("Word is correct.")
