"""FastAPI BJJ Knowledge Graph Backend Application"""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from models import (
    Position, Technique, Resource, TechniqueLink, PositionDependency, TechniqueDependency
)
from database import SessionLocal, engine, get_db, init_db

# Initialize FastAPI app
app = FastAPI(
    title="BJJ Knowledge Graph API",
    description="Backend for a BJJ knowledge graph application with positions, techniques, and resources",
    version="1.0.0"
)

# CORS middleware - allow requests from any origin (configure as needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Database session dependency
def get_db_session():
    """Get fresh database session with error handling"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "BJJ Knowledge Graph API",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat()
    }


# ========================================
# Position Endpoints
# ========================================

@app.get("/positions/", response_model=List[Position])
async def get_positions(db: Session = Depends(get_db_session)):
    """Get all positions"""
    return db.query(Position).all()


@app.get("/positions/{position_id}", response_model=Position)
async def get_position(position_id: int, db: Session = Depends(get_db_session)):
    """Get a specific position by ID"""
    position = db.query(Position).filter(Position.id == position_id).first()
    if not position:
        raise HTTPException(status_code=404, detail="Position not found")
    return position


@app.post("/positions/", response_model=Position, status_code=status.HTTP_201_CREATED)
async def create_position(position_data: dict, db: Session = Depends(get_db_session)):
    """Create a new position"""
    try:
        position = Position(**position_data)
        db.add(position)
        db.commit()
        db.refresh(position)
        return position
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/positions/{position_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_position(position_id: int, db: Session = Depends(get_db_session)):
    """Delete a position and all associated techniques"""
    position = db.query(Position).filter(Position.id == position_id).first()
    if not position:
        raise HTTPException(status_code=404, detail="Position not found")
    
    db.delete(position)
    db.commit()
    return {"message": f"Position {position.name} and associated data deleted"}


@app.put("/positions/{position_id}", response_model=Position)
async def update_position(
    position_id: int,
    position_data: dict,
    db: Session = Depends(get_db_session)
):
    """Update a position"""
    existing = db.query(Position).filter(Position.id == position_id).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Position not found")
    
    for field, value in position_data.items():
        if hasattr(existing, field) and value is not None:
            setattr(existing, field, value)
    
    db.commit()
    db.refresh(existing)
    return existing


# ========================================
# Technique Endpoints
# ========================================

@app.get("/techniques/", response_model=List[Technique])
async def get_techniques(
    position_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db_session)
):
    """Get all techniques, optionally filtered by position"""
    query = db.query(Technique)
    
    if position_id:
        query = query.filter(Technique.position_id == position_id)
    
    return query.offset(skip).limit(limit).all()


@app.get("/techniques/{technique_id}", response_model=Technique)
async def get_technique(technique_id: int, db: Session = Depends(get_db_session)):
    """Get a specific technique by ID"""
    technique = db.query(Technique).filter(Technique.id == technique_id).first()
    if not technique:
        raise HTTPException(status_code=404, detail="Technique not found")
    return technique


@app.post("/techniques/", response_model=Technique, status_code=status.HTTP_201_CREATED)
async def create_technique(technique_data: dict, db: Session = Depends(get_db_session)):
    """Create a new technique"""
    try:
        # Validate position exists if provided
        if "position_id" in technique_data:
            existing_position = db.query(Position).filter(Position.id == technique_data["position_id"]).first()
            if not existing_position:
                raise HTTPException(status_code=404, detail="Position not found")
        
        technique = Technique(**technique_data)
        db.add(technique)
        db.commit()
        db.refresh(technique)
        return technique
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/techniques/{technique_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_technique(technique_id: int, db: Session = Depends(get_db_session)):
    """Delete a technique"""
    technique = db.query(Technique).filter(Technique.id == technique_id).first()
    if not technique:
        raise HTTPException(status_code=404, detail="Technique not found")
    
    db.delete(technique)
    db.commit()
    return {"message": f"Technique {technique.name} deleted"}


@app.put("/techniques/{technique_id}", response_model=Technique)
async def update_technique(
    technique_id: int,
    technique_data: dict,
    db: Session = Depends(get_db_session)
):
    """Update a technique"""
    existing = db.query(Technique).filter(Technique.id == technique_id).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Technique not found")
    
    for field, value in technique_data.items():
        if hasattr(existing, field) and value is not None:
            setattr(existing, field, value)
    
    db.commit()
    db.refresh(existing)
    return existing


@app.get("/positions/{position_id}/techniques/", response_model=List[Technique])
async def get_techniques_for_position(
    position_id: int,
    db: Session = Depends(get_db_session)
):
    """Get all techniques for a specific position"""
    position = db.query(Position).filter(Position.id == position_id).first()
    if not position:
        raise HTTPException(status_code=404, detail="Position not found")
    
    return db.query(Technique).filter(Technique.position_id == position_id).all()


# ========================================
# Resource Endpoints
# ========================================

@app.get("/resources/", response_model=List[Resource])
async def get_resources(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db_session)
):
    """Get all resources"""
    return db.query(Resource).offset(skip).limit(limit).all()


@app.get("/resources/{resource_id}", response_model=Resource)
async def get_resource(resource_id: int, db: Session = Depends(get_db_session)):
    """Get a specific resource by ID"""
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    return resource


@app.post("/resources/", response_model=Resource, status_code=status.HTTP_201_CREATED)
async def create_resource(resource_data: dict, db: Session = Depends(get_db_session)):
    """Create a new resource"""
    try:
        # Validate position/technique if provided
        if "position_id" in resource_data:
            existing_position = db.query(Position).filter(Position.id == resource_data["position_id"]).first()
            if not existing_position:
                raise HTTPException(status_code=404, detail="Position not found")
        
        if "technique_id" in resource_data:
            existing_technique = db.query(Technique).filter(Technique.id == resource_data["technique_id"]).first()
            if not existing_technique:
                raise HTTPException(status_code=404, detail="Technique not found")
        
        resource = Resource(**resource_data)
        db.add(resource)
        db.commit()
        db.refresh(resource)
        return resource
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/resources/{resource_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_resource(resource_id: int, db: Session = Depends(get_db_session)):
    """Delete a resource"""
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    
    db.delete(resource)
    db.commit()
    return {"message": "Resource deleted"}


@app.put("/resources/{resource_id}", response_model=Resource)
async def update_resource(
    resource_id: int,
    resource_data: dict,
    db: Session = Depends(get_db_session)
):
    """Update a resource"""
    existing = db.query(Resource).filter(Resource.id == resource_id).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Resource not found")
    
    for field, value in resource_data.items():
        if hasattr(existing, field) and value is not None:
            setattr(existing, field, value)
    
    db.commit()
    db.refresh(existing)
    return existing


# ========================================
# Knowledge Graph Relationship Endpoints
# ========================================

@app.post("/technique-links/", response_model=TechniqueLink, status_code=status.HTTP_201_CREATED)
async def create_technique_link(link_data: dict, db: Session = Depends(get_db_session)):
    """Create a link between two techniques"""
    try:
        from_technique = db.query(Technique).filter(Technique.id == link_data["from_technique_id"]).first()
        to_technique = db.query(Technique).filter(Technique.id == link_data["to_technique_id"]).first()
        
        if not from_technique:
            raise HTTPException(status_code=404, detail="Source technique not found")
        if not to_technique:
            raise HTTPException(status_code=404, detail="Target technique not found")
        
        link = TechniqueLink(**link_data)
        db.add(link)
        db.commit()
        db.refresh(link)
        return link
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/technique-links/", response_model=List[TechniqueLink])
async def get_technique_links(skip: int = 0, limit: int = 100, db: Session = Depends(get_db_session)):
    """Get all technique links"""
    return db.query(TechniqueLink).offset(skip).limit(limit).all()


@app.get("/technique-links/{link_id}", response_model=TechniqueLink)
async def get_technique_link(link_id: int, db: Session = Depends(get_db_session)):
    """Get a specific technique link"""
    link = db.query(TechniqueLink).filter(TechniqueLink.id == link_id).first()
    if not link:
        raise HTTPException(status_code=404, detail="Technique link not found")
    return link


@app.delete("/technique-links/{link_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_technique_link(link_id: int, db: Session = Depends(get_db_session)):
    """Delete a technique link"""
    link = db.query(TechniqueLink).filter(TechniqueLink.id == link_id).first()
    if not link:
        raise HTTPException(status_code=404, detail="Technique link not found")
    
    db.delete(link)
    db.commit()
    return {"message": "Technique link deleted"}


@app.post("/position-dependencies/", response_model=PositionDependency, status_code=status.HTTP_201_CREATED)
async def create_position_dependency(dep_data: dict, db: Session = Depends(get_db_session)):
    """Create a dependency relationship between positions"""
    try:
        from_position = db.query(Position).filter(Position.id == dep_data["from_position_id"]).first()
        to_position = db.query(Position).filter(Position.id == dep_data["to_position_id"]).first()
        
        if not from_position:
            raise HTTPException(status_code=404, detail="Source position not found")
        if not to_position:
            raise HTTPException(status_code=404, detail="Target position not found")
        
        dep = PositionDependency(**dep_data)
        db.add(dep)
        db.commit()
        db.refresh(dep)
        return dep
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/position-dependencies/", response_model=List[PositionDependency])
async def get_position_dependencies(db: Session = Depends(get_db_session)):
    """Get all position dependencies"""
    return db.query(PositionDependency).all()


@app.post("/technique-dependencies/", response_model=TechniqueDependency, status_code=status.HTTP_201_CREATED)
async def create_technique_dependency(dep_data: dict, db: Session = Depends(get_db_session)):
    """Create a dependency relationship between techniques"""
    try:
        technique = db.query(Technique).filter(Technique.id == dep_data["technique_id"]).first()
        prerequisite = db.query(Technique).filter(Technique.id == dep_data["prerequisite_technique_id"]).first()
        
        if not technique:
            raise HTTPException(status_code=404, detail="Technique not found")
        if not prerequisite:
            raise HTTPException(status_code=404, detail="Prerequisite technique not found")
        
        dep = TechniqueDependency(**dep_data)
        db.add(dep)
        db.commit()
        db.refresh(dep)
        return dep
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/technique-dependencies/", response_model=List[TechniqueDependency])
async def get_technique_dependencies(db: Session = Depends(get_db_session)):
    """Get all technique dependencies"""
    return db.query(TechniqueDependency).all()


# ========================================
# Reset/Initialize Database Endpoint
# ========================================

@app.post("/reset-database/")
async def reset_database():
    """Reset database and reinitialize with seed data (development only!)"""
    import sys
    if sys.argv[1:2] != ["--dev"] or not input("Warning: This will delete all data. Continue? [y/N]: ").lower().startswith('y'):
        raise HTTPException(status_code=403, detail="Operation cancelled")
    
    init_db()
    
    from seeds.run_seed import load_seed_data
    db = SessionLocal()
    try:
        load_seed_data(db)
        return {"message": "Database reset and seeded successfully"}
    finally:
        db.close()


# ========================================
# Stats Endpoint
# ========================================

@app.get("/stats")
async def get_stats(db: Session = Depends(get_db_session)):
    """Get database statistics"""
    return {
        "positions_count": db.query(Position).count(),
        "techniques_count": db.query(Technique).count(),
        "resources_count": db.query(Resource).count(),
        "links_count": db.query(TechniqueLink).count(),
        "position_deps_count": db.query(PositionDependency).count(),
        "technique_deps_count": db.query(TechniqueDependency).count()
    }


# Initialize database on startup
@app.on_event("startup")
async def on_startup():
    print("Starting BJJ Knowledge Graph API...")
    # Don't auto-initialize - let user control seeding
    
    return {"message": "API started successfully"}
