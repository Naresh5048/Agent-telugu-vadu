import pandas as pd
import os

class TeluguTransliterationTool:
    def __init__(self, mapping_path):
        self.mapping = {}
        if os.path.exists(mapping_path):
            df = pd.read_csv(mapping_path)
            # Create a dict from CSV
            for _, row in df.iterrows():
                self.mapping[str(row['English']).lower()] = str(row['Telugu'])
                
    def transliterate(self, text):
        words = text.lower().split()
        result = []
        for word in words:
            # Check for direct match
            if word in self.mapping:
                result.append(self.mapping[word])
            else:
                # If not found, keep as is (or use a better phonetic engine in future)
                result.append(word)
        return " ".join(result)

if __name__ == "__main__":
    mapping_file = "data/processed/transliteration_pairs.csv"
    tool = TeluguTransliterationTool(mapping_file)
    sample = "hyderabad is in india"
    print(f"Original: {sample}")
    print(f"Transliterated: {tool.transliterate(sample)}")
