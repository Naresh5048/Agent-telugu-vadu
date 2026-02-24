import requests
from bs4 import BeautifulSoup
import re
import os
import time

def is_telugu_sentence(text):
    # Check if the sentence has a significant amount of Telugu characters
    telugu_chars = re.findall(r'[\u0C00-\u0C7F]', text)
    if not telugu_chars:
        return False
    # Heuristic: at least 30% of characters should be Telugu for it to be a valid Telugu sentence
    # or it should be mostly Telugu with some punctuation/numbers
    return len(telugu_chars) / len(text) > 0.3 if len(text) > 0 else False

def get_telugu_text(url):
    try:
        headers = {
            'User-Agent': 'TeluguCorpusBot/1.0 (Contact: your-email@example.com)'
        }
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return []
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Target the main content area
        content = soup.find('div', class_='mw-parser-output')
        if not content:
            # Fallback to all paragraphs if container not found
            paragraphs = soup.find_all('p')
        else:
            paragraphs = content.find_all('p')
        
        sentences = []
        for p in paragraphs:
            # Remove citations [1], [2] etc.
            for sup in p.find_all('sup'):
                sup.decompose()
                
            text = p.get_text().strip()
            # Split into sentences using common Telugu and global punctuation
            # Using a more robust splitting regex
            split_text = re.split(r'[.!?|।॥]', text)
            for s in split_text:
                s = s.strip()
                if len(s) > 15 and is_telugu_sentence(s):
                    # Clean remaining clutter
                    s = re.sub(r'\[\d+\]', '', s)
                    s = re.sub(r'\s+', ' ', s)
                    # Remove trailing/leading punctuation
                    s = s.strip('.,! ')
                    sentences.append(s)
        return sentences
    except Exception:
        # Avoid printing Telugu to a potentially non-UTF-8 Windows terminal
        return []

def crawl_wikipedia(seed_urls, max_pages=10):
    visited = set()
    queue = list(seed_urls)
    all_sentences = []
    
    pages_crawled = 0
    while queue and pages_crawled < max_pages:
        url = queue.pop(0)
        if url in visited:
            continue
            
        sentences = get_telugu_text(url)
        all_sentences.extend(sentences)
        visited.add(url)
        pages_crawled += 1
        
        # Find more Telugu Wikipedia links
        try:
            headers = {
                'User-Agent': 'TeluguCorpusBot/1.0 (Contact: your-email@example.com)'
            }
            response = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            for link in soup.find_all('a', href=True):
                href = link['href']
                if href.startswith('/wiki/') and ':' not in href: # Avoid special pages
                    full_url = "https://te.wikipedia.org" + href
                    if full_url not in visited:
                        queue.append(full_url)
        except:
            pass
            
        time.sleep(1) # Be polite
        
    return all_sentences

if __name__ == "__main__":
    seeds = [
        "https://te.wikipedia.org/wiki/%E0%B0%AE%E0%B1%8A%E0%B0%A6%E0%B0%9F%E0%B0%BF_%E0%B0%AA%E0%B1%87%E0%B0%9C%E0%B1%80", # Main page
        "https://te.wikipedia.org/wiki/%E0%B0%A4%E0%B1%86%E0%B0%B2%E0%B1%81%E0%B0%97%E0%B1%81_%E0%B0%AD%E0%B0%BE%E0%B0%B7", # Telugu Language
        "https://te.wikipedia.org/wiki/%E0%B0%AD%E0%B0%BE%E0%B0%Bర%E0%B0%A4_%E0%B0%A6%E0%B1%87%E0%B0%B6%E0%B0%82" # India (encoding might be mixed, but requests handles it)
    ]
    
    # Sanitize seeds
    clean_seeds = []
    for s in seeds:
        if s.startswith("https://te.wikipedia.org/wiki/"):
            # Ensure the tail is correctly handled
            clean_seeds.append(s)
            
    extracted_sentences = crawl_wikipedia(clean_seeds, max_pages=10)
    
    output_dir = "data/raw"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    output_path = os.path.join(output_dir, "wiki_telugu_sentences.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        for s in extracted_sentences:
            f.write(s + '\n')
            
    # Use a safe print for the summary
    print(f"Extracted {len(extracted_sentences)} Telugu sentences.")
