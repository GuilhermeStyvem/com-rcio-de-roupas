from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Banco de dados SQLite local
SQLALCHEMY_DATABASE_URL = "sqlite:///./loja_virtual.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # necessário para SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


# Dependência que injeta a sessão do banco em cada rota
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
