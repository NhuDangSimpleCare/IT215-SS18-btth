from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

URL = "mysql+pymysql://root:12341234@localhost:3306/trainingcenter"

engine = create_engine(URL)

SessionLocal = sessionmaker(
    bind= engine , 
    autoflush= False , 
    autocommit = False 

)

Base = declarative_base()

def get_db(): 
    db  = SessionLocal()
    try: 
        yield db 
    finally: 
        db.close()
        