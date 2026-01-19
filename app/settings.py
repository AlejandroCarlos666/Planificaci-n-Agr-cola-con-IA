from dotenv import load_dotenv
import os
from pathlib import Path

# Cargar .env desde la raíz del proyecto
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

HF_TOKEN = os.getenv("HF_TOKEN")
MODEL = os.getenv("MODEL")
# Aquí puedes agregar más configuraciones según sea necesario