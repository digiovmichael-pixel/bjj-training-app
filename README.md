# 🥋 BJJ Training Intelligence Application

A comprehensive Brazilian Jiu-Jitsu training tracker, skill map, and progression guide that helps practitioners systematically record training, track proficiency in techniques, and receive intelligent recommendations for what to study next.

## 🎯 Features

### Core Functionality
- ✅ **Training Session Logging** - Record classes, sparring, drilling with rich journaling
- ✅ **Skill Tree Knowledge Graph** - Visual map of BJJ positions → techniques → dependencies
- ✅ **Proficiency Tracking (8 Levels)** - From "not started" to "teaching level"
- ✅ **Intelligent Recommendations** - AI-powered suggestions based on your training history
- ✅ **Weakness Detection** - Automatically identify neglected areas and problem spots
- ✅ **Resource Library** - Curated free instructional videos for every technique
- ✅ **Progress Dashboard** - See what you've learned, what to study next, patterns over time

### Technical Architecture
- **Backend:** Python FastAPI with SQLAlchemy ORM
- **Database:** SQLite (dev) → PostgreSQL (production ready)
- **Frontend:** Next.js 14 + React + Tailwind CSS
- **State Management:** Zustand + TanStack Query
- **API Documentation:** Auto-generated OpenAPI docs at `/docs`

## 📦 Quick Start

### Step 1: Install Dependencies

```bash
# Backend
cd /home/vboxuser/.openclaw/workspace/Project1-docs/backend
pip install -r requirements.txt

# Frontend (optional, for web interface)
cd ../frontend
npm install
```

### Step 2: Initialize Database

```bash
cd backend
python scripts/init_bjj_app.py
```

This will:
- Create all database tables
- Seed positions and techniques
- Create sample users for testing

### Step 3: Start the Backend API

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Visit http://localhost:8000/docs to see all API endpoints.

### Step 4: (Optional) Start Frontend

```bash
cd ../frontend
npm run dev
```

Then open http://localhost:3000 in your browser.

## 🏗️ Project Structure

```
Project1-docs/
├── backend/
│   ├── main.py                    # FastAPI app with all endpoints
│   ├── models.py                  # Core SQLAlchemy entities
│   ├── database.py                # DB connection & session factory
│   ├── users.py                   # User profile & proficiency models
│   ├── requirements.txt           # Python dependencies
│   ├── seeds/
│   │   ├── run_seed.py           # Seed data loader
│   │   ├── seed_data.json        # Positions, techniques, resources
│   │   └── bjj_knowledge_data.json  # Full BJJ knowledge graph
│   └── scripts/
│       ├── init_bjj_app.py       # One-shot initialization
│       └── cleanup_rolecraft.sh  # Cron job cleanup script
├── frontend/
│   ├── package.json               # Node dependencies
│   ├── next.config.js             # Next.js configuration
│   ├── app/
│   │   ├── page.tsx              # Landing page
│   │   ├── positions/            # Positions listing page
│   │   └── profile/              # User profile (coming soon)
│   └── README.md                  # Frontend documentation
├── scripts/
│   ├── bjj-dev-cron-setup.sh     # Cron setup script
│   └── cleanup_rolecraft.sh      # Remove old cron jobs
├── README.md                      # This file
└── .gitignore

## 🎓 Proficiency Levels (8-Point Scale)

1. **not_started** - Haven't seen this technique yet
2. **aware** - Know I can learn it
3. **drilled_once_or_twice** - Seen in class, maybe drilled once/twice
4. **can_drill** - Can perform in drilling setting consistently
5. **occasional_success** - Can hit in live rolling occasionally
6. **consistently_hitting** - Hit consistently in live rolling
7. **highly_proficient** - Mastered, could potentially teach it
8. **teaching_level** - Teaching others, fully expert

The app automatically suggests proficiency changes based on:
- Training frequency
- Logged successes/failures
- Recent usage patterns

## 📊 API Endpoints Overview

### Core Entities

**Positions**
- `GET /positions/` - List all BJJ positions (Guard, Mount, etc.)
- `POST /positions/` - Create new position
- `GET /positions/{id}/techniques/` - Get techniques for a position

**Techniques**
- `GET /techniques/` - List all techniques with pagination
- `POST /techniques/` - Create new technique
- `PUT /techniques/{id}` - Update technique (add video tutorials, notes)
- `DELETE /techniques/{id}` - Delete and cleanup

**User Techniques** (Proficiency Tracking)
- `GET /user-techniques?user_id=X` - Get user's proficiency map
- `POST /user-techniques/` - Update or create proficiency entry
  ```json
  {
    "user_id": 1,
    "technique_id": 5,
    "proficiency_level": "can_drill",
    "success_rate_percent": 75.0,
    "total_times_practiced": 20,
    "times_used_in_rolling": 8,
    "notes": "Working on entry angle"
  }
  ```

**Training Sessions**
- `POST /sessions/` - Log a training session
  ```json
  {
    "user_id": 1,
    "session_type": "sparring",
    "location": "Main Dojo",
    "techniques_covered": ["Triangle Choke", "Armbar"],
    "what_learned": "New triangle entry from half guard",
    "what_failed": "Kept getting rolled through guard pass"
  }
  ```

**Recommendations Engine**
- `GET /recommendations/next?user_id=X&domain=guards` - What should I learn next in this category?
- `POST /recommendations/improve-weaknesses` - Get list of neglected techniques
- `GET /recommendations/videos?technique_id=X` - Free instructional videos

## 🎨 Frontend Pages

**Landing Page (`/`)**
- Hero section with quick stats
- Navigation to positions, profile, settings
- Recent activity summary

**Positions Page (`/positions`)**
- Grid view of all BJJ positions
- Filter by category (Guards, Passes, Submissions, etc.)
- Click into position → see techniques

**Profile Page (`/profile`)** (Coming Soon)
- Technique proficiency tree visualization
- Training history timeline
- Weakness heatmap
- Study recommendations

## 🔧 Development Workflow

### For Collaborative Development (Quantas + Archie)

```bash
# Clone repository
git clone git@github.com:your-username/bjj-training-app.git
cd bjj-training-app

