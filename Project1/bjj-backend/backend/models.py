"""SQLAlchemy models for BJJ Knowledge Graph."""

from sqlalchemy import (
    Column, Integer, String, Text, ForeignKey, Table, Boolean,
    CheckConstraint
)
from sqlalchemy.orm import relationship, DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Base class for all models."""
    pass


# Association table for technique-position relationships (many-to-many)
position_techniques = Table(
    'position_techniques',
    Base.metadata,
    Column('position_id', Integer, ForeignKey('positions.id'), primary_key=True),
    Column('technique_id', Integer, ForeignKey('techniques.id'), primary_key=True)
)


# Association table for technique-technique links (self-referencing many-to-many)
technique_links = Table(
    'technique_links',
    Base.metadata,
    Column('source_id', Integer, ForeignKey('techniques.id'), primary_key=True),
    Column('target_id', Integer, ForeignKey('techniques.id'), primary_key=True),
    Column('link_type', String(50), nullable=False)  # e.g., "leads_to", "counters"
)


# Association table for technique dependencies (self-referencing many-to-many)
technique_dependencies = Table(
    'technique_dependencies',
    Base.metadata,
    Column('prerequisite_id', Integer, ForeignKey('techniques.id'), primary_key=True),
    Column('master_id', Integer, ForeignKey('techniques.id'), primary_key=True),
    Column('required', Boolean, default=True)  # whether this prereq is required
)


class Position(Base):
    """BJJ position model."""
    __tablename__ = 'positions'

    id: Mapped[int] = Column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = Column(String(100), nullable=False, unique=True)
    description: Mapped[str | None] = Column(Text, nullable=True)
    category: Mapped[str] = Column(
        String(50),
        nullable=False,
        CheckConstraint("category IN ('guard', 'pass', 'escape', 'pin', 'standing', 'other')")
    )
    
    techniques: Mapped[list["Technique"]] = relationship(
        secondary=position_techniques,
        back_populates="positions"
    )

    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "category": self.category
        }


class Technique(Base):
    """BJJ technique model."""
    __tablename__ = 'techniques'

    id: Mapped[int] = Column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = Column(String(150), nullable=False)
    description: Mapped[str | None] = Column(Text, nullable=True)
    category: Mapped[str] = Column(
        String(50),
        nullable=False,
        CheckConstraint("category IN ('attack', 'sweep', 'escape', 'retention', 'setup', 'finishing_move')")
    )
    difficulty_level: Mapped[str] = Column(
        String(20),
        nullable=False,
        CheckConstraint("difficulty_level IN ('beginner', 'intermediate', 'advanced', 'expert')")
    )
    parent_position_id: Mapped[int | None] = Column(
        Integer,
        ForeignKey('positions.id'),
        nullable=True
    )

    # Relationships
    positions: Mapped[list[Position]] = relationship(
        secondary=position_techniques,
        back_populates="techniques"
    )
    
    prereqs: Mapped[list["Technique"]] = relationship(
        secondary=technique_dependencies,
        primaryjoin=id == technique_dependencies.c.master_id,
        secondaryjoin=technique_dependencies.c.prerequisite_id == id,
        remote_side=[technique_dependencies.c.prerequisite_id],
        back_populates="next_steps",
        default=[]
    )
    
    next_steps: Mapped[list["Technique"]] = relationship(
        secondary=technique_dependencies,
        primaryjoin=id == technique_dependencies.c.prerequisite_id,
        secondaryjoin=technique_dependencies.c.master_id == id,
        remote_side=[technique_dependencies.c.master_id],
        back_populates="prereqs",
        default=[]
    )
    
    linked_techniques: Mapped[list["Technique"]] = relationship(
        secondary=technique_links,
        primaryjoin=id == technique_links.c.source_id,
        secondaryjoin=technique_links.c.target_id == id,
        backref="counterparts"
    )

    resources: Mapped[list["Resource"]] = relationship(
        back_populates="technique",
        cascade="all, delete-orphan"
    )

    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "difficulty_level": self.difficulty_level,
            "parent_position_id": self.parent_position_id
        }


class Resource(Base):
    """External resource model (e.g., YouTube tutorials, articles)."""
    __tablename__ = 'resources'

    id: Mapped[int] = Column(Integer, primary_key=True, autoincrement=True)
    url: Mapped[str] = Column(String(500), nullable=False)
    title: Mapped[str] = Column(String(200), nullable=False)
    resource_type: Mapped[str] = Column(
        String(20),
        nullable=False,
        CheckConstraint("resource_type IN ('youtube', 'article', 'video', 'other')")
    )
    technique_id: Mapped[int] = Column(
        Integer,
        ForeignKey('techniques.id'),
        nullable=False
    )

    technique: Mapped[Technique] = relationship(back_populates="resources")

    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "url": self.url,
            "title": self.title,
            "resource_type": self.resource_type,
            "technique_id": self.technique_id
        }


class TechniqueLink(Base):
    """Explicit link between two techniques."""
    __tablename__ = 'explicit_technique_links'

    id: Mapped[int] = Column(Integer, primary_key=True, autoincrement=True)
    source_id: Mapped[int] = Column(
        Integer,
        ForeignKey('techniques.id'),
        nullable=False
    )
    target_id: Mapped[int] = Column(
        Integer,
        ForeignKey('techniques.id'),
        nullable=False
    )
    link_type: Mapped[str] = Column(
        String(50),
        nullable=False,
        CheckConstraint("link_type IN ('leads_to', 'counters', 'complements', 'alternative')")
    )

    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "source_id": self.source_id,
            "target_id": self.target_id,
            "link_type": self.link_type
        }
