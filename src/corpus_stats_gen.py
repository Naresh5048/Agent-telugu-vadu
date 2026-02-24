import os
import pandas as pd

def get_file_stats(file_path):
    if not os.path.exists(file_path):
        return None
    stats = os.stat(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return {
        "path": file_path,
        "size_kb": round(stats.st_size / 1024, 2),
        "lines": len(lines)
    }

def generate_dashboard_data():
    files = [
        "data/processed/augmented_telugu_corpus.txt",
        "data/processed/unigrams.txt",
        "data/processed/bigrams.txt",
        "data/processed/trigrams.txt",
        "data/processed/stop_words_te.txt"
    ]
    
    dashboard_stats = []
    for f in files:
        stat = get_file_stats(f)
        if stat:
            dashboard_stats.append(stat)
            
    df = pd.DataFrame(dashboard_stats)
    output_path = "data/processed/corpus_stats_dashboard.csv"
    df.to_csv(output_path, index=False)
    print(f"Dashboard statistics saved to {output_path}")

if __name__ == "__main__":
    generate_dashboard_data()
