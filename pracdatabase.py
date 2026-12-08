from sqlalchemy import URL,create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy.engine import URL
import os
from dotenv import load_dotenv
load_dotenv()
hn=os.getenv("hn")
un=os.getenv("un")
ps=os.getenv("ps")
db=os.getenv("db")
p=os.getenv("port")
p=int(p)


url=URL.create(
    "mysql+pymysql",
    username=un,
    password=ps,
    host=hn,
    database=db,
    port=p
)


e1 = create_engine(
    url,
    connect_args={"ssl": {"ca": "ca.pem"}},
    pool_pre_ping=True
)

s1=sessionmaker(bind=e1)
Base=declarative_base()

def get_db():
    db=s1()
    try:
        yield db
    finally:
        db.close()
