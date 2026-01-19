# 📌 Proyecto de Planificación Agrícola con IA (API)

Este proyecto implementa una **API en FastAPI** diseñada para servir como puente entre sistemas de planificación agrícola y **modelos de Inteligencia Artificial** alojados en plataformas externas como Hugging Face.  
Su propósito principal es **mejorar la productividad, automatizar análisis y generar recomendaciones inteligentes** a partir de datos agrícolas estructurados.

La API permite enviar información sobre cultivos, recursos disponibles, restricciones y objetivos productivos, y obtener como respuesta un **plan generado por un modelo de IA**, optimizado según los parámetros proporcionados.  
Aunque por ahora solo está implementada la API, el diseño está pensado para integrarse fácilmente con futuros módulos como interfaces web, dashboards o sistemas de gestión agrícola.

---

![Texto alternativo](./docs/images/swaggerui-example.png)

---

## 🚀 Características principales

- Conexión directa con modelos de IA externos (Hugging Face Router).
- Generación automática de planes agrícolas basados en datos reales.
- Arquitectura modular lista para ampliarse.
- Uso de variables de entorno para mantener la seguridad del sistema.
- Preparada para integrarse con frontends o sistemas de terceros.

---

## 🛠️ Tecnologías utilizadas

- **Python 3.10+**
- **FastAPI**
- **Uvicorn**
- **Requests**
- **python-dotenv**
- **Modelos de IA externos (Gemma, Llama, etc.)**

