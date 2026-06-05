import os
import google.generativeai as genai
from gtts import gTTS # Para transformar texto de respuesta a audio (.mp3) 
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 1. SYSTEM INSTRUCTIONS (Asignación de Rol del Bot) [cite: 48]
instrucciones_sistema = "Eres un asistente virtual de IA especializado en soporte técnico automotriz. Sé conciso."

model = genai.GenerativeModel(
    model_name='gemini-1.5-flash',
    system_instruction=instrucciones_sistema
)

# 2. RECONOCIMIENTO Y SÍNTESIS DE VOZ
def procesar_audio_entrada(ruta_audio_usuario):
    """
    Recibe un archivo de audio del usuario, lo envía a Gemini aprovechando 
    sus capacidades multimodales nativas y le pide que transcriba o responda al audio.
    """
    print(f"🎙 Transmitiendo y analizando el archivo de voz: {ruta_audio_usuario}...")
    
    try:
        # Cargamos el archivo usando la API de archivos de Gemini para audio
        archivo_audio = genai.upload_file(path=ruta_audio_usuario)
        
        # Le pedimos al modelo que escuche el audio y procese la solicitud implícita
        prompt = "Escucha atentamente este audio de un usuario y genera la respuesta técnica adecuada."
        response = model.generate_content([archivo_audio, prompt])
        
        # Una vez procesado, es buena práctica borrar el archivo temporal de la nube de Google
        genai.delete_file(archivo_audio.name)
        
        return response.text
        
    except Exception as e:
        print(f"❌ Error al procesar el audio en la API: {e}")
        return "Lo siento, tuve un problema técnico al procesar tu nota de voz."

def sintetizar_respuesta_texto_a_audio(texto_respuesta):
    # Fase TTS: Usar gTTS para guardar la respuesta en un archivo reproducible 
    tts = gTTS(text=texto_respuesta, lang='es')
    tts.save("respuesta_asistente.mp3") [cite: 47]

if __name__ == "__main__":
    print("--- 🎙 Iniciando Módulo 4: Asistente de Voz Interactivo ---")
    
    # Simulación: Para probar este script localmente, necesitas tener un archivo 
    # de audio real (por ejemplo un archivo grabado .mp3 o .wav corto) en la misma carpeta.
    archivo_simulado_usuario = "entrada_usuario.mp3"
    
    # Creamos un archivo de audio vacío o de prueba solo si no existe, para evitar que se estrelle
    if not os.path.exists(archivo_simulado_usuario):
        print(f"Nota: Coloca un archivo de audio grabado por ti llamado '{archivo_simulado_usuario}' en esta carpeta para simular tu propia voz.")
        # Generamos una simulación rápida de voz de entrada usando gTTS para que el script corra de inmediato
        tts_prueba = gTTS(text="Hola, mi carro no enciende y hace un ruido extraño en el motor, ¿qué puede ser?", lang='es')
        tts_prueba.save(archivo_simulado_usuario)
        print(f"Se ha creado un archivo simulado '{archivo_simulado_usuario}' automáticamente para la prueba.")

    print("\n--- Fase 1: Reconocimiento y Procesamiento del Audio ---")
    # 1. El sistema recibe el audio y el LLM procesa su contenido conceptual
    respuesta_texto = procesar_audio_entrada(archivo_simulado_usuario)
    print(f"\nEl asistente respondió (Texto): \n\"{respuesta_texto}\"\n")
    
    print("--- Fase 2: Síntesis de la Respuesta de Voz ---")
    # 2. Convertimos el texto generado a audio reproducible
    archivo_salida = sintetizar_respuesta_texto_a_audio(respuesta_texto)
    
    if archivo_salida:
        print("\n¡Módulo 4 finalizado con éxito! El ciclo completo de voz a voz ha sido completado.")