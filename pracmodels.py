from sqlalchemy import Column,Integer,String
from pracdatabase import Base 

class defaultdb(Base):
    __tablename__="defaultdb"

    stuid=Column(Integer,primary_key=True)
    stuname=Column(String)
    stuage=Column(Integer)
    course=Column(String)
    email=Column(String)
    passw=Column(String)
