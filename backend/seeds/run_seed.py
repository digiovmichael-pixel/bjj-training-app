"""Seed data loader for BJJ Knowledge Graph Backend"""
import json
from pathlib import Path
from sqlalchemy.orm import Session
from app.database import init_db, engine
from models import Position, Technique, Resource

BASE_DIR = Path(__file__).parent.parent


def load_seed_data(db: Session):
    """Load initial BJJ knowledge graph data"""
    
    positions = {
        "Closed Guard": {"description": "Feet hooked on opponent's back"},
        "Open Guard": {"description": "Legs controlling position without hooks"},
        "Side Control": {"description": "Opponent flat on ground to your side"},
        "Mount": {"description": "Directly on top of opponent"},
        "North South": {"description": "Position along same axis, one north, one south"},
        "Back Control": {"description": "Opponent wrapped around you (Americana/sleeper setup)"},
        "Half Guard": {"description": "One leg trapped against opponent's hip/thigh"}
    }

    techniques_by_position = {
        "Closed Guard": ["Triangle Choke", "Armbar", "Omoplata", "X-Choke", "Knee Slice"],
        "Open Guard": ["Heel Hook", "Leg Trip", "Scissor Chinlock", "Hip Bump", "Fireman's Carry Escape"],
        "Side Control": ["Kimura", "Underhook Arm Triangle", "Wrist Lock", "Soccer Kick Punch"],
        "Mount": ["Rear Naked Choke", "Anaconda Choke", "Heel Hook", "Knee on Belly"],
        "North South": ["Triangle Choke", "Straight Armbar", "Body Triangle", "Chop Block"],
        "Back Control": ["Rear Naked Choke", " Americana", "Cross Collar Choke", "Gogoplata", "Heel Hook"],
        "Half Guard": ["X-Choke", "Kimura", "Americana", "Headlock", "Body Triangle"]
    }

    # Load and save positions
    for name, data in positions.items():
        position = Position(name=name, description=data["description"])
        db.add(position)
    
    db.commit()
    
    # Load and save techniques
    for position in db.query(Position).all():
        for technique_name in techniques_by_position[position.name]:
            technique = Technique(
                name=technique_name,
                position_id=position.id,
                description=f"{technique_name} from {position.name}"
            )
            db.add(technique)
    
    db.commit()
    
    # Add some sample resources
    resources = [
        {"title": "BJJ Training Essentials", "url": "https://example.com/bjj-essentials", "resource_type": "article"},
        {"title": "Advanced Guard Passing", "url": "https://youtube.com/watch?v=abc123", "resource_type": "video"},
        {"title": "Sparring Guide", "url": "https://example.com/sparring", "resource_type": "drill"}
    ]
    
    for res in resources:
        resource = Resource(
            title=res["title"],
            url=res["url"],
            description=res["title"],
            resource_type=res["resource_type"]
        )
        db.add(resource)
    
    db.commit()
    
    print("Seed data loaded successfully!")
    print(f"Positions: {db.query(Position).count()}")
    print(f"Techniques: {db.query(Technique).count()}")
    print(f"Resources: {db.query(Resource).count()}")


def main():
    """Main entry point for seeding"""
    from app.database import SessionLocal
    
    # Initialize database (creates tables)
    init_db()
    
    # Create session and load seed data
    db = SessionLocal()
    try:
        load_seed_data(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
