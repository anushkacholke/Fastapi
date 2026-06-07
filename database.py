from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:root@localhost:5432/fastapi_db"
engine=create_engine(db_url)
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)     #db connection 
'''
here sessionmaker() use parameter for the commit i.e. normally whenever we do any
transaction we need to commit, but by default it will be auto commit.
if autocommit=false --- i.e. disable commit
'''