# Pull changes from other agent
git pull origin archie/bjj-overwrite --allow-unrelated-histories

# Create review branch
git checkout -b quantas/improvements

# Make your enhancements, test, and commit
git add .
git commit -m "Add improved training session UI"

# Push and create PR
git push origin quantas/improvements
```

### Cron Job Setup (24/7 Development)

```bash
# Edit crontab to run hourly
crontab -e

# Add every hour at minute 0:
0 * * * * /home/vboxuser/.openclaw/workspace/Project1-docs/scripts/bjj-dev-task.sh >> /tmp/bjj-dev.log 2>&1
```

### Environment Variables (`.env`)

Create a `.env` file in `backend/`:

```env
DATABASE_URL=sqlite:///./bjj_knowledge_graph.db
DEBUG=true
CORS_ORIGINS=http://localhost:3000,http://localhost:8000
SECRET_KEY=your-secret-key-here
API_DOCUMENTATION_URL=http://localhost:8000/docs
```

## 📈 Metrics the App Tracks

- Total sessions logged
- Techniques mastered (teaching level)
- Most practiced positions
- Techniques needing review (>30 days since practice)
- Success rates by technique
- Training consistency patterns
- Time spent in each proficiency level

## 🔍 Search & Filter

Users can search for:
- Techniques by name
- Positions by category
- "Neglected areas" (haven't practiced in >2 weeks)
- "Weaknesses" (low success rate in rolling)

Example search query:
```json
{
  "query": "triangle",
  "domain": "guards",
  "proficiency_filter": ["can_drill", "aware"]  # Show what to learn next
}
```

## 📚 Resource Integration

Each technique can have:
- Primary video tutorial (YouTube link)
- Secondary resources (alternatives)
- Written guides/PDFs
- Drills specific to that technique

Resources are curated from free sources like:
- YouTube BJJ channels
- Gracie Barra instructional videos  
- UFC Technique Breakdowns
- Jiu-Jitsu Reference library

## 🎯 Next Steps Roadmap

**Phase 1** ✅ - Backend API foundation
- Position/technique CRUD
- User profiles
- Proficiency tracking models

**Phase 2** 🚧 - Training journal features
- Session logging with rich fields
- Success/failure analytics
- Pattern detection

**Phase 3** 🚧 - Knowledge graph enhancements
- Dependency relationships between techniques
- Recommended progression paths
- Visual skill tree map

**Phase 4** 🚧 - Frontend polish
- Responsive design
- Real-time proficiency updates
- Mobile-friendly UI

## 📝 License

MIT License - Feel free to use and modify!

Built with ❤️ for BJJ practitioners everywhere

---

Need help? Check the API docs at http://localhost:8000/docs or see the GitHub issues.
