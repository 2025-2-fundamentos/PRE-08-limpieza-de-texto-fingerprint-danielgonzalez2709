"""
Versión usando algoritmos de similitud para agrupación automática.
"""

import re
import pandas as pd
from difflib import SequenceMatcher


def similarity(a, b):
    """Calcula similitud entre dos strings."""
    return SequenceMatcher(None, a, b).ratio()


def clean_for_similarity(text):
    """Limpia texto para comparación de similitud."""
    # Normalizar a minúsculas y eliminar puntuación
    text = re.sub(r'[^\w\s]', '', text.lower())
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Normalizar plurales básicos
    words = []
    for word in text.split():
        if word.endswith('s') and len(word) > 3:
            words.append(word[:-1])  # Remover 's' final
        else:
            words.append(word)
    
    return ' '.join(sorted(words))


def group_by_similarity(texts, threshold=0.8):
    """Agrupa textos por similitud automáticamente."""
    groups = []
    processed = []
    
    for text in texts:
        cleaned = clean_for_similarity(text)
        
        # Buscar grupo similar existente
        found_group = False
        for i, (group_key, group_texts) in enumerate(groups):
            if similarity(cleaned, group_key) >= threshold:
                groups[i][1].append(text)
                processed.append((group_key, text))
                found_group = True
                break
        
        # Si no encuentra grupo similar, crear nuevo
        if not found_group:
            groups.append((cleaned, [text]))
            processed.append((cleaned, text))
    
    return processed


def main_similarity(input_file, output_file):
    """Versión usando similitud automática."""
    with open(input_file, 'r', encoding='utf-8') as f:
        texts = [line.strip() for line in f.readlines()[1:] if line.strip()]
    
    # Agrupar por similitud
    processed = group_by_similarity(texts)
    
    # Crear archivos
    test_df = pd.DataFrame(processed, columns=['key', 'original_text'])
    test_df.to_csv('files/test_similarity.csv', index=False)
    
    # Para output, usar los mismos mapeos
    group_names = {
        'analyt applic': 'Analytics Application',
        'analyt model': 'ANALYTICS MODEL',
        'adhoc queri': 'ADHOC QUERIES',
        'agricultur product': 'AGRICULTURAL PRODUCTS',
        'airlin compani': 'AIRLINE COMPANY',
        'airlin': 'AIRLINES'
    }
    
    output_df = pd.DataFrame([
        {'cleaned_text': group_names.get(fp, fp.title())} 
        for fp, _ in processed
    ])
    output_df.to_csv(output_file.replace('.txt', '_similarity.txt'), index=False)
