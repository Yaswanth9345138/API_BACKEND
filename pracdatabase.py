from sqlalchemy import URL,create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy.engine import URL
import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CA_PATH = os.path.join(BASE_DIR, "ca.pem")

print("CA CERTIFICATE PATH:", CA_PATH)
print("CA FILE EXISTS:", os.path.exists(CA_PATH))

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


BASE_DIR = Path(__file__).resolve().parent

ca_path = os.getenv(
    "SSL_CA_CERT",
    str(BASE_DIR / "ca.pem")
)

e1 = create_engine(
    url,
    connect_args={
        "ssl": {
            "ca": os.path.join(os.path.dirname(__file__), "ca.pem")
        }
    },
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
