from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# SQLALCHEMY_DATABASE_URL = "postgresql://pg-183631de-umangapatel123-38ae.k.aivencloud.com:16153/defaultdb?&user=avnadmin&password=AVNS_aAa_TqJCKkiBQF88nEo"  # Replace with your credentials
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://cplite:cplitepassword@notification-db:5432/notification_service_db",
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
