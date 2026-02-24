import os

def merge_corpora(files, output_path):
    unique_sentences = set()
    total_processed = 0
    
    for file_path in files:
        if not os.path.exists(file_path):
            print(f"Warning: {file_path} not found.")
            continue
            
        print(f"Processing {file_path}...")
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            # Handle headers for files that have them
            start_idx = 0
            if lines and ("Sentence" in lines[0] or "Word" in lines[0]):
                start_idx = 1
                
            for line in lines[start_idx:]:
                # Split by tab for files with frequencies
                sentence = line.split('\t')[0].strip()
                if sentence:
                    unique_sentences.add(sentence)
                    total_processed += 1
                    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("Sentence\n")
        for sentence in sorted(list(unique_sentences)):
            f.write(sentence + '\n')
            
    print(f"Total lines processed: {total_processed}")
    print(f"Unique sentences saved: {len(unique_sentences)} to {output_path}")

if __name__ == "__main__":
    files_to_merge = [
        "data/processed/telugu_sentences.txt",
        "data/raw/synthetic_telugu_sentences.txt"
    ]
    output = "data/processed/augmented_telugu_corpus.txt"
    merge_corpora(files_to_merge, output)
