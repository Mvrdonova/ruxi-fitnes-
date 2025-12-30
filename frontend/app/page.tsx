'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import axios from 'axios'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export default function Home() {
  const router = useRouter()
  const [isAuthenticated, setIsAuthenticated] = useState(false)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    checkAuth()
  }, [])

  const checkAuth = async () => {
    const token = localStorage.getItem('access_token')
    if (!token) {
      setLoading(false)
      return
    }

    try {
      const response = await axios.get(`${API_URL}/me`, {
        headers: { Authorization: `Bearer ${token}` }
      })
      if (response.data) {
        setIsAuthenticated(true)
        router.push('/dashboard')
      }
    } catch (error) {
      localStorage.removeItem('access_token')
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-16">
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-gray-900 mb-4">
            AI Personal Fitness Coach
          </h1>
          <p className="text-xl text-gray-600 mb-8">
            Your personalized fitness and wellness companion powered by AI
          </p>
        </div>

        <div className="max-w-4xl mx-auto grid md:grid-cols-2 gap-8 mb-12">
          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-2xl font-semibold mb-4">🎯 Personalized Plans</h2>
            <p className="text-gray-600">
              Get AI-generated workout routines and nutrition plans tailored to your goals, 
              fitness level, and budget.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-2xl font-semibold mb-4">📊 Progress Tracking</h2>
            <p className="text-gray-600">
              Monitor your workouts, weight, body composition, and see your progress 
              visualized with charts and analytics.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-2xl font-semibold mb-4">💰 Budget-Aware</h2>
            <p className="text-gray-600">
              Get cost-effective recommendations that fit your budget. Track spending 
              and discover affordable alternatives.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-2xl font-semibold mb-4">💬 AI Coaching</h2>
            <p className="text-gray-600">
              Chat with your AI coach anytime via web or Telegram. Get instant answers 
              to fitness and nutrition questions.
            </p>
          </div>
        </div>

        <div className="text-center">
          {!isAuthenticated ? (
            <div className="space-x-4">
              <button
                onClick={() => router.push('/login')}
                className="bg-primary-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-primary-700 transition"
              >
                Login
              </button>
              <button
                onClick={() => router.push('/register')}
                className="bg-white text-primary-600 px-8 py-3 rounded-lg font-semibold border-2 border-primary-600 hover:bg-primary-50 transition"
              >
                Register
              </button>
            </div>
          ) : (
            <button
              onClick={() => router.push('/dashboard')}
              className="bg-primary-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-primary-700 transition"
            >
              Go to Dashboard
            </button>
          )}
        </div>
      </div>
    </div>
  )
}

