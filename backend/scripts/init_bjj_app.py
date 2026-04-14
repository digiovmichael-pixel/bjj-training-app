#!/usr/bin/env python3
"""Initialize the complete BJJ Training Intelligence Application database"""
import json
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from database import Base, engine, init_db, get_db_session
from models import Position, Technique, Resource
from users import User, UserTechnique, TrainingSession
from bjj_knowledge_data import positions as position_data
from bjj_knowledge_data import techniques_by_position
from bjj_knowledge_data import categories

def load_and_create_categories(db):
    """Create top-level categories (simplified for demo)"""
    print("Creating category structure...")
    
# Create sample users
def create_sample_users(db, count=3):
    """Create sample user accounts for testing"""
    import random
    
    print(f"\nCreating {count} sample users...")
    
    # Sample BJJ practitioners
    sample_users = [
        {"username": "white_belt_joe", "display_name": "Joe Beginner", "rank": "White Belt", "age": 24, "dojo_location": "Local Dojo"},
        {"username": "blue_belt_sarah", "display_name": "Sarah Intermediate", "rank": "Blue Belt", "age": 28, "dojo_location": "Gracie Barra Gym"},
        {"username": "purple_belt_mike", "display_name": "Mike Advanced", "rank": "Purple Belt", "age": 31, "dojo_location": "BJJ World HQ"}
    ]
    
    for i, user_data in enumerate(sample_users):
        user = User(
            id=i+1,
            username=user_data["username"],
            display_name=user_data["display_name"],
            rank=user_data["rank"],
            age=user_data["age"],
            dojo_location=user_data["dojo_location"]
        )
        db.add(user)
        
        # Create initial techniques for this user (all at "aware" level initially)
        all_techniques = []
        position_ids = {p.name: p.id for p in db.query(Position).all()}
        
        for tech_name, tech_info in techniques_by_position.items():
            for tech in tech_info:
                if tech["name"] not in [t["name"] for t in all_techniques]:  # Avoid duplicates
                    technique = Technique(name=tech["name"], description=f"{tech['name']} from {tech_name}", position_id=position_ids.get(tech_name, 1))
                    
                    user_tech = UserTechnique(
                        user=user,
                        technique=technique,
                        proficiency_level="aware"  # Start everyone at aware level
                    )
                    db.add(user_tech)
                    all_techniques.append({"name": tech["name"], "user_id": 1})
    
    db.commit()
    print(f"✅ Created {count} sample users with initial technique mappings")


def create_sample_sessions(db, user_count=3):
    """Create sample training sessions"""
    import datetime
    
    print("\nCreating sample training sessions...")
    
    from models import TrainingSession  # Import after Base is ready
    from sqlalchemy.orm import Session
    
    for i in range(user_count):
        # Create a few sample sessions per user
        session_type = random.choice(["class", "sparring", "drilling"])
        session = TrainingSession(
            id=i+1,
            user_id=1,  # First user
            session_type=session_type,
            location="Main Dojo",
            date=datetime.datetime.now() - datetime.timedelta(days=i),
            techniques_covered=json.dumps([t["name"] for t in all_techniques[:5]]),
            what_learned="Learned basic guard retention positions",
            what_worked="Good posture control practice",
            what_failed="Struggled with triangle choke entries",
            trouble_areas="Triangle defense, ankle lock positioning"
        )
        db.add(session)
    
    db.commit()
    print(f"✅ Created sample training sessions")


def main():
    """Main initialization function"""
    print("="*60)
    print("BJJ Training Intelligence Application - Database Setup")
    print("="*60)
    
    # Initialize database tables
    try:
        Base.metadata.create_all(bind=engine)
        print("\n✅ Database tables created successfully")
        
        # Create sample data
        db = get_db_session()  # This returns a session object
        
        create_sample_users(db, count=3)
        create_sample_sessions(db, user_count=3)
        
        db.close()
        
        print("\n" + "="*60)
        print("✅ BJJ Application Initialized Successfully!")
        print("="*60)
        print("\nNext steps:")
        print("1. Start backend: uvicorn main:app --reload")
        print("2. Visit http://localhost:8000/docs to see API endpoints")
        print("3. Create your user account via the API")
        
    except Exception as e:
        print(f"\n❌ Error during initialization: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
