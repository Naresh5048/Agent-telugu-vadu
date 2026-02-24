import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from apps.rag_system import TeluguRAG
from sentence_embeddings import TeluguSentenceEmbedder

class TeluguChatbot:
    def __init__(self, corpus_path, embeddings_path, model_path):
        self.embedder = TeluguSentenceEmbedder(model_path)
        self.rag = TeluguRAG(corpus_path, embeddings_path, self.embedder)

    def respond(self, message):
        # Basic intent-like responses or retrieval
        if any(greet in message for greet in ['నమస్కారం', 'హలో', 'బాగున్నారా']):
            return "నమస్కారం! నేను తెలుగు ఎన్.ఎల్.పి బాట్. మీకు ఎలా సహాయం చేయగలను?"
        
        # Retrieval-based intelligent response
        results = self.rag.retrieve(message, top_k=1)
        if results and results[0]['score'] > 0.7:
            return f"ఇక్కడ ఒక సమాచారం ఉంది: {results[0]['sentence']}"
        else:
            return "క్షమించండి, ఆ విషయం గురించి నాకు పూర్తి సమాచారం లేదు. కానీ నేను నిరంతరం నేర్చుకుంటున్నాను."

if __name__ == "__main__":
    model_file = "data/processed/telugu_word2vec.model"
    corpus_file = "data/processed/augmented_telugu_corpus.txt"
    embeddings_file = "data/processed/telugu_sentence_embeddings.npy"
    
    if os.path.exists(model_file):
        bot = TeluguChatbot(corpus_file, embeddings_file, model_file)
        
        query = "తెలుగు భాష గురించి చెప్పండి"
        response = bot.respond(query)
        
        output_path = "data/processed/chatbot_sample_output.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"User: {query}\n")
            f.write(f"Bot: {response}\n")
        print(f"Chatbot results saved to {output_path}")
