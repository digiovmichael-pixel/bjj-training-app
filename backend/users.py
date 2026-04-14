"""User profiles and proficiency tracking models for BJJ app"""
from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum

# Proficiency levels enum
PROFICIENCY_LEVELS = [
    "not_started",           # Haven't seen this technique
    "aware",                 # Know I can learn it
    "drilled_once_or_twice", # Seen it in class, maybe drilled once/twice  
    "can_drill",             # Can perform in drilling setting
    "occasional_success",    # Can hit in live rolling occasionally
    "consistently_hitting",  # Hit consistently in live rolling
    "highly_proficient",     # Mastered, could potentially teach it
    "teaching_level"         # Teaching others, fully expert
]

Base = None  # Will be imported from models.py


class User(Base):
    """BJJ practitioner profile"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    username = Column(String(100), nullable=False, unique=True)
    display_name = Column(String(100))
    email = Column(String(255))
    phone = Column(String(20))
    dojo_location = Column(String(100))
    rank = Column(String(50))  # White Belt, Blue Belt, etc.
    age = Column(Integer)
    weight_class = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    techniques = relationship("UserTechnique", back_populates="user")
    sessions = relationship("TrainingSession", back_populates="user")


class UserTechnique(Base):
    """Tracks proficiency for each technique per user"""
    __tablename__ = "user_techniques"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    technique_id = Column(Integer, ForeignKey("techniques.id"), nullable=False)
    proficiency_level = Column(Enum(PROFICIENCY_LEVELS), default="aware", nullable=False)
    
    # Additional tracking fields
    last_practiced = Column(DateTime)
    total_times_practiced = Column(Integer, default=0)
    times_used_in_rolling = Column(Integer, default=0)
    success_rate_percent = Column(Float)  # e.g., 75.0 for 75% success
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="techniques")
    technique = relationship("Technique", backref="user_techniques")


class TrainingSession(Base):
    """Training session log entry"""
    __tablename__ = "training_sessions"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    session_type = Column(String(50))  # class, open mat, drilling, sparring, comp_prep
    location = Column(String(200))
    date = Column(DateTime, nullable=False, default=datetime.utcnow)
    
    # Technique/Concept tracking
    techniques_covered = Column(Text)  # JSON array of technique IDs or names
    concepts_practiced = Column(Text)  # e.g., "posture control", "base"
    
    # Rich journaling fields
    what_learned = Column(Text)
    what_worked = Column(Text)
    what_failed = Column(Text)
    trouble_areas = Column(Text)
    sparring_rounds_notes = Column(Text)
    general_notes = Column(Text)
    
    # Metadata
    duration_minutes = Column(Integer)
    partners = Column(String(500))  # List of partner names or IDs
    mood_rating = Column(String(20))  # e.g., "motivated", "tired"
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="sessions")
    