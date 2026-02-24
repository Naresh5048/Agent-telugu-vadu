import re
import os

def is_telugu(text):
    # Telugu Unicode range: 0C00–0C7F
    telugu_pattern = re.compile(r'[\u0C00-\u0C7F]+')
    return bool(telugu_pattern.search(text))

def clean_corpus(input_path, output_path):
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found.")
        return

    with open(input_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    cleaned_data = {}
    
    # Common boilerplate fragments to filter out
    boilerplate_fragments = [
        "గమనిక: ఈనాడు.నెట్‌లో కనిపించే వ్యాపార ప్రకటనలు",
        "పాఠకులు తగిన జాగ్రత్త వహించి",
        "ఈనాడు యాజమాన్యం బాధ్యత వహించదు",
        "ఈ విషయంలో ఉత్తర ప్రత్యుత్తరాలకి తావు లేదు"
    ]

    for line in lines[1:]: # Skip header
        parts = line.split('\t')
        if len(parts) < 2:
            continue
        
        sentence = parts[0].strip()
        try:
            freq = int(parts[1].strip())
        except ValueError:
            freq = 1
        
        # Skip if too short
        if len(sentence) < 5:
            continue
            
        # Skip if boilerplate
        if any(fragment in sentence for fragment in boilerplate_fragments):
            continue
            
        # Ensure it contains Telugu characters
        if not is_telugu(sentence):
            continue
            
        # Basic cleanup: remove extra whitespace
        sentence = re.sub(r'\s+', ' ', sentence)
        
        if sentence in cleaned_data:
            cleaned_data[sentence] += freq
        else:
            cleaned_data[sentence] = freq

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("Sentence\tFrequency\n")
        for sentence, freq in sorted(cleaned_data.items(), key=lambda x: x[1], reverse=True):
            f.write(f"{sentence}\t{freq}\n")
            
    print(f"Processed {len(lines)} lines.")
    print(f"Saved {len(cleaned_data)} unique cleaned sentences to {output_path}")

if __name__ == "__main__":
    raw_path = "data/raw/pure_telugu_sentences.txt"
    processed_path = "data/processed/telugu_sentences.txt"
    clean_corpus(raw_path, processed_path)
