"use client"

import { useState } from 'react'
import Link from 'next/link'
import { useRouter } from 'next/navigation'

export default function Home() {
  const router = useRouter()

  return (
    <main className="min-h-screen bg-gradient-to-br from-green-500 to-blue-600 text-white">
      {/* Hero Section */}
      <div className="container mx-auto px-4 py-16 text-center">
        <h1 className="text-6xl font-bold mb-4 animate-pulse">
          🥋 BJJ Knowledge Graph
        </h1>
        <p className="text-xl mb-8 max-w-2xl mx-auto">
          Master Brazilian Jiu-Jitsu techniques, track your progress, and get personalized recommendations powered by AI
        </p>

        {/* Quick Stats */}
        <div className="grid grid-cols-3 gap-4 max-w-4xl mx-auto mb-8">
          <div className="bg-white/10 backdrop-blur-lg rounded-xl p-6 hover:bg-white/20 transition-all cursor-pointer"
            onClick={() => router.push('/positions')}>
            <div className="text-4xl mb-2">📍</div>
            <h3 className="text-2xl font-semibold">Positions</h3>
          </div>
          <div className="bg-white/10 backdrop-blur-lg rounded-xl p-6 hover:bg-white/20 transition-all cursor-pointer"
            onClick={() => router.push('/techniques')}>
            <div className="text-4xl mb-2">⚡</div>
            <h3 className="text-2xl font-semibold">Techniques</h3>
          </div>
          <div className="bg-white/10 backdrop-blur-lg rounded-xl p-6 hover:bg-white/20 transition-all cursor-pointer"
            onClick={() => router.push('/profile')}>
            <div className="text-4xl mb-2">👤</div>
            <h3 className="text-2xl font-semibold">My Profile</h3>
          </div>
        </div>

        {/* CTA */}
        <Link href="/positions" className="inline-block bg-white text-green-600 px-8 py-4 rounded-full font-bold text-lg hover:bg-gray-100 transition-colors shadow-lg">
          Explore Techniques →
        </Link>
      </div>

      {/* Features */}
      <div className="bg-black/20 backdrop-blur-sm">
        <div className="container mx-auto px-4 py-12">
          <h2 className="text-3xl font-bold text-center mb-8">Features</h2>
          
          <div className="grid md:grid-cols-3 gap-6 max-w-5xl mx-auto">
            <div className="bg-white/5 backdrop-blur-md rounded-xl p-6 hover:bg-white/10 transition-all border border-white/10">
              <h3 className="text-2xl font-bold mb-3 text-yellow-300">🎯 Smart Recommendations</h3>
              <p className="text-gray-200">Get personalized technique suggestions based on your belt rank and training goals.</p>
            </div>

            <div className="bg-white/5 backdrop-blur-md rounded-xl p-6 hover:bg-white/10 transition-all border border-white/10">
              <h3 className="text-2xl font-bold mb-3 text-blue-300">📊 Progress Tracking</h3>
              <p className="text-gray-200">Track which techniques you've mastered, what you're learning, and your journey.</p>
            </div>

            <div className="bg-white/5 backdrop-blur-md rounded-xl p-6 hover:bg-white/10 transition-all border border-white/10">
              <h3 className="text-2xl font-bold mb-3 text-red-300">🔗 Knowledge Graph</h3>
              <p className="text-gray-200">Visualize how techniques connect and progress across different positions.</p>
            </div>
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="text-center py-6 text-white/70">
        <p>Built with ❤️ for BJJ practitioners everywhere</p>
      </footer>
    </main>
  )
}
