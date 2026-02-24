import os
import re
from collections import Counter
from indicnlp.tokenize import indic_tokenize

def tokenize_telugu(text):
    # indic_tokenize.trivial_tokenize returns a list of tokens
    return indic_tokenize.trivial_tokenize(text, lang='te')

def generate_ngrams(tokens, n):
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]

def process_corpus(input_path, output_dir):
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found.")
        return

    unigrams = Counter()
    bigrams = Counter()
    trigrams = Counter()

    with open(input_path, 'r', encoding='utf-8') as f:
        # Skip header
        next(f)
        for line in f:
            line = line.strip()
            if not line or line == "Sentence":
                continue
                
            parts = line.split('\t')
            sentence = parts[0]
            freq = int(parts[1]) if len(parts) > 1 else 1
            
            tokens = tokenize_telugu(sentence)
            # Remove punctuation from tokens for frequency lists
            tokens = [t for t in tokens if re.search(r'[\u0C00-\u0C7F]', t)]
            
            if not tokens:
                continue
                
            # Unigrams
            for t in tokens:
                unigrams[t] += freq
                
            # Bigrams
            for bg in generate_ngrams(tokens, 2):
                bigrams[bg] += freq
                
            # Trigrams
            for tg in generate_ngrams(tokens, 3):
                trigrams[tg] += freq

    # Save Unigrams
    with open(os.path.join(output_dir, 'unigrams.txt'), 'w', encoding='utf-8') as f:
        f.write("Word\tFrequency\n")
        for word, count in unigrams.most_common():
            f.write(f"{word}\t{count}\n")
            
    # Save Bigrams
    with open(os.path.join(output_dir, 'bigrams.txt'), 'w', encoding='utf-8') as f:
        f.write("Bigram\tFrequency\n")
        for bg, count in bigrams.most_common():
            f.write(f"{' '.join(bg)}\t{count}\n")
            
    # Save Trigrams
    with open(os.path.join(output_dir, 'trigrams.txt'), 'w', encoding='utf-8') as f:
        f.write("Trigram\tFrequency\n")
        for tg, count in trigrams.most_common():
            f.write(f"{' '.join(tg)}\t{count}\n")
            
    print(f"Processed unigrams: {len(unigrams)}")
    print(f"Processed bigrams: {len(bigrams)}")
    print(f"Processed trigrams: {len(trigrams)}")

if __name__ == "__main__":
    input_file = "data/processed/augmented_telugu_corpus.txt"
    output_directory = "data/processed"
    process_corpus(input_file, output_directory)
