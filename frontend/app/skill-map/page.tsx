"use client"

import { useEffect, useState } from 'react'
import Link from 'next/link'
import axios from 'axios'

interface Position {
  id: number
  name: string
  description: string
  video_url?: string
}

interface Category {
  id: number
  name: string
  techniques_count: number
}

export default function SkillMapPage() {
  const [categories, setCategories] = useState<Category[]>([])
  const [selectedCategory, setSelectedCategory] = useState<string | null>(null)
  const [positions, setPositions] = useState<Position[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Fetch all positions and categories from API
    axios.get('http://localhost:8000/positions/')
      .then(res => {
        setPositions(res.data)
        
        // Create category structure from position names
        const posNames = res.data.map((p: any) => p.name).join(', ')
        
        if (posNames.includes('Guard')) {
          setCategories([
            { id: 1, name: 'Guards', techniques_count: 5 },
            { id: 2, name: 'Passes', techniques_count: 3 }
          ])
        }
      })
      .catch(err => console.error(err))
      .finally(() => setLoading(false))

    // Fetch categories separately
    axios.get('http://localhost:8000/categories/')
      .then(res => setCategories(res.data))
      .catch(err => console.error(err))
  }, [])

  const handleCategoryClick = (categoryName: string) => {
    setSelectedCategory(categoryName)
    // Filter positions by category
    const filtered = positions.filter(p => 
      p.name.includes(categoryName.toLowerCase())
    )
    setPositions(filtered)
  }

  const handlePositionClick = (position: Position) => {
    // Navigate to position details page or modal
    window.open(`${process.env.NEXT_PUBLIC_API_URL}/positions/${position.id}`, '_blank')
  }

  if (loading) return <div className="min-h-screen flex items-center justify-center">Loading skill map...</div>

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 text-white">
      {/* Map Header */}
      <header className="bg-black/30 backdrop-blur-lg p-6 sticky top-0 z-50 border-b border-white/10">
        <div className="max-w-7xl mx-auto flex justify-between items-center">
          <h1 className="text-4xl font-bold text-green-400 flex items-center gap-3">
            🗺️ BJJ Skill Map
          </h1>
          
          {/* Category Filter */}
          {categories.length > 0 && (
            <div className="flex flex-wrap gap-2">
              {categories.map(cat => (
                <button
                  key={cat.id}
                  onClick={() => handleCategoryClick(cat.name)}
                  className={`px-4 py-2 rounded-lg font-semibold transition-all ${
                    selectedCategory === cat.name
                      ? 'bg-green-600 text-white'
                      : 'bg-white/10 hover:bg-white/20'
                  }`}
                >
                  {cat.name} ({cat.techniques_count})
                </button>
              ))}
            </div>
          )}
        </div>
      </header>

      {/* Interactive Map Visualization */}
      <div className="max-w-7xl mx-auto p-6">
        <div className="grid lg:grid-cols-2 gap-6 mt-8">
          
          {/* Left Column - Position Nodes */}
          <div className="space-y-4">
            {positions.map(pos => (
              <button
                key={pos.id}
                onClick={() => handlePositionClick(pos)}
                className={`w-full p-6 rounded-xl border transition-all text-left group ${
                  selectedCategory 
                    ? 'bg-white/5 hover:bg-white/10' 
                    : 'bg-gradient-to-r from-green-900/40 to-blue-900/40 hover:from-green-800/60 hover:to-blue-800/60 border-green-500/30 hover:border-green-400'
                }`}
              >
                <h3 className="text-2xl font-bold text-yellow-300 mb-2 group-hover:text-yellow-200">
                  {pos.name}
                </h3>
                
                <p className="text-gray-300 mb-4 line-clamp-2">
                  {pos.description || 'No description available'}
                </p>

                {/* Connection Indicators */}
                <div className="flex items-center justify-between text-sm text-gray-400">
                  <span className="bg-black/30 px-3 py-1 rounded-full">
                    📖 {pos.techniques?.length || 0} techniques
                  </span>
                  
                  {/* Show entry/dependency links */}
                  <div className="flex items-center gap-2">
                    <span className="text-green-400">🔗</span>
                    <span>Entries from other positions</span>
                  </div>
                </div>
              </button>
            ))}
          </div>

          {/* Right Column - Position Detail Panel */}
          <div className="bg-black/20 backdrop-blur-lg rounded-2xl p-6 border border-white/10">
            <h2 className="text-xl font-bold text-green-400 mb-4">Position Details</h2>

            {selectedCategory && positions.length > 0 ? (
              <div className="space-y-6">
                {/* Selected Position Info */}
                <div>
                  <h3 className="text-3xl font-bold text-yellow-300 mb-3">
                    {positions[0].name}
                  </h3>
                  
                  <p className="text-gray-300 mb-4">{positions[0].description}</p>

                  {/* Video Tutorial */}
                  {positions[0].video_url && (
                    <div className="bg-red-900/20 border border-red-500/30 rounded-lg p-4">
                      <h4 className="font-bold text-red-300 mb-2">🎥 Free Instructional:</h4>
                      <a 
                        href={positions[0].video_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="text-blue-400 hover:text-blue-300 flex items-center gap-2"
                      >
                        ▶️ Watch on YouTube
                      </a>
                    </div>
                  )}

                  {/* Related Techniques */}
                  <div>
                    <h4 className="font-bold text-green-300 mb-3">🎯 Associated Techniques:</h4>
                    <ul className="space-y-2">
                      {(positions[0].techniques || []).map((tech: any) => (
                        <li key={tech.id} className="flex justify-between items-center bg-white/5 p-3 rounded-lg">
                          <span className="font-medium">{tech.name}</span>
                          <Link 
                            href={`/technique/${tech.id}`}
                            className="text-sm text-green-400 hover:text-green-300"
                          >
                            View Details →
                          </Link>
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              </div>
            ) : (
              <div className="text-center text-gray-400">
                <p>Select a position to view details</p>
                <p className="text-sm mt-2">Click on any position node to see its techniques, video tutorials, and connections</p>
              </div>
            )}
          </div>
        </div>

        {/* Connection Map Visualization (Simplified for now) */}
        <div className="mt-12 bg-black/20 backdrop-blur-lg rounded-2xl p-6 border border-white/10">
          <h2 className="text-xl font-bold text-green-400 mb-4 text-center">🔗 Position Connections Map</h2>
          
          <div className="grid md:grid-cols-3 gap-4 max-w-5xl mx-auto">
            {positions.slice(0, 6).map(pos => (
              <div 
                key={pos.id}
                onClick={() => handlePositionClick(pos)}
                className="bg-white/5 hover:bg-green-900/30 p-4 rounded-xl cursor-pointer transition-all border border-white/10 hover:border-green-500"
              >
                <h4 className="font-bold text-yellow-300 mb-2">{pos.name}</h4>
                <p className="text-sm text-gray-400">Click to expand connections</p>
              </div>
            ))}
          </div>

          <p className="text-center text-gray-500 mt-6 text-sm">
            Click positions to see entry routes and dependency relationships
          </p>
        </div>
      </div>
    </main>
  )
}
