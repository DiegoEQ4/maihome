from src.database import engine
from src.models import Base  

def ejecutar_creacion():
    print("Conectando con el motor de base de datos...")
    try:
        # Esto busca todas las clases que heredan de Base y crea las tablas
        Base.metadata.create_all(bind=engine)
        print("✅ ¡Tablas creadas exitosamente en la ubicación definida en .env!")
    except Exception as e:
        print(f"❌ Error al crear las tablas: {e}")

if __name__ == "__main__":
    ejecutar_creacion()
