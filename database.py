

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d8abcf62cfc84b69946215a4d0602951-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5MDM2MDgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmMzRmLWZkMDEtNzhkYS1hNWM4LWEyNmYxMDdlNzk0MiJdfSwicnciOnsibnMiOlsiMDE5ZGYzNGYtZmQwMS03OGRhLWE1YzgtYTI2ZjEwN2U3OTQyIl19fSwicmlkIjoiZGJhMzU2MzctYmE2NC00YTU4LWI1Y2MtZmJmNjE3MjQxYjdhIn0.gxNLvZ84vxmckxB8VqU2YbJljwMSFACAxC3rQUFhqZoM9SJQztcSifcJHE9L38LuzpQ4b4vQ0uprqu4x4qeYBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

