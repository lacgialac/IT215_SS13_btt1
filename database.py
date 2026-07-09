from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# ==========================
# CẬP NHẬT THÔNG TIN MYSQL
# ==========================
USERNAME = "root"
PASSWORD = "123456"
HOST = "localhost"
PORT = 3306
DATABASE = "catering_db"

DATABASE_URL = (
    f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()