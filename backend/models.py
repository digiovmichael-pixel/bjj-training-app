"""BJJ Knowledge Graph Database Models"""
from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Table

Base = declarative_base()


class Position(Base):
    """Gracie Barra Brazilian Jiu-Jitsu positions (Guard, Side Control, etc.)"""
    __tablename__ = "positions"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)  # e.g., "Closed Guard", "Mount"
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    techniques = relationship("Technique", back_populates="position")
    dependencies = relationship("PositionDependency", back_populates="from_position")


class Technique(Base):
    """BJJ techniques and movements"""
    __tablename__ = "techniques"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)  # e.g., "Armbar", "Triangle Choke"
    description = Column(Text, nullable=True)
    position_id = Column(Integer, ForeignKey("positions.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    position = relationship("Position", backref="techniques")
    dependencies = relationship("TechniqueDependency", back_populates="technique")


class Resource(Base):
    """Training resources (videos, guides, equipment)"""
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    url = Column(String(500), nullable=True)
    description = Column(Text, nullable=True)
    resource_type = Column(String(50))  # "video", "article", "equipment", "drill"
    position_id = Column(Integer, ForeignKey("positions.id"))
    technique_id = Column(Integer, ForeignKey("techniques.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    position = relationship("Position", backref="resources")
    technique = relationship("Technique", backref="resources")


class TechniqueLink(Base):
    """Links between techniques (transitions, combinations)"""
    __tablename__ = "technique_links"

    id = Column(Integer, primary_key=True)
    from_technique_id = Column(Integer, ForeignKey("techniques.id"))
    to_technique_id = Column(Integer, ForeignKey("techniques.id"))
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    from_technique = relationship("Technique", foreign_keys=[from_technique_id], backref="links_to")
    to_technique = relationship("Technique", foreign_keys=[to_technique_id], backref="linked_from")


class PositionDependency(Base):
    """Positions that depend on other positions"""
    __tablename__ = "position_dependencies"

    id = Column(Integer, primary_key=True)
    from_position_id = Column(Integer, ForeignKey("positions.id"))
    to_position_id = Column(Integer, ForeignKey("positions.id"))
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    from_position = relationship("Position", backref="from_position_dependencies")
    to_position = relationship("Position", foreign_keys=[to_position_id], backref="dependencies")


class TechniqueDependency(Base):
    """Techniques that depend on other techniques"""
    __tablename__ = "technique_dependencies"

    id = Column(Integer, primary_key=True)
    technique_id = Column(Integer, ForeignKey("techniques.id"))
    prerequisite_technique_id = Column(Integer, ForeignKey("techniques.id"))
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    technique = relationship("Technique", foreign_keys=[technique_id])
    prerequisite_technique = relationship("Technique", foreign_keys=[prerequisite_technique_id])
