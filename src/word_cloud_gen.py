import pandas as pd
import os

def generate_word_cloud_data(unigrams_path, output_path, top_n=50):
    if not os.path.exists(unigrams_path):
        print(f"Error: {unigrams_path} not found.")
        return
        
    print(f"Reading unigrams from {unigrams_path}...")
    df = pd.read_csv(unigrams_path, sep='\t')
    
    # Filter out very short tokens if any remain (though they might be valid)
    # and take top N
    top_unigrams = df.head(top_n)
    
    # Save to JSON for easy front-end usage in the future (e.g. D3.js)
    # or just a text list for simple usage
    top_unigrams.to_json(output_path, orient='records', force_ascii=False)
    print(f"Word cloud data saved to {output_path}")

if __name__ == "__main__":
    input_file = "data/processed/unigrams.txt"
    output_file = "data/processed/word_cloud_data.json"
    generate_word_cloud_data(input_file, output_file)
