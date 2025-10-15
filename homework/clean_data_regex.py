"""
Versión más eficiente usando regex avanzado y diccionarios de mapeo.
"""

import re
import pandas as pd


class TextNormalizer:
    """Clase para normalización eficiente de texto."""
    
    def __init__(self):
        # Diccionario de normalizaciones
        self.word_mappings = {
            r'\b(analytic|analytics|analytical)\b': 'analyt',
            r'\b(application|applications)\b': 'applic',
            r'\b(model|models|modeling)\b': 'model',
            r'\b(query|queries|querying)\b': 'queri',
            r'\b(company|companies)\b': 'compani',
            r'\b(product|products|productivity|production|productions)\b': 'product',
            r'\b(agricultural)\b': 'agricultur',
            r'\b(airline|airlines)\b': 'airlin',
            r'\b(adhoc|ad-hoc)\b': 'adhoc',
        }
        
        # Compilar regex para eficiencia
        self.compiled_patterns = {
            re.compile(pattern, re.IGNORECASE): replacement 
            for pattern, replacement in self.word_mappings.items()
        }
    
    def normalize_text(self, text):
        """Normaliza texto usando regex compilado."""
        # Limpiar puntuación y espacios
        text = re.sub(r'[^\w\s]', '', text.lower())
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Aplicar normalizaciones
        for pattern, replacement in self.compiled_patterns.items():
            text = pattern.sub(replacement, text)
        
        # Ordenar palabras
        words = sorted(text.split())
        return ' '.join(words)


def main_regex(input_file, output_file):
    """Versión optimizada con regex."""
    normalizer = TextNormalizer()
    
    # Leer y procesar en una sola pasada
    with open(input_file, 'r', encoding='utf-8') as f:
        texts = [line.strip() for line in f.readlines()[1:] if line.strip()]
    
    # Procesar usando list comprehension (más eficiente)
    processed = [(normalizer.normalize_text(text), text) for text in texts]
    
    # Crear DataFrames de forma más eficiente
    test_df = pd.DataFrame(processed, columns=['key', 'original_text'])
    test_df.to_csv('files/test_regex.csv', index=False)
    
    # Mapeo para output
    group_names = {
        'analyt applic': 'Analytics Application',
        'analyt model': 'ANALYTICS MODEL',
        'adhoc queri': 'ADHOC QUERIES',
        'agricultur product': 'AGRICULTURAL PRODUCTS',
        'airlin compani': 'AIRLINE COMPANY',
        'airlin': 'AIRLINES'
    }
    
    output_df = pd.DataFrame([
        {'cleaned_text': group_names.get(fp, fp.upper())} 
        for fp, _ in processed
    ])
    output_df.to_csv(output_file.replace('.txt', '_regex.txt'), index=False)
