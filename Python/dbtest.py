from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker 


nombre_db = "empleados.sqlite"
engine = create_engine(f"sqlite:///{nombre_db}")
Session = sessionmaker(bind = engine)
session = Session()


ModeloBase = declarative_base()

