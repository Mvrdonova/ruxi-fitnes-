'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import axios from 'axios'
import Link from 'next/link'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

interface User {
  id: number
  email: string
  full_name: string
  age: number
  weight: number
  height: number
  fitness_goals: string
  budget: number
}

export default function DashboardPage() {
  const router = useRouter()
  const [user, setUser] = useState<User | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchUserData()
  }, [])

  const fetchUserData = async () => {
    const token = localStorage.getItem('access_token')
    if (!token) {
      router.push('/login')
      return
    }

    try {
      const response = await axios.get(`${API_URL}/me`, {
        headers: { Authorization: `Bearer ${token}` }
      })
      setUser(response.data)
    } catch (error) {
      localStorage.removeItem('access_token')
      router.push('/login')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('access_token')
    router.push('/')
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-sm">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-primary-600">AI Fitness Coach</h1>
          <div className="space-x-4">
            <Link href="/dashboard" className="text-gray-700 hover:text-primary-600">
              Dashboard
            </Link>
            <Link href="/workouts" className="text-gray-700 hover:text-primary-600">
              Workouts
            </Link>
            <Link href="/nutrition" className="text-gray-700 hover:text-primary-600">
              Nutrition
            </Link>
            <Link href="/progress" className="text-gray-700 hover:text-primary-600">
              Progress
            </Link>
            <Link href="/budget" className="text-gray-700 hover:text-primary-600">
              Budget
            </Link>
            <button
              onClick={handleLogout}
              className="text-gray-700 hover:text-primary-600"
            >
              Logout
            </button>
          </div>
        </div>
      </nav>

      <div className="container mx-auto px-4 py-8">
        <div className="mb-8">
          <h2 className="text-3xl font-bold mb-2">Welcome back, {user?.full_name || user?.email}!</h2>
          <p className="text-gray-600">Here's your fitness overview</p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-semibold mb-2">Weight</h3>
            <p className="text-3xl font-bold text-primary-600">
              {user?.weight ? `${user.weight} kg` : 'N/A'}
            </p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-semibold mb-2">Height</h3>
            <p className="text-3xl font-bold text-primary-600">
              {user?.height ? `${user.height} cm` : 'N/A'}
            </p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-semibold mb-2">Monthly Budget</h3>
            <p className="text-3xl font-bold text-primary-600">
              {user?.budget ? `$${user.budget}` : 'N/A'}
            </p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-semibold mb-2">Goals</h3>
            <p className="text-sm text-gray-600">
              {user?.fitness_goals || 'Not set'}
            </p>
          </div>
        </div>

        <div className="grid md:grid-cols-2 gap-6">
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-xl font-semibold mb-4">Quick Actions</h3>
            <div className="space-y-3">
              <Link
                href="/workouts"
                className="block w-full bg-primary-600 text-white text-center py-3 rounded-lg hover:bg-primary-700 transition"
              >
                View Workout Plans
              </Link>
              <Link
                href="/nutrition"
                className="block w-full bg-primary-600 text-white text-center py-3 rounded-lg hover:bg-primary-700 transition"
              >
                View Nutrition Plans
              </Link>
              <Link
                href="/progress"
                className="block w-full bg-primary-600 text-white text-center py-3 rounded-lg hover:bg-primary-700 transition"
              >
                Track Progress
              </Link>
              <Link
                href="/budget"
                className="block w-full bg-primary-600 text-white text-center py-3 rounded-lg hover:bg-primary-700 transition"
              >
                Budget Analysis
              </Link>
            </div>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-xl font-semibold mb-4">AI Coach Chat</h3>
            <p className="text-gray-600 mb-4">
              Ask your AI coach anything about fitness, nutrition, or budget!
            </p>
            <Link
              href="/chat"
              className="block w-full bg-green-600 text-white text-center py-3 rounded-lg hover:bg-green-700 transition"
            >
              Open Chat
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}

