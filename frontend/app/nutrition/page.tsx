'use client'

import { useState, useEffect } from 'react'
import api from '@/lib/api'

interface NutritionPlan {
  id: number
  plan_name: string
  daily_calories: number
  macros: {
    protein_grams?: number
    carbs_grams?: number
    fats_grams?: number
  }
  meals: any[]
}

export default function NutritionPage() {
  const [plans, setPlans] = useState<NutritionPlan[]>([])
  const [loading, setLoading] = useState(true)
  const [creating, setCreating] = useState(false)

  useEffect(() => {
    fetchPlans()
  }, [])

  const fetchPlans = async () => {
    try {
      const response = await api.get('/nutrition-plans')
      setPlans(response.data)
    } catch (error) {
      console.error('Failed to fetch nutrition plans:', error)
    } finally {
      setLoading(false)
    }
  }

  const createPlan = async () => {
    setCreating(true)
    try {
      await api.post('/nutrition-plans', {
        plan_name: 'AI Generated Nutrition Plan'
      })
      await fetchPlans()
    } catch (error) {
      console.error('Failed to create nutrition plan:', error)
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
          <h1 className="text-3xl font-bold">Nutrition Plans</h1>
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
            <p className="text-gray-600 mb-4">No nutrition plans yet.</p>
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
                <div className="mb-4">
                  <p className="text-lg font-semibold text-primary-600">
                    {plan.daily_calories} calories/day
                  </p>
                  <div className="mt-2 text-sm text-gray-600">
                    <p>Protein: {plan.macros?.protein_grams || 'N/A'}g</p>
                    <p>Carbs: {plan.macros?.carbs_grams || 'N/A'}g</p>
                    <p>Fats: {plan.macros?.fats_grams || 'N/A'}g</p>
                  </div>
                </div>
                <div className="space-y-2">
                  {plan.meals?.slice(0, 4).map((meal: any, idx: number) => (
                    <div key={idx} className="text-sm border-l-2 border-primary-500 pl-2">
                      <strong className="capitalize">{meal.meal_type}:</strong>
                      <span className="ml-2">{meal.calories} cal</span>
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

