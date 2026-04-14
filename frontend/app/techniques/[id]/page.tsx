"use client"

import { useEffect, useState } from 'react'
import { useParams, useRouter } from 'next/navigation'
import axios from 'axios'

interface Technique {
  id: number
  name: string
  description?: string
  position_id: number
}

interface Position {
  id: number
  name: string
}

export default function TechniqueDetailPage() {
  const params = useParams()
  const router = useRouter()
  const techniqueId = parseInt(params.id as string)
  
  const [technique, setTechnique] = useState<Technique | null>(null)
  const [position, setPosition] = useState<Position | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Fetch technique data from API
    axios.get(`http://localhost:8000/techniques/${techniqueId}`)
      .then(res => {
        setTechnique(res.data)
        
        // Fetch associated position
        axios.get(`http://localhost:8000/positions/${res.data.position_id}`)
          .then(posRes => {
            setPosition(posRes.data)
          })
      })
      .catch(err => console.error(err))
      .finally(() => setLoading(false))

    // Fetch video resources for this technique
    axios.get(`http://localhost:8000/resources/technique/${techniqueId}`)
      .then(res => {
        if (res.data && res.data.length > 0) {
          // Set the first resource as primary video
          setTechnique(prev => prev ? ({
            ...prev,
            video_url: res.data[0].url
          }) : null)
        }
      })
      .catch(err => console.error("No resources found:", err))
  }, [techniqueId])

  const handleBackClick = () => {
    router.push('/skill-map')
  }

  if (loading || !technique) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-900 to-slate-800 text-white">
        <div>Loading technique...</div>
      </div>
    )
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 text-white p-6">
      {/* Header with Back Button */}
      <header className="max-w-4xl mx-auto mb-8 flex items-center gap-4">
        <button 
          onClick={handleBackClick}
          className="px-4 py-2 bg-white/10 hover:bg-white/20 rounded-lg transition-colors text-white font-semibold"
        >
          ← Back to Skill Map
        </button>

        <h1 className="text-4xl font-bold text-green-400 flex-1">
          {technique.name}
        </h1>

        <span className={`px-4 py-2 rounded-lg ${
          technique.difficulty === 'beginner' ? 'bg-blue-600' :
          technique.difficulty === 'intermediate' ? 'bg-yellow-600' :
          'bg-red-600'
        }`}>
          {technique.difficulty || 'Advanced'}
        </span>
      </header>

      {/* Main Content */}
      <div className="max-w-4xl mx-auto grid md:grid-cols-2 gap-6">
        
        {/* Left Column - Technique Info */}
        <div className="bg-black/20 backdrop-blur-lg rounded-2xl p-6 border border-white/10">
          <h2 className="text-xl font-bold text-green-300 mb-4">📖 About</h2>
          
          <p className="text-gray-300 mb-6 leading-relaxed">
            {technique.description || 'No description available for this technique yet. Ask your instructor!'}
          </p>

          {/* Key Points */}
          <div className="space-y-4">
            <h3 className="font-bold text-green-300">🎯 Key Points:</h3>
            <ul className="space-y-2 text-gray-300">
              {position && (
                <>
                  <li><strong>Position:</strong> {position.name}</li>
                  <li>Focus on proper body positioning and alignment</li>
                  <li>Practice in drilling before attempting in sparring</li>
                  <li>Common mistakes: poor posture, rushed execution</li>
                </>
              )}
            </ul>

            {/* Proficiency Level (if user logged) */}
            {userProficiency && (
              <div className="mt-6 bg-blue-900/20 border border-blue-500/30 p-4 rounded-lg">
                <h4 className="font-bold text-blue-300 mb-2">🎓 Your Proficiency:</h4>
                <div className="flex items-center justify-between mb-2">
                  <span>{userProficiency.level}</span>
                  <span>{userProficiency.percentage}%</span>
                </div>
                <div className="w-full bg-gray-700 rounded-full h-3">
                  <div 
                    className="bg-green-500 h-3 rounded-full transition-all"
                    style={{ width: `${userProficiency.percentage}%` }}
                  ></div>
                </div>
              </div>
            )}
          </div>

          {/* Resource Links */}
          <div className="mt-8">
            <h3 className="font-bold text-green-300 mb-3">📚 Learning Resources:</h3>
            <div className="space-y-2">
              {technique.video_url && (
                <a 
                  href={technique.video_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center gap-3 bg-red-900/20 hover:bg-red-900/40 border border-red-500/30 p-3 rounded-lg transition-all w-fit"
                >
                  <span className="text-2xl">▶️</span>
                  <div>
                    <p className="font-semibold text-red-300">Watch Tutorial Video</p>
                    <p className="text-sm text-gray-400 truncate max-w-xs">{technique.video_url}</p>
                  </div>
                </a>
              )}

              {technique.article_url && (
                <a 
                  href={technique.article_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center gap-3 bg-blue-900/20 hover:bg-blue-900/40 border border-blue-500/30 p-3 rounded-lg transition-all w-fit"
                >
                  <span className="text-2xl">📄</span>
                  <div>
                    <p className="font-semibold text-blue-300">Read Article/Guide</p>
                    <p className="text-sm text-gray-400 truncate max-w-xs">{technique.article_url}</p>
                  </div>
                </a>
              )}
            </div>
          </div>
        </div>

        {/* Right Column - Related Techniques & Next Steps */}
        <div className="space-y-6">
          
          {/* Technique Tree Navigation */}
          <div className="bg-black/20 backdrop-blur-lg rounded-2xl p-6 border border-white/10">
            <h2 className="text-xl font-bold text-green-300 mb-4">🔗 Related Techniques</h2>
            
            <div className="space-y-3">
              {/* Previous technique (prerequisite) */}
              {technique.previous_technique && (
                <a 
                  href={`/techniques/${technique.previous_technique.id}`}
                  className="block bg-white/5 hover:bg-green-900/40 p-4 rounded-lg transition-all text-left border-l-4 border-blue-500"
                >
                  <span className="text-blue-400">←</span>
                  <span className="font-bold ml-2">{technique.previous_technique.name}</span>
                </a>
              )}

              {/* Next technique (advanced) */}
              {technique.next_technique && (
                <a 
                  href={`/techniques/${technique.next_technique.id}`}
                  className="block bg-white/5 hover:bg-green-900/40 p-4 rounded-lg transition-all text-left border-r-4 border-red-500"
                >
                  <span className="font-bold mr-2">{technique.next_technique.name}</span>
                  <span className="text-red-400">→</span>
                </a>
              )}

              {/* Same-level alternatives */}
              {technique.alternative_techniques && technique.alternative_techniques.length > 0 && (
                <div className="mt-4">
                  <h3 className="font-bold text-green-400 mb-2">🔄 Alternatives:</h3>
                  <div className="space-y-2">
                    {technique.alternative_techniques.map((alt: any) => (
                      <a 
                        key={alt.id}
                        href={`/techniques/${alt.id}`}
                        className="block bg-white/5 hover:bg-green-900/40 p-3 rounded-lg transition-all text-left"
                      >
                        <span className="text-sm">{alt.name}</span>
                      </a>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Training Notes Section */}
          <div className="bg-black/20 backdrop-blur-lg rounded-2xl p-6 border border-white/10">
            <h2 className="text-xl font-bold text-green-300 mb-4">📝 Your Training Notes</h2>
            
            <textarea 
              className="w-full h-32 bg-black/30 border border-white/10 rounded-lg p-4 text-gray-300 placeholder-gray-500 focus:outline-none focus:border-green-500"
              placeholder="Record what worked, what failed, and your reflections after training with this technique..."
            />
            
            <button className="mt-3 w-full bg-green-600 hover:bg-green-500 text-white py-2 rounded-lg font-semibold">
              Save Notes
            </button>
          </div>

        </div>
      </div>
    </main>
  )
}
