import os
from datetime import datetime, timezone
from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime, Boolean, Text
from sqlalchemy.orm import declarative_base, sessionmaker

URL = f"postgresql+psycopg://{os.getenv('POSTGRES_USER','neuroswarm')}:{os.getenv('POSTGRES_PASSWORD','change-me')}@{os.getenv('POSTGRES_HOST','localhost')}:{os.getenv('POSTGRES_PORT','5432')}/{os.getenv('POSTGRES_DB','neuroswarm')}"
engine = create_engine(URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def utcnow(): return datetime.now(timezone.utc)

class Metric(Base):
    __tablename__ = 'metrics'
    id=Column(Integer, primary_key=True)
    timestamp=Column(DateTime(timezone=True), default=utcnow)
    provider=Column(String, default='AWS')
    region=Column(String, default='us-east-1')
    service=Column(String, default='demo-web')
    cpu_usage=Column(Float)
    memory_usage=Column(Float)
    request_rate=Column(Float)
    latency_ms=Column(Float)
    replicas=Column(Integer)
    estimated_cost_hour=Column(Float)
    carbon_kg_hour=Column(Float, default=0.0)

class Action(Base):
    __tablename__='actions'
    id=Column(Integer, primary_key=True)
    action_id=Column(String, unique=True)
    timestamp=Column(DateTime(timezone=True), default=utcnow)
    status=Column(String)
    action_type=Column(String)
    agent=Column(String, default='queen')
    before_replicas=Column(Integer)
    after_replicas=Column(Integer)
    estimated_cost_before=Column(Float)
    estimated_cost_after=Column(Float)
    reward=Column(Float, default=0.0)
    confidence=Column(Float, default=0.0)
    explanation=Column(Text)
    policy_passed=Column(Boolean)
    safety_passed=Column(Boolean)
    health_passed=Column(Boolean)
    rollback_performed=Column(Boolean, default=False)

class Audit(Base):
    __tablename__='audit'
    id=Column(Integer, primary_key=True)
    timestamp=Column(DateTime(timezone=True), default=utcnow)
    event_type=Column(String)
    action_id=Column(String)
    payload=Column(Text)
