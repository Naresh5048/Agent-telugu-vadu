from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import re

class TeluguSummarizer:
    def summarize(self, text, num_sentences=2):
        # Split into sentences
        sentences = re.split(r'[.!?|]', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        
        if len(sentences) <= num_sentences:
            return " ".join(sentences)
            
        vectorizer = TfidfVectorizer()
        try:
            tfidf_matrix = vectorizer.fit_transform(sentences)
            # Sum TF-IDF scores for each sentence
            sentence_scores = np.array(tfidf_matrix.sum(axis=1)).flatten()
            
            # Get top indices
            top_indices = np.argsort(sentence_scores)[::-1][:num_sentences]
            # Keep original order
            top_indices.sort()
            
            summary = [sentences[i] for i in top_indices]
            return " | ".join(summary)
        except:
            # Fallback to first few sentences if TF-IDF fails (e.g. no valid tokens)
            return " | ".join(sentences[:num_sentences])

if __name__ == "__main__":
    summarizer = TeluguSummarizer()
    text = """తెలుగు భాష ఎంతో ప్రాచీనమైనది మరియు సుసంపన్నమైనది. ఇది ప్రపంచవ్యాప్తంగా లక్షలాది మంది ప్రజలచే మాట్లాడబడుతోంది. 
    సాంకేతిక రంగంలో కూడా తెలుగు భాషా వాడకం పెరుగుతోంది. ఇది మన సంస్కృతికి మరియు గుర్తింపుకు చిహ్నం. 
    మనం మన మాతృభాషను గౌరవించాలి మరియు దాన్ని భావి తరాలకు అందించాలి."""
    
    summary = summarizer.summarize(text)
    
    output_path = "data/processed/summary_sample_output.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"Summary: {summary}\n")
    print(f"Summary results saved to {output_path}")
