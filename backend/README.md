# BJJ Knowledge Graph Backend

FastAPI backend for a Brazilian Jiu-Jitsu knowledge graph application.

## Tech Stack

- **Framework:** FastAPI (Python)
- **Database:** SQLite → PostgreSQL ready
- **ORM:** SQLAlchemy
- **Validation:** Pydantic

## Features

✅ Complete CRUD endpoints for positions, techniques, and resources  
✅ Knowledge graph relationships (links, dependencies)  
✅ RESTful API with auto-generated OpenAPI docs  
✅ CORS support  
✅ Health check endpoint  
✅ Seed data for quick setup  

## Quick Start (Development)

### 1. Prerequisites

- Python 3.9+
- pip

### 2. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.env` file in the `backend/` directory:

```env
DATABASE_URL=sqlite:///./bjj_knowledge_graph.db
# Or for PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost/bjj_db
```

### 4. Initialize Database & Seed Data

```bash
python seeds/run_seed.py
```

This will create the SQLite database and populate it with sample BJJ data.

### 5. Run the API Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 6. Access the API

- **API Documentation:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **Health Check:** http://localhost:8000/health

## Database Schema

The application uses these SQLAlchemy models:

### Core Entities

1. **Position** - Gracie Barra BJJ positions (Guard, Mount, etc.)
2. **Technique** - BJJ techniques and movements
3. **Resource** - Training resources (videos, articles, equipment)

### Relationship Tables

4. **TechniqueLink** - Links between techniques (transitions)
5. **PositionDependency** - Positions that depend on other positions
6. **TechniqueDependency** - Techniques that require prerequisite techniques

## API Endpoints

### Positions

- `GET /positions/` - List all positions
- `GET /positions/{id}` - Get specific position
- `POST /positions/` - Create new position
- `PUT /positions/{id}` - Update position
- `DELETE /positions/{id}` - Delete position
- `GET /positions/{id}/techniques/` - Get techniques for a position

### Techniques

- `GET /techniques/` - List all techniques (with pagination)
- `GET /techniques/{id}` - Get specific technique
- `POST /techniques/` - Create new technique
- `PUT /techniques/{id}` - Update technique
- `DELETE /techniques/{id}` - Delete technique

### Resources

- `GET /resources/` - List all resources
- `GET /resources/{id}` - Get specific resource
- `POST /resources/` - Create new resource
- `PUT /resources/{id}` - Update resource
- `DELETE /resources/{id}` - Delete resource

### Knowledge Graph Relationships

- `GET /technique-links/` - List technique transitions
- `POST /technique-links/` - Add technique link
- `GET /position-dependencies/` - Position prerequisites
- `POST /position-dependencies/` - Add position dependency
- `GET /technique-dependencies/` - Technique prerequisites
- `POST /technique-dependencies/` - Add technique dependency

### Utility Endpoints

- `GET /health` - Health check
- `GET /stats` - Database statistics
- `POST /reset-database/` - Reset and reseed database (development only)

## Production Deployment

### Switch to PostgreSQL

Update `.env`:

```env
DATABASE_URL=postgresql://user:password@localhost/bjj_knowledge_graph
```

### Add CORS Configuration

Modify `main.py` to restrict origins:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Your production domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Environment Variables for Production

```env
# Production settings
DATABASE_URL=postgresql://user:password@host/db
SECRET_KEY=your-secret-key
ALLOWED_ORIGINS=https://yourdomain.com
DEBUG=false
```

## Adding Seed Data

Edit `seeds/seed_data.json` to add more positions, techniques, and resources. Then run:

```bash
python seeds/run_seed.py
```

## Project Structure

```
backend/
├── main.py                    # FastAPI app with all endpoints
├── models.py                  # SQLAlchemy database models
├── database.py                # DB connection and session factory
├── requirements.txt           # Python dependencies
├── seeds/
│   ├── run_seed.py           # Seed data loader script
│   └── seed_data.json        # Initial BJJ knowledge data
└── README.md                  # This file
```

## Development Tips

1. **Hot Reloading:** Use `--reload` flag with uvicorn for auto-reload on code changes
2. **Database Migrations:** Consider using Alembic for schema migrations in production
3. **API Testing:** Use the `/docs` endpoint or tools like Postman/Insomnia
4. **Monitoring:** Add logging to production setup

## License

MIT License - Feel free to use and modify!

---

Built with ❤️ for BJJ enthusiasts
