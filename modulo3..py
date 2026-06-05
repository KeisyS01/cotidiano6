import os
import google.generativeai as genai
import matplotlib.pyplot as plt
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

# 1. DATASET LINEAL TEMPORAL [cite: 40]
datos_opiniones = [
    {"fecha": "2026-06-01", "opinion": "El servicio de soporte técnico es excelente y rápido."},
    {"fecha": "2026-06-02", "opinion": "La última actualización rompió el sistema, pésimo servicio hoy."},
]

def analizar_sentimiento_numerico(texto_opinion):
    # Prompt de alta precisión con instrucciones de restricción absoluta
    prompt = f"""
Asume el rol de: Un sistema experto en Análisis de Sentimiento Cuantitativo.

Tu Tarea:
Analiza el fragmento de opinión que te proporcionaré al final y evalúa su carga emocional y semántica. 

Debes calcular una métrica escalar continua estrictamente en el rango de [-1.0, 1.0]:
- -1.0 representa un sentimiento totalmente negativo o frustrado.
- 0.0 representa un sentimiento completamente neutral o informativo.
- 1.0 representa un sentimiento totalmente positivo o entusiasta.

Restricción Crítica de Formato:
Debes responder ÚNICAMENTE con el valor numérico decimal (flotante). Está estrictamente prohibido agregar palabras, signos de puntuación adicionales, explicaciones o bloques de código de Markdown. Tu respuesta final debe ser solo el número.

Opinión a Analizar:
"{texto_opinion}"
"""
    try:
        response = model.generate_content(prompt)
        # Limpiamos cualquier espacio en blanco invisible y convertimos a número decimal de Python
        valor_texto = response.text.strip()
        return float(valor_texto)
    except ValueError:
        print(f"⚠ Advertencia: El modelo devolvió un formato no numérico ('{response.text}'). Se asignará 0.0.")
        return 0.0
    except Exception as e:
        print(f"❌ Error en la API: {e}")
        return 0.0

# 3. GENERAR VISUALIZACIÓN TEMPORAL [cite: 42]
def graficar_tendencia(fechas, puntuaciones):
    plt.figure(figsize=(10, 5))
    plt.plot(fechas, puntuaciones, marker='o', color='purple', linestyle='-')
    plt.title("Evolución Temporal del Sentimiento") [cite: 44]
    plt.xlabel("Fecha")
    plt.ylabel("Escala de Sentimiento (-1 a 1)")
    plt.grid(True)
    plt.savefig("tendencia_sentimientos.png") # Guarda el gráfico para tu reporte [cite: 42, 56]
    plt.show()

if __name__ == "__main__":
    print("--- 📈 Iniciando Módulo 3: Análisis Temporal de Sentimientos ---")
    
    fechas = []
    puntuaciones = []
    
    # Recorremos de forma secuencial cada opinión en nuestro dataset lineal
    for registro in datos_opiniones:
        print(f"• Procesando fecha {registro['fecha']}...")
        
        # Obtenemos el float desde la API de Google
        score = analizar_sentimiento_numerico(registro["opinion"])
        print(f"  Opinión: '{registro['opinion'][:40]}...' -> Score: {score}")
        
        # Almacenamos los datos en nuestras listas para graficar
        fechas.append(registro["fecha"])
        puntuaciones.append(score)
        
    # Una vez recolectados todos los datos, llamamos a la función visual
    print("\n📊 Generando visualización con Matplotlib...")
    graficar_tendencia(fechas, puntuaciones)