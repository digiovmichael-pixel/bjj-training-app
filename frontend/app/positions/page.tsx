"use client"

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'

interface Position {
  id: number
  name: string
  description: string
}

export default function PositionsPage() {
  const router = useRouter()
  const [positions, setPositions] = useState<Position[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Fetch positions from API
    fetch('http://localhost:8000/positions/')
      .then(res => res.json())
      .then(data => {
        setPositions(data)
        setLoading(false)
      })
      .catch(err => console.error(err))
  }, [])

  if (loading) return <div className="min-h-screen flex items-center justify-center">Loading...</div>

  return (
    <main className="min-h-screen bg-gray-900 text-white p-8">
      <div className="container mx-auto max-w-5xl">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-4xl font-bold text-green-400">📍 Positions</h1>
          <button 
            onClick={() => router.back()}
            className="px-4 py-2 bg-gray-700 rounded hover:bg-gray-600 transition-colors"
          >
            ← Back
          </button>
        </div>

        {/* Positions Grid */}
        <div className="grid md:grid-cols-2 gap-6">
          {positions.map(pos => (
            <div key={pos.id} className="bg-gray-800 rounded-xl p-6 hover:bg-gray-750 transition-all border-l-4 border-green-500 shadow-lg hover:shadow-xl">
              <h2 className="text-2xl font-bold text-yellow-300 mb-2">{pos.name}</h2>
              <p className="text-gray-300 mb-4">{pos.description || 'No description available'}</p>
              
              <div className="flex flex-wrap gap-2 mt-4">
                <span className="bg-blue-600/20 text-blue-300 px-3 py-1 rounded-full text-sm">
                  Techniques: {pos.techniques?.length || 0}
                </span>
              </div>

              <button 
                onClick={() => router.push(`/positions/${pos.id}`)}
                className="mt-4 w-full bg-green-600 hover:bg-green-500 text-white py-2 rounded transition-colors"
              >
                View Details →
              </button>
            </div>
          ))}
        </div>
      </div>
    </main>
  )
}
