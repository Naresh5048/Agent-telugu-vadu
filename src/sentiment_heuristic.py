from indicnlp.tokenize import indic_tokenize

class TeluguHeuristicSentiment:
    def __init__(self):
        self.positive_words = ['మంచి', 'బాగుంది', 'సంతోషం', 'విజయం', 'అద్భుతం', 'లాభం', 'గొప్ప', 'బలం', 'మధురమైన']
        self.negative_words = ['చెడు', 'నష్టం', 'ఓటమి', 'చనిపోయారు', 'విచారం', 'సమస్య', 'అరాచక', 'వద్దు', 'లేదు']

    def analyze(self, sentence):
        tokens = indic_tokenize.trivial_tokenize(sentence, lang='te')
        pos_count = sum(1 for t in tokens if any(pw in t for pw in self.positive_words))
        neg_count = sum(1 for t in tokens if any(nw in t for nw in self.negative_words))
        
        if pos_count > neg_count:
            return 'POSITIVE'
        elif neg_count > pos_count:
            return 'NEGATIVE'
        else:
            return 'NEUTRAL'

if __name__ == "__main__":
    sentiment = TeluguHeuristicSentiment()
    samples = [
        "ఈ సినిమా చాలా బాగుంది మరియు అద్భుతంగా ఉంది.",
        "ప్రస్తుత పరిస్థితులు దేశానికి ఎంతో నష్టాన్ని కలిగిస్తున్నాయి."
    ]
    
    output_path = "data/processed/sentiment_sample_output.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        for s in samples:
            label = sentiment.analyze(s)
            f.write(f"Sentence: {s}\nSentiment: {label}\n\n")
    print(f"Sentiment results saved to {output_path}")
