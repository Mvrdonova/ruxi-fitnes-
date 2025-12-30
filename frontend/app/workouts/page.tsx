'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import api from '@/lib/api'

interface WorkoutPlan {
  id: number
  plan_name: string
  exercises: any[]
  duration_weeks: number
  difficulty_level: string
}

export default function WorkoutsPage() {
  const router = useRouter()
  const [plans, setPlans] = useState<WorkoutPlan[]>([])
  const [loading, setLoading] = useState(true)
  const [creating, setCreating] = useState(false)

  useEffect(() => {
    fetchPlans()
  }, [])

  const fetchPlans = async () => {
    try {
      const response = await api.get('/workout-plans')
      setPlans(response.data)
    } catch (error) {
      console.error('Failed to fetch workout plans:', error)
    } finally {
      setLoading(false)
    }
  }

  const createPlan = async () => {
    setCreating(true)
    try {
      const response = await api.post('/workout-plans', {
        plan_name: 'AI Generated Plan'
      })
      await fetchPlans()
    } catch (error) {
      console.error('Failed to create workout plan:', error)
    } finally {
      setCreating(false)
    }
  }

  if (loading) {
    return <div className="min-h-screen flex items-center justify-center">Loading...</div>
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-bold">Workout Plans</h1>
          <button
            onClick={createPlan}
            disabled={creating}
            className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50"
          >
            {creating ? 'Generating...' : 'Generate New Plan'}
          </button>
        </div>

        {plans.length === 0 ? (
          <div className="bg-white rounded-lg shadow p-8 text-center">
            <p className="text-gray-600 mb-4">No workout plans yet.</p>
            <button
              onClick={createPlan}
              className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700"
            >
              Create Your First Plan
            </button>
          </div>
        ) : (
          <div className="grid md:grid-cols-2 gap-6">
            {plans.map((plan) => (
              <div key={plan.id} className="bg-white rounded-lg shadow p-6">
                <h2 className="text-2xl font-semibold mb-2">{plan.plan_name}</h2>
                <p className="text-gray-600 mb-4">
                  {plan.duration_weeks} weeks • {plan.difficulty_level}
                </p>
                <div className="space-y-2">
                  {plan.exercises?.slice(0, 3).map((exercise: any, idx: number) => (
                    <div key={idx} className="text-sm">
                      <strong>{exercise.workout_name || `Day ${exercise.day}`}:</strong>
                      {exercise.exercises?.slice(0, 2).map((ex: any, i: number) => (
                        <span key={i} className="ml-2">{ex.name}</span>
                      ))}
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

