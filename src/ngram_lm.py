import os
from collections import defaultdict, Counter

class TeluguTrigramLM:
    def __init__(self):
        self.trigrams = defaultdict(Counter)
        self.bigrams = Counter()
        self.unigrams = Counter()
        self.total_words = 0

    def train_from_file(self, file_path):
        print(f"Training Language Model from {file_path}...")
        with open(file_path, 'r', encoding='utf-8') as f:
            # Skip header
            next(f)
            for line in f:
                sentence = line.strip()
                if not sentence or sentence == "Sentence":
                    continue
                
                # Simple tokenization by space for LM
                tokens = ['<s>', '<s>'] + sentence.split() + ['</s>']
                
                for i in range(len(tokens) - 2):
                    w1, w2, w3 = tokens[i], tokens[i+1], tokens[i+2]
                    self.trigrams[(w1, w2)][w3] += 1
                    self.bigrams[(w1, w2)] += 1
                    self.unigrams[w1] += 1
                
                self.unigrams[tokens[-2]] += 1
                self.unigrams[tokens[-1]] += 1
                self.total_words += len(tokens) - 2

    def get_next_word_prob(self, w1, w2):
        if (w1, w2) in self.trigrams:
            total = self.bigrams[(w1, w2)]
            return {word: count/total for word, count in self.trigrams[(w1, w2)].items()}
        return {}

    def generate_sentence(self, max_len=20):
        sentence = ['<s>', '<s>']
        for _ in range(max_len):
            w1, w2 = sentence[-2], sentence[-1]
            next_words = self.trigrams[(w1, w2)]
            if not next_words:
                break
            
            # Pick most common next word
            next_word = next_words.most_common(1)[0][0]
            if next_word == '</s>':
                break
            sentence.append(next_word)
        
        return " ".join(sentence[2:])

if __name__ == "__main__":
    lm = TeluguTrigramLM()
    input_file = "data/processed/augmented_telugu_corpus.txt"
    lm.train_from_file(input_file)
    
    output_path = "data/processed/ngram_lm_sample_output.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("Sample Generated Sentence:\n")
        f.write(lm.generate_sentence() + "\n\n")
        
        # Test next word prediction
        context = ('తెలుగు', 'భాష')
        f.write(f"Predictions for {context}:\n")
        probs = lm.get_next_word_prob(context[0], context[1])
        for word, p in sorted(probs.items(), key=lambda x: x[1], reverse=True)[:5]:
            f.write(f"{word}: {p:.4f}\n")
            
    print(f"N-gram LM sample output saved to {output_path}")
