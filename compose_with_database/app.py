import os
from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# ---------- Database setup ----------
DB_USER = os.environ["POSTGRES_USER"]
DB_PASS = os.environ["POSTGRES_PASSWORD"]
DB_NAME = os.environ["POSTGRES_DB"]

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@db/{DB_NAME}"
# connecte toi au service nommé db
engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()


class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)

    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


def initialize_database():
    # Drop and recreate tables for a clean start (mirrors original behavior)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as session:
        session.add_all([
            User(username="Luke Skywalker"),
            User(username="Chewbacca"),
            User(username="Han Solo"),
            User(username="Leia Organa"),
        ])
        session.commit()


# Dependency to get a DB session per request
def get_session() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------- FastAPI app ----------
app = FastAPI()


@app.on_event("startup")
def on_startup():
    initialize_database()


@app.get("/")
def get_all(db: Session = Depends(get_session)):
    users = db.query(User).all()
    users_list = [u.username for u in users]
    return f"Username in database are: {users_list}"


if __name__ == "__main__":
    import uvicorn
    # Run with: python app.py  (or use `uvicorn app:app --host 0.0.0.0 --reload`)
    uvicorn.run(app, host="0.0.0.0", port=5001)