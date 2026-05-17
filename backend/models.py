from sqlalchemy import Column, String, ForeignKey, Enum, DateTime, Table
from sqlalchemy.orm import relationship, declarative_base
import enum
from datetime import datetime
import uuid

Base = declarative_base()

class Role(str, enum.Enum):
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"

class Status(str, enum.Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"
    OVERDUE = "OVERDUE"

# Many-to-Many Link Table for Project Members
project_members = Table(
    'project_members', Base.metadata,
    Column('user_id', String, ForeignKey('users.id')),
    Column('project_id', String, ForeignKey('projects.id'))
)

class User(Base):
    __tablename__ = 'users'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    name = Column(String, nullable=False)
    role = Column(Enum(Role), default=Role.MEMBER)
    
    tasks = relationship("Task", back_populates="assigned_to")
    projects = relationship("Project", secondary=project_members, back_populates="members")

class Project(Base):
    __tablename__ = 'projects'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    
    members = relationship("User", secondary=project_members, back_populates="projects")
    tasks = relationship("Task", back_populates="project", cascade="all, delete-orphan")

class Task(Base):
    __tablename__ = 'tasks'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    status = Column(Enum(Status), default=Status.TODO)
    due_date = Column(DateTime, nullable=False)
    
    project_id = Column(String, ForeignKey('projects.id'))
    project = relationship("Project", back_populates="tasks")
    
    assigned_to_id = Column(String, ForeignKey('users.id'), nullable=True)
    assigned_to = relationship("User", back_populates="tasks")