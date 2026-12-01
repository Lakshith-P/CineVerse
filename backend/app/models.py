from sqlalchemy import String, Integer, Text, DateTime, ForeignKey, Boolean, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from .db import Base
class User(Base):
    __tablename__='users'
    id:Mapped[int]=mapped_column(primary_key=True); email:Mapped[str]=mapped_column(String(255),unique=True,index=True)
    name:Mapped[str]=mapped_column(String(120)); password_hash:Mapped[str]=mapped_column(String(255)); role:Mapped[str]=mapped_column(String(30),default='scriptwriter')
    created_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
class Project(Base):
    __tablename__='projects'
    id:Mapped[int]=mapped_column(primary_key=True); owner_id:Mapped[int]=mapped_column(ForeignKey('users.id'))
    title:Mapped[str]=mapped_column(String(200)); genre:Mapped[str]=mapped_column(String(80),default='Not specified')
    screenplay:Mapped[str]=mapped_column(Text,default=''); created_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
class Analysis(Base):
    __tablename__='analyses'
    id:Mapped[int]=mapped_column(primary_key=True); project_id:Mapped[int|None]=mapped_column(ForeignKey('projects.id'),nullable=True)
    owner_id:Mapped[int]=mapped_column(ForeignKey('users.id')); provider:Mapped[str]=mapped_column(String(80)); status:Mapped[str]=mapped_column(String(30))
    result_json:Mapped[str]=mapped_column(Text); tokens_estimate:Mapped[int]=mapped_column(Integer,default=0)
    created_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
class AuditLog(Base):
    __tablename__='audit_logs'
    id:Mapped[int]=mapped_column(primary_key=True); user_id:Mapped[int|None]=mapped_column(Integer,nullable=True)
    event:Mapped[str]=mapped_column(String(120)); detail:Mapped[str]=mapped_column(Text,default=''); created_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))

class DirectorFeedback(Base):
    __tablename__='director_feedback'
    id:Mapped[int]=mapped_column(primary_key=True)
    project_id:Mapped[int]=mapped_column(ForeignKey('projects.id'),index=True)
    director_id:Mapped[int]=mapped_column(ForeignKey('users.id'),index=True)
    category:Mapped[str]=mapped_column(String(40))
    scene:Mapped[str]=mapped_column(String(200),default='General')
    title:Mapped[str]=mapped_column(String(200))
    body:Mapped[str]=mapped_column(Text)
    priority:Mapped[str]=mapped_column(String(20),default='medium')
    status:Mapped[str]=mapped_column(String(30),default='open')
    created_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc))
    updated_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc),onupdate=lambda:datetime.now(timezone.utc))


class ProductionPlan(Base):
    __tablename__='production_plans'
    id:Mapped[int]=mapped_column(primary_key=True)
    project_id:Mapped[int]=mapped_column(ForeignKey('projects.id'),unique=True,index=True)
    producer_id:Mapped[int]=mapped_column(ForeignKey('users.id'))
    production_city:Mapped[str]=mapped_column(String(160),default='')
    currency:Mapped[str]=mapped_column(String(12),default='USD')
    budget_ceiling:Mapped[float]=mapped_column(Float,default=0)
    estimated_budget:Mapped[float]=mapped_column(Float,default=0)
    shoot_days:Mapped[int]=mapped_column(Integer,default=1)
    start_date:Mapped[str]=mapped_column(String(20),default='')
    end_date:Mapped[str]=mapped_column(String(20),default='')
    locations:Mapped[str]=mapped_column(Text,default='')
    cast_requirements:Mapped[str]=mapped_column(Text,default='')
    crew_requirements:Mapped[str]=mapped_column(Text,default='')
    equipment:Mapped[str]=mapped_column(Text,default='')
    schedule:Mapped[str]=mapped_column(Text,default='')
    risks:Mapped[str]=mapped_column(Text,default='')
    approval_status:Mapped[str]=mapped_column(String(30),default='draft')
    notes:Mapped[str]=mapped_column(Text,default='')
    updated_at:Mapped[datetime]=mapped_column(DateTime,default=lambda:datetime.now(timezone.utc),onupdate=lambda:datetime.now(timezone.utc))
