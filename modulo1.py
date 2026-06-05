# 1. IMPORTACIONES
import os
import json
import spacy
import google.generativeai as genai
from dotenv import load_dotenv

# 2. CONFIGURACIÓN DE ENTORNO Y API
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash', generation_config={"response_mime_type": "application/json"})

# 3. PROCESAMIENTO LOCAL (PLN Tradicional)
def preprocesar_texto_local(ruta_archivo):
    # Cargar el modelo en español de SpaCy
    nlp = spacy.load("es_core_news_sm")
    
    # Leer el archivo de texto local [cite: 19]
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        texto = f.read()
    
    doc = nlp(texto)
    
    # Tokenizar, quitar stop words y lematizar [cite: 20]
    palabras_limpias = []
    for token in doc:
        if not token.is_stop and not token.is_punct and not token.is_space:
            palabras_limpias.append(token.lemma_) # Guardamos el lema (raíz) [cite: 20]
            
    return " ".join(palabras_limpias)

# 4. INTEGRACIÓN CON LA API (LLM)
def obtener_sinonimos_antonimos(texto_lematizado):
    prompt = f"""
Asume el rol de: Un experto en Procesamiento de Lenguaje Natural (PLN) y Extracción de Información.

Contexto del Proyecto:
Estoy desarrollando el "Módulo 1: Preprocesamiento Híbrido" de una guía de laboratorio[cite: 16]. Localmente en Python, ya he tomado un texto original y apliqué técnicas de PLN tradicional (Tokenización, eliminación de palabras de parada/stop words en español y lematización/derivación regresiva)[cite: 20]. El resultado es una lista o cadena de términos clave simplificados.

Tu Tarea:
Analiza el texto preprocesado que te proporcionaré al final. Debes identificar y seleccionar las palabras clave más significativas conceptualmente dentro de ese grupo[cite: 21]. Para cada palabra clave seleccionada, debes generar sus sinónimos y antónimos considerando el contexto semántico implícito del texto original[cite: 21].

Restricciones de Formato:
Debes devolver ÚNICAMENTE un objeto JSON válido, sin bloques de texto explicativo introductorio ni conclusiones. La estructura debe ser exactamente la siguiente:

{{
  "palabras_clave": [
    {{
      "palabra": "término_seleccionado",
      "contexto_asumido": "breve explicación del sentido de la palabra en el texto",
      "sinonimos": ["sinónimo1", "sinónimo2"],
      "antonimos": ["antónimo1", "antónimo2"]
    }}
  ]
}}

Texto Preprocesado a Analizar:
{texto_lematizado}
"""
    # Enviar el prompt limpio al modelo de Google
    response = model.generate_content(prompt)
    
    # Convertir la respuesta de texto (JSON string) a un diccionario de Python
    return json.loads(response.text)

# 5. FLUJO PRINCIPAL (Ejecución)
if __name__ == "__main__":
    # texto_limpio = preprocesar_texto_local("mi_texto.txt")
    # resultado_json = obtener_sinonimos_antonimos(texto_limpio)
    # print(json.dumps(resultado_json, indent=4, ensure_ascii=False))
    pass