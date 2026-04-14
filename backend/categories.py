"""Category endpoints for BJJ knowledge map"""
from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db_session
from models import Position

app = FastAPI()


def get_position_categories():
    """Get all unique categories from positions"""
    db = get_db_session()
    try:
        # Define BJJ position categories
        categories = [
            {"id": 1, "name": "Guards", "description": "Bottom guard positions", "position_ids": ["Closed Guard", "Open Guard", "Butterfly Guard", "Spider Guard"]},
            {"id": 2, "name": "Passes", "description": "Top position pass techniques", "position_ids": ["Side Control", "Mount", "North South"]},
            {"id": 3, "name": "Submissions", "description": "Submission attacks from various positions", "position_ids": []},
            {"id": 4, "name": "Escapes", "description": "Defensive escapes and recoveries", "position_ids": []},
            {"id": 5, "name": "Transitions", "description": "Movement between positions", "position_ids": []}
        ]
        
        return categories
    finally:
        db.close()


@app.get("/categories/", response_model=List[dict])
def get_categories():
    """Get all BJJ position categories"""
    return get_position_categories()


@app.get("/categories/{category_id}", response_model=dict)
def get_category(category_id: int):
    """Get specific category details"""
    categories = get_position_categories()
    
    # Find the category
    for cat in categories:
        if cat["id"] == category_id:
            return cat
    
    raise HTTPException(status_code=404, detail="Category not found")


@app.get("/categories/{category_id}/positions/", response_model=List[dict])
def get_positions_in_category(category_id: int):
    """Get all positions belonging to a category"""
    categories = get_position_categories()
    
    # Find the category and its position IDs
    category = None
    for cat in categories:
        if cat["id"] == category_id:
            category = cat
            break
    
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Fetch these positions from database
    db = get_db_session()
    position_names = category.get("position_ids", [])
    
    all_positions = db.query(Position).all()
    filtered = [p for p in all_positions if p.name in position_names]
    
    return [{"id": p.id, "name": p.name, "description": p.description} for p in filtered]


@app.get("/search/positions?q={}", response_model=List[dict])
def search_positions(query: str = "", limit: int = 20):
    """Search positions by name"""
    db = get_db_session()
    
    if query.lower():
        results = db.query(Position).filter(
            Position.name.ilike(f"%{query}%")
        ).limit(limit).all()
    else:
        results = db.query(Position).limit(limit).all()
    
    return [{"id": p.id, "name": p.name, "description": p.description} for p in results]
