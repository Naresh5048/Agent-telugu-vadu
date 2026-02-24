import re
from indicnlp.tokenize import indic_tokenize

class TeluguHeuristicNER:
    def __init__(self):
        # Common entity prefixes and markers
        self.person_markers = ['శ్రీ', 'గారు', 'కిరణ్', 'మోదీ', 'కోహ్లీ', 'రామ', 'కృష్ణ', 'భగత్']
        self.loc_markers = ['హైదరాబాద్', 'విదేశీ', 'భారత', 'వారణాసి', 'శ్రీశైలం', 'తిరుమల']
        self.org_markers = ['సంస్థ', 'మంత్రి', 'ప్రభుత్వం', 'గూగుల్', 'టాటా', 'ఓలా']

    def extract_entities(self, sentence):
        tokens = indic_tokenize.trivial_tokenize(sentence, lang='te')
        entities = []
        
        for token in tokens:
            if any(marker in token for marker in self.loc_markers):
                entities.append((token, 'LOCATION'))
            elif any(marker in token for marker in self.person_markers):
                entities.append((token, 'PERSON'))
            elif any(marker in token for marker in self.org_markers):
                entities.append((token, 'ORGANIZATION'))
        
        return entities

if __name__ == "__main__":
    ner = TeluguHeuristicNER()
    sample = "హైదరాబాద్‌లో మోదీ గారు టాటా సంస్థ ప్రతినిధిని కలిశారు."
    results = ner.extract_entities(sample)
    
    output_path = "data/processed/ner_sample_output.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"Sample Sentence: {sample}\n")
        f.write("Extracted Entities:\n")
        for ent, label in results:
            f.write(f"{ent}\t{label}\n")
    print(f"NER results saved to {output_path}")
