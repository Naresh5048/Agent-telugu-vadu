import numpy as np
import os

class TeluguRAG:
    def __init__(self, corpus_path, embeddings_path, embedder):
        self.sentences = []
        if os.path.exists(corpus_path):
            with open(corpus_path, 'r', encoding='utf-8') as f:
                # Skip header
                next(f)
                self.sentences = [line.strip() for line in f if line.strip()]
        
        self.embeddings = None
        if os.path.exists(embeddings_path):
            self.embeddings = np.load(embeddings_path)
            
        self.embedder = embedder

    def retrieve(self, query, top_k=3):
        if not self.sentences or self.embeddings is None:
            return []
            
        query_embedding = self.embedder.get_sentence_embedding(query)
        
        # Calculate cosine similarity manually
        # query_embedding: (D,), self.embeddings: (N, D)
        norm_q = np.linalg.norm(query_embedding)
        norm_e = np.linalg.norm(self.embeddings, axis=1)
        
        if norm_q == 0:
            return []
            
        similarities = np.dot(self.embeddings, query_embedding) / (norm_e * norm_q + 1e-9)
        
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            results.append({
                "sentence": self.sentences[idx],
                "score": float(similarities[idx])
            })
        return results

if __name__ == "__main__":
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
    from sentence_embeddings import TeluguSentenceEmbedder
    
    model_file = "data/processed/telugu_word2vec.model"
    corpus_file = "data/processed/augmented_telugu_corpus.txt"
    embeddings_file = "data/processed/telugu_sentence_embeddings.npy"
    
    if os.path.exists(model_file):
        embedder = TeluguSentenceEmbedder(model_file)
        rag = TeluguRAG(corpus_file, embeddings_file, embedder)
        
        query = "తెలుగు భాష ప్రాముఖ్యత"
        results = rag.retrieve(query)
        
        output_path = "data/processed/rag_sample_output.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"Query: {query}\n")
            f.write("Retrieved Sentences:\n")
            for res in results:
                f.write(f"{res['sentence']} (Score: {res['score']:.4f})\n")
        print(f"RAG results saved to {output_path}")
