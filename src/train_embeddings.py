from gensim.models import Word2Vec
import os
import re
from indicnlp.tokenize import indic_tokenize

def get_sentences(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        # Skip header
        next(f)
        for line in f:
            line = line.strip()
            if not line or line == "Sentence":
                continue
            # Simple tokenization for Word2Vec training
            tokens = indic_tokenize.trivial_tokenize(line, lang='te')
            # Keep only Telugu tokens for embeddings
            tokens = [t for t in tokens if re.search(r'[\u0C00-\u0C7F]', t)]
            if tokens:
                yield tokens

def train_embeddings(input_path, output_path):
    print("Loading sentences...")
    sentences = list(get_sentences(input_path))
    
    print(f"Training Word2Vec model on {len(sentences)} sentences...")
    model = Word2Vec(sentences, vector_size=100, window=5, min_count=2, workers=4)
    
    # Save the model
    model.save(output_path)
    print(f"Model saved to {output_path}")
    
    # Test some similarities
    test_words = ['తెలుగు', 'భాష', 'సినిమా', 'భారత']
    for word in test_words:
        if word in model.wv:
            print(f"Words similar to '{word}':")
            print(model.wv.most_similar(word, topn=5))

if __name__ == "__main__":
    input_file = "data/processed/augmented_telugu_corpus.txt"
    output_model = "data/processed/telugu_word2vec.model"
    train_embeddings(input_file, output_model)
