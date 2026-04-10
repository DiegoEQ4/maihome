from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey, DateTime, Float, Text, Table
from sqlalchemy.orm import relationship, declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()

# TABLA INTERMEDIA: Relación Muchos a Muchos entre Roles y Permisos
rol_permisos = Table(
    'rol_permisos', Base.metadata,
    Column('rol_id', ForeignKey('roles.id'), primary_key=True),
    Column('permiso_id', ForeignKey('permisos.id'), primary_key=True)
)

class Permiso(Base):
    __tablename__ = 'permisos'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), unique=True, nullable=False)
    descripcion = Column(String(200))

class Rol(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), unique=True, nullable=False) 
    
    # Relación con Permisos
    permisos = relationship('Permiso', secondary=rol_permisos, backref='roles')
    # Relación con Usuarios
    usuarios = relationship('Usuario', back_populates='rol')

class Usuario(Base):
    __tablename__ = 'usuarios_whitelist'
    id = Column(Integer, primary_key=True)
    telefono = Column(String(20), unique=True, nullable=False)
    nombre = Column(String(100))
    activo = Column(Boolean, default=True)
    rol_id = Column(Integer, ForeignKey('roles.id'))
    
    rol = relationship('Rol', back_populates='usuarios')

class DispositivoHardware(Base):
    __tablename__ = 'dispositivos_hardware'
    id = Column(Integer, primary_key=True)
    alias = Column(String(50), unique=True) 
    mac_address = Column(String(17))
    ip_local = Column(String(15))
    usuario_ssh = Column(String(50))
    estado = Column(String(20), default='unknown')

class ServidorGateway(Base):
    __tablename__ = 'config_servidores'
    id = Column(Integer, primary_key=True)
    servicio = Column(String(50)) 
    url_api = Column(String(255))
    token = Column(String(255))
    instancia = Column(String(50))
    activo = Column(Boolean, default=True)

class AgenteIA(Base):
    __tablename__ = 'agentes_ia'
    id = Column(Integer, primary_key=True)
    nombre_agente = Column(String(50))
    modelo_ollama = Column(String(50)) 
    system_prompt = Column(Text)
    temperatura = Column(Float, default=0.7)

class DomoticaIOT(Base):
    __tablename__ = 'domotica_iot'
    id = Column(Integer, primary_key=True)
    nombre_aparato = Column(String(100))
    tipo = Column(String(50)) 
    protocolo = Column(String(20)) 
    comando_on = Column(String(255))
    comando_off = Column(String(255))

# Configuración de la conexión (SQLite para tu AMD A4)
engine = create_engine('sqlite:///asistente_hogar.db')

def inicializar_db():
    Base.metadata.create_all(engine)
    print("¡Base de datos y tablas creadas exitosamente!")

if __name__ == "__main__":
    inicializar_db()
