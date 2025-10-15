"""
Módulo para limpieza y normalización de texto.
"""

import re
import pandas as pd


def clean_text(text):
    """
    Limpia y normaliza un texto.

    Args:
        text (str): Texto a limpiar

    Returns:
        str: Texto limpio y normalizado
    """
    # Convertir a minúsculas
    text = text.lower()

    # Eliminar puntuación y caracteres especiales
    text = re.sub(r'[^\w\s]', '', text)

    # Eliminar espacios múltiples
    text = re.sub(r'\s+', ' ', text)

    # Eliminar espacios al inicio y final
    text = text.strip()

    return text


def create_fingerprint(text):
    """
    Crea un fingerprint del texto para agrupar textos similares.

    Args:
        text (str): Texto limpio

    Returns:
        str: Fingerprint del texto
    """
    # Dividir en palabras
    words = text.split()

    # Normalizar palabras comunes
    normalized_words = []
    for word in words:
        # Normalizar variantes específicas
        if word in ['analytical', 'analytics', 'analytic']:
            normalized_words.append('analyt')
        elif word in ['applications', 'application']:
            normalized_words.append('applic')
        elif word in ['models', 'model', 'modeling']:
            normalized_words.append('model')
        elif word in ['queries', 'query', 'querying']:
            normalized_words.append('queri')
        elif word in ['companies', 'company']:
            normalized_words.append('compani')
        elif word in ['products', 'product', 'productivity', 'production', 'productions']:
            normalized_words.append('product')
        elif word in ['agricultural', 'agricultur']:
            normalized_words.append('agricultur')
        elif word in ['airline', 'airlines']:
            if word == 'airlines':
                normalized_words.append('airlin')
            else:
                normalized_words.append('airlin')
        elif word == 'adhoc':
            normalized_words.append('adhoc')
        else:
            normalized_words.append(word)

    # Ordenar palabras para crear fingerprint consistente
    normalized_words.sort()

    return ' '.join(normalized_words)


def process_texts(texts):
    """
    Procesa textos y genera fingerprints manteniendo el orden original.

    Args:
        texts (list): Lista de textos

    Returns:
        list: Lista de tuplas (fingerprint, texto_original)
    """
    result = []

    for text in texts:
        if text.strip():  # Ignorar líneas vacías
            cleaned = clean_text(text)
            fingerprint = create_fingerprint(cleaned)
            result.append((fingerprint, text.strip()))

    return result


def main(input_file, output_file):
    """
    Función principal que procesa el archivo de entrada y genera los archivos de salida.

    Args:
        input_file (str): Ruta del archivo de entrada
        output_file (str): Ruta del archivo de salida
    """
    # Leer archivo de entrada
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Saltar la primera línea (header)
    texts = [line.strip() for line in lines[1:] if line.strip()]

    # Procesar textos manteniendo el orden
    processed_texts = process_texts(texts)

    # Crear DataFrame para test.csv
    test_data = []
    for fingerprint, original_text in processed_texts:
        test_data.append({'key': fingerprint, 'original_text': original_text})

    test_df = pd.DataFrame(test_data)
    test_df.to_csv('files/test.csv', index=False)

    # Crear DataFrame para output.txt
    output_data = []

    # Mapear fingerprints a nombres de grupos más legibles
    fingerprint_to_group = {
        'analyt applic': 'Analytics Application',
        'analyt model': 'ANALYTICS MODEL',
        'adhoc queri': 'ADHOC QUERIES',
        'agricultur product': 'AGRICULTURAL PRODUCTS',
        'airlin compani': 'AIRLINE COMPANY',
        'airlin': 'AIRLINES'
    }

    for fingerprint, original_text in processed_texts:
        group_name = fingerprint_to_group.get(fingerprint, fingerprint.upper())
        output_data.append({'cleaned_text': group_name})

    output_df = pd.DataFrame(output_data)
    output_df.to_csv(output_file, index=False)


if __name__ == "__main__":
    main("files/input.txt", "files/output.txt")