"""
Versión más concisa usando programación funcional.
"""

import re
import pandas as pd
from functools import reduce


# Configuración como constantes
WORD_NORMALIZATIONS = {
    'analytical': 'analyt', 'analytics': 'analyt', 'analytic': 'analyt',
    'applications': 'applic', 'application': 'applic',
    'models': 'model', 'modeling': 'model',
    'queries': 'queri', 'query': 'queri', 'querying': 'queri',
    'companies': 'compani', 'company': 'compani',
    'products': 'product', 'productivity': 'product', 
    'production': 'product', 'productions': 'product',
    'agricultural': 'agricultur',
    'airlines': 'airlin', 'airline': 'airlin',
    'adhoc': 'adhoc', 'ad-hoc': 'adhoc'
}

GROUP_NAMES = {
    'analyt applic': 'Analytics Application',
    'analyt model': 'ANALYTICS MODEL',
    'adhoc queri': 'ADHOC QUERIES',
    'agricultur product': 'AGRICULTURAL PRODUCTS',
    'airlin compani': 'AIRLINE COMPANY',
    'airlin': 'AIRLINES'
}


def normalize_word(word):
    """Normaliza una palabra individual."""
    return WORD_NORMALIZATIONS.get(word.lower(), word.lower())


def create_fingerprint_functional(text):
    """Crea fingerprint usando enfoque funcional."""
    # Pipeline de transformaciones
    pipeline = [
        lambda t: re.sub(r'[^\w\s]', '', t.lower()),  # Limpiar
        lambda t: re.sub(r'\s+', ' ', t).strip(),     # Espacios
        lambda t: t.split(),                          # Tokenizar
        lambda words: map(normalize_word, words),     # Normalizar
        lambda words: sorted(words),                  # Ordenar
        lambda words: ' '.join(words)                 # Unir
    ]
    
    return reduce(lambda data, func: func(data), pipeline, text)


def main_functional(input_file, output_file):
    """Versión funcional concisa."""
    # Leer datos
    df_input = pd.read_csv(input_file)
    texts = df_input['raw_text'].tolist()
    
    # Procesar usando map
    fingerprints = list(map(create_fingerprint_functional, texts))
    
    # Crear DataFrames directamente
    test_df = pd.DataFrame({
        'key': fingerprints,
        'original_text': texts
    })
    test_df.to_csv('files/test_functional.csv', index=False)
    
    output_df = pd.DataFrame({
        'cleaned_text': [GROUP_NAMES.get(fp, fp.upper()) for fp in fingerprints]
    })
    output_df.to_csv(output_file.replace('.txt', '_functional.txt'), index=False)


# Versión ultra-concisa (una línea para el fingerprint)
def fingerprint_oneliner(text):
    """Fingerprint en una sola línea."""
    return ' '.join(sorted([WORD_NORMALIZATIONS.get(w.lower(), w.lower()) 
                           for w in re.sub(r'[^\w\s]', '', text.lower()).split()]))
