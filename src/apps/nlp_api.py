from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Tuple
import sys
import os

# Add src to path to import heuristic models
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from pos_tagger_heuristic import TeluguHeuristicPOSTagger
from ner_heuristic import TeluguHeuristicNER
from sentiment_heuristic import TeluguHeuristicSentiment

app = FastAPI(title="Telugu NLP API", description="API for POS Tagging, NER, and Sentiment Analysis in Telugu.")

# Initialize models
# Note: Assuming stop_words_te.txt is in data/processed relative to workspace root
STOP_WORDS_PATH = os.path.join(os.path.dirname(__file__), '../../data/processed/stop_words_te.txt')
pos_tagger = TeluguHeuristicPOSTagger(STOP_WORDS_PATH)
ner_tagger = TeluguHeuristicNER()
sentiment_analyzer = TeluguHeuristicSentiment()

class TextInput(BaseModel):
    text: str

class TagResult(BaseModel):
    token: str
    tag: str

class NERResult(BaseModel):
    entity: str
    label: str

class NLPResponse(BaseModel):
    text: str
    sentiment: str
    pos_tags: List[TagResult]
    entities: List[NERResult]

@app.get("/")
def read_root():
    return {"message": "Welcome to the Telugu NLP API"}

@app.post("/analyze", response_model=NLPResponse)
def analyze_text(input_data: TextInput):
    if not input_data.text:
        raise HTTPException(status_code=400, detail="Text input is required")
    
    pos_results = pos_tagger.tag(input_data.text)
    ner_results = ner_tagger.extract_entities(input_data.text)
    sentiment_result = sentiment_analyzer.analyze(input_data.text)
    
    return NLPResponse(
        text=input_data.text,
        sentiment=sentiment_result,
        pos_tags=[TagResult(token=t, tag=g) for t, g in pos_results],
        entities=[NERResult(entity=e, label=l) for e, l in ner_results]
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
