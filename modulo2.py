import os
import re
import json
import google.generativeai as genai
from dotenv import load_dotenv

MI_API_KEY = ""
#load_dotenv(override=True)
#genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
genai.configure(api_key=MI_API_KEY)
# Inicializamos el modelo con el prefijo correcto para el servicio de Google
model = genai.GenerativeModel(
    model_name='models/gemini-1.5-flash',
    generation_config={"response_mime_type": "application/json"}
)

# 1. ESTRUCTURA DE DATOS (Correos simulados) [cite: 28]
correos_simulados = [
    {"id": 1, "remitente": "banco@seguro.com", "cuerpo": "Estimado cliente, detectamos actividad inusual el 15/05/2026 en su cuenta de Microsoft. Ingrese aquí."},
    {"id": 2, "remitente": "profemila@ctp.com", "cuerpo": "Hola Keisy, recuerda entregar el reporte de IA el próximo viernes. Saludos de la organización."},
]

# 2. LÓGICA DE CLASIFICACIÓN Y NER
def clasificar_y_extraer_entidades(lista_correos):
    # Convertimos la lista de correos de Python a una cadena de texto legible para el prompt
    correos_texto = json.dumps(lista_correos, indent=2, ensure_ascii=False)
    
    prompt = f"""
Asume el rol de: Un sistema experto en Seguridad de la Información y Procesamiento de Lenguaje Natural.

Contexto del Proyecto:
Estoy desarrollando el "Módulo 2: Clasificación y Extracción (NER)" de una guía de laboratorio. Necesito automatizar la organización y auditoría de múltiples mensajes de correo electrónico simulados.

Tu Tarea:
Analiza de forma automatizada la lista de correos electrónicos que te proporcionaré al final. Para cada correo, debes aplicar dos técnicas en paralelo:
1. Clasificación Zero-shot: Determina si el correo es "Spam" o "Legítimo" (Filtro de Spam). Además, agrúpalo en una de las siguientes categorías: "Trabajo", "Educación", "Comercial" o "Personal"[cite: 1].
2. Reconocimiento de Entidades Nombradas (NER): Identifica y extrae del texto todas las entidades de tipo FECHAS, ORGANIZACIONES y NOMBRES PROPIOS presentes[cite: 1].

Restricciones de Formato:
Debes devolver ÚNICAMENTE un objeto JSON válido, sin textos introductorios, explicaciones ni bloques de código de Markdown. La estructura debe mapear cada correo por su ID de la siguiente forma exacta:

{{
  "correos_procesados": [
    {{
      "id": 1,
      "filtro_spam": "Spam o Legítimo",
      "categoria": "Trabajo, Educación, Comercial o Personal",
      "entidades_nombradas": {{
        "fechas": ["fecha1", "fecha2"],
        "organizaciones": ["organización1", "organización2"],
        "nombres_propios": ["nombre1", "nombre2"]
      }}
    }}
  ]
}}

Lista de Correos a Analizar:
{correos_texto}
"""
    # Enviar el prompt al modelo
    response = model.generate_content(prompt)
    
    # Limpieza de seguridad por si el modelo agrega marcas de Markdown
    texto_limpio = response.text.strip().replace("```json", "").replace(" ", " ")
    
    return json.loads(texto_limpio)

if __name__ == "__main__":
    print("---  Iniciando Módulo 2: Clasificación y NER con Gemini ---")
    
    try:
        # 1. Llamamos a la función pasándole nuestra lista de correos simulados
        resultados = clasificar_y_extraer_entidades(correos_simulados)
        
        # 2. Imprimimos el resultado con sangría (indent=4) para que se lea perfecto
        print("\n📊 Resultados del Análisis Semántico:")
        print(json.dumps(resultados, indent=4, ensure_ascii=False))
        
        # 3. Pequeña validación local por consola para verificar el procesamiento
        print("\n✔ ¡Procesamiento completado con éxito!")
        for correo in resultados.get("correos_procesados", []):
            print(f"  • Correo ID {correo['id']}: Clasificado como [{correo['categoria']}] | Filtro: {correo['filtro_spam']}")
            
    except json.JSONDecodeError:
        print("\n❌ Error: La respuesta del modelo no se pudo transformar a JSON válido.")
    except Exception as e:
        print(f"\n❌ Ocurrió un error inesperado: {e}")