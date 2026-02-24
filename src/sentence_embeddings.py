import numpy as np
from gensim.models import Word2Vec
from indicnlp.tokenize import indic_tokenize
import re
import os

class TeluguSentenceEmbedder:
    def __init__(self, model_path):
        self.model = Word2Vec.load(model_path)
        self.vector_size = self.model.vector_size

    def get_sentence_embedding(self, sentence):
        tokens = indic_tokenize.trivial_tokenize(sentence, lang='te')
        tokens = [t for t in tokens if re.search(r'[\u0C00-\u0C7F]', t)]
        
        vectors = []
        for token in tokens:
            if token in self.model.wv:
                vectors.append(self.model.wv[token])
        
        if not vectors:
            return np.zeros(self.vector_size)
            
        # Average of word vectors
        return np.mean(vectors, axis=0)

def process_corpus_embeddings(input_path, model_path, output_path):
    embedder = TeluguSentenceEmbedder(model_path)
    embeddings = []
    
    print(f"Generating embeddings for {input_path}...")
    with open(input_path, 'r', encoding='utf-8') as f:
        # Skip header
        next(f)
        for line in f:
            sentence = line.strip()
            if not sentence or sentence == "Sentence":
                continue
            emb = embedder.get_sentence_embedding(sentence)
            embeddings.append(emb)
    
    embeddings_array = np.array(embeddings)
    np.save(output_path, embeddings_array)
    print(f"Saved {len(embeddings)} embeddings to {output_path}")

if __name__ == "__main__":
    model_file = "data/processed/telugu_word2vec.model"
    input_file = "data/processed/augmented_telugu_corpus.txt"
    output_file = "data/processed/telugu_sentence_embeddings.npy"
    
    if os.path.exists(model_file):
        process_corpus_embeddings(input_file, model_file, output_file)
    else:
        print(f"Error: Word2Vec model not found at {model_file}")
