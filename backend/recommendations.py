"""Recommendation Engine for BJJ Knowledge Graph"""
from typing import List, Optional, Dict
from sqlalchemy.orm import Session
from models import Position, Technique, Resource

def recommend_techniques_by_proficiency(db: Session, user_rank: str) -> List[Technique]:
    """Recommend techniques based on user's belt rank/proficiency level"""
    
    rank_difficulty = {
        "White Belt": (0.0, 0.2),
        "Blue Belt": (0.2, 0.4),
        "Purple Belt": (0.4, 0.6),
        "Brown Belt": (0.6, 0.8),
        "Black Belt": (0.8, 1.0)
    }
    
    min_difficulty, max_difficulty = rank_difficulty.get(user_rank, (0.0, 1.0))
    
    # Get beginner techniques (simple grips, escapes)
    beginner_techniques = [
        "Shrimping", 
        "Bridge & Roll Escape",
        "Basic Guard Pass",
        "Passive Guard Position"
    ]
    
    # Filter by difficulty level based on rank
    all_techniques = db.query(Technique).all()
    
    recommendations = []
    for tech in all_techniques:
        # Simulate difficulty estimation (in production, use metadata)
        name_lower = tech.name.lower()
        
        if any(beginner in name_lower for beginner in ["basic", "escape", "position", "fundamentals"]):
            score = 0.15
        elif user_rank == "White Belt" and any(advanced in name_lower for advanced in ["armbar", "triangle", "chop"]):
            score = 0.4
        else:
            # Base score by technique type
            name_lower = tech.name.lower()
            if "choke" in name_lower:
                base_score = 0.35
            elif "armbar" in name_lower or "triangle" in name_lower:
                base_score = 0.4
            elif "guard" in name_lower or "pass" in name_lower:
                base_score = 0.25
            else:
                base_score = 0.3
            
            # Adjust by user rank
            score = base_score - (1.0 - max_difficulty) * 0.5
        
        if min_difficulty <= score <= max_difficulty or user_rank in ["White Belt", "Blue Belt"]:
            recommendations.append(tech)
    
    return sorted(recommendations, key=lambda x: x.name)


def recommend_resources_for_technique(db: Session, technique_id: int) -> List[Resource]:
    """Get resources relevant to a specific technique"""
    
    technique = db.query(Technique).filter(Technique.id == technique_id).first()
    if not technique:
        return []
    
    # Get position-based resources
    position = db.query(Position).filter(Position.id == technique.position_id).first()
    
    # Find all resources for this position or related techniques
    all_resources = db.query(Resource).join(
        Position, Resource.position_id == Position.id
    ).filter(Position.name.like(position.name))
    
    return all_resources.all()


def find_next_position(db: Session, current_position_id: int) -> Optional[Position]:
    """Suggest next position to learn based on dependency graph"""
    
    current = db.query(Position).filter(Position.id == current_position_id).first()
    if not current:
        return None
    
    # Get positions that are more advanced
    # Simple heuristic: positions with fewer techniques are typically easier
    all_positions = db.query(Position).all()
    
    # Return position with slightly fewer techniques (more advanced)
    sorted_positions = sorted(all_positions, 
                              key=lambda p: p.techniques.count(), 
                              reverse=True)
    
    for pos in sorted_positions:
        if pos.id != current_position_id:
            return pos
    
    return None
