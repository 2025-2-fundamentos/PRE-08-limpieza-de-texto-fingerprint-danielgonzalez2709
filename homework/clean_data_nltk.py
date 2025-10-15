"""
Versión más eficiente usando NLTK para stemming automático.
"""

import re
import pandas as pd
import nltk
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords

# Descargar recursos necesarios (solo la primera vez)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')


def create_fingerprint_nltk(text):
    """
    Crea fingerprint usando NLTK stemming.
    """
    # Limpiar texto
    text = re.sub(r'[^\w\s]', '', text.lower())
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Tokenizar
    words = text.split()
    
    # Stemming automático
    stemmer = PorterStemmer()
    stemmed_words = [stemmer.stem(word) for word in words]
    
    # Ordenar para consistencia
    stemmed_words.sort()
    
    return ' '.join(stemmed_words)


def main_nltk(input_file, output_file):
    """Versión usando NLTK."""
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    texts = [line.strip() for line in lines[1:] if line.strip()]
    
    # Procesar con NLTK
    processed = [(create_fingerprint_nltk(text), text) for text in texts]
    
    # Crear archivos de salida
    test_df = pd.DataFrame(processed, columns=['key', 'original_text'])
    test_df.to_csv('files/test_nltk.csv', index=False)
    
    # Mapeo para output
    fingerprint_map = {
        'analyt applic': 'Analytics Application',
        'analyt model': 'ANALYTICS MODEL',
        # ... resto del mapeo
    }
    
    output_data = [{'cleaned_text': fingerprint_map.get(fp, fp.upper())} 
                   for fp, _ in processed]
    output_df = pd.DataFrame(output_data)
    output_df.to_csv(output_file.replace('.txt', '_nltk.txt'), index=False)
