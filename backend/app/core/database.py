from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
from config import setting

engine = create_engine(setting.DATABASE_URL,connect_args={"check_same_thread":False})

session = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()    
