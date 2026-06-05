# Laboratorio de Procesamiento de Lenguaje Natural (PLN)

Este repositorio contiene el desarrollo práctico de la guía de laboratorio para la integración de Modelos de Lenguaje (LLMs) mediante programación híbrida en Python.

## 🛠️ Proveedor Seleccionado y Justificación
Se seleccionó **Google AI Studio (Gemini)** debido a las siguientes ventajas técnicas:
* **Capa Gratuita Generosa:** Permite realizar pruebas de desarrollo sin costos asociados utilizando el modelo `gemini-1.5-flash`.
* **Capacidad Multimodal Nativa:** Crucial para el desarrollo del Módulo 4, permitiendo el procesamiento directo de archivos de audio (STT) sin necesidad de API intermedias.
* **Rate Limits:** Adecuados para flujos de trabajo estudiantiles y de pruebas automatizadas.

## 📁 Estructura del Proyecto
* `modulo1_preprocesamiento.py`: Integración de SpaCy (lematización local) con Gemini para la extracción semántica de sinónimos.
* `modulo2_clasificacion.py`: Clasificación de correo electrónico (Zero-shot) y extracción automática de entidades (NER).
* `modulo3_sentimientos.py`: Análisis de opiniones en escala continua `[-1.0, 1.0]` y graficación temporal de tendencias.
* `modulo4_asistente_voz.py`: Arquitectura conversacional multimodal de voz (STT + TTS) con instrucciones de sistema.

## 🚀 Instrucciones de Ejecución
1. Clonar el repositorio.
2. Instalar las dependencias del proyecto:
   ```bash
   pip install -r requirements.txt
   python -m spacy download es_core_news_sm