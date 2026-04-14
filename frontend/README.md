# BJJ Knowledge Graph Frontend

Next.js + React frontend for the BJJ knowledge graph application.

## Quick Start

```bash
cd /home/vboxuser/.openclaw/workspace/Project1-docs/frontend
npm install
npm run dev
```

Then open http://localhost:3000 in your browser.

## Features

- 🎯 Smart technique recommendations
- 📊 Progress tracking dashboard  
- 🔗 Knowledge graph visualization
- 🥋 BJJ-specific UI theming

## Tech Stack

- Next.js 14 (App Router)
- React 18
- Tailwind CSS 3
- Chakra UI components
- Zustand state management
- TanStack Query for server state

## Available Scripts

```bash
npm run dev      # Start development server (port 3000)
npm run build    # Build for production
npm run start    # Start production server
npm run lint     # Run linter
```

## Pages

- `/` - Landing page with quick navigation
- `/positions` - Browse all BJJ positions
- `/profile` - User profile (coming soon)

## Development Tips

1. Make sure the backend API is running on port 8000
2. Check browser console for any errors
3. Use http://localhost:8000/docs to test API endpoints

## Production Deployment

```bash
npm run build
npm start
```

Or deploy to Vercel/Netlify directly (they support Next.js out of the box).

---

Built with ❤️ for BJJ practitioners
