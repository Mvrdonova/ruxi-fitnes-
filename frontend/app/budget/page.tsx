'use client'

import { useState, useEffect } from 'react'
import api from '@/lib/api'

interface BudgetEntry {
  id: number
  category: string
  amount: number
  description?: string
  created_at: string
}

export default function BudgetPage() {
  const [entries, setEntries] = useState<BudgetEntry[]>([])
  const [analysis, setAnalysis] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const [showForm, setShowForm] = useState(false)
  const [formData, setFormData] = useState({
    category: '',
    amount: '',
    description: ''
  })

  useEffect(() => {
    fetchData()
  }, [])

  const fetchData = async () => {
    try {
      const [entriesRes, analysisRes] = await Promise.all([
        api.get('/budget'),
        api.get('/budget/analysis')
      ])
      setEntries(entriesRes.data)
      setAnalysis(analysisRes.data)
    } catch (error) {
      console.error('Failed to fetch budget data:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      await api.post('/budget', {
        category: formData.category,
        amount: parseFloat(formData.amount),
        description: formData.description || null
      })
      setFormData({ category: '', amount: '', description: '' })
      setShowForm(false)
      await fetchData()
    } catch (error) {
      console.error('Failed to create budget entry:', error)
    }
  }

  const totalSpent = entries.reduce((sum, entry) => sum + entry.amount, 0)

  if (loading) {
    return <div className="min-h-screen flex items-center justify-center">Loading...</div>
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-bold">Budget Analysis</h1>
          <button
            onClick={() => setShowForm(!showForm)}
            className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700"
          >
            {showForm ? 'Cancel' : 'Add Expense'}
          </button>
        </div>

        {showForm && (
          <div className="bg-white rounded-lg shadow p-6 mb-6">
            <h2 className="text-xl font-semibold mb-4">Add Budget Entry</h2>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Category</label>
                <select
                  value={formData.category}
                  onChange={(e) => setFormData({ ...formData, category: e.target.value })}
                  required
                  className="w-full px-4 py-2 border rounded-lg"
                >
                  <option value="">Select category</option>
                  <option value="equipment">Equipment</option>
                  <option value="subscription">Subscription</option>
                  <option value="food">Food</option>
                  <option value="gym">Gym Membership</option>
                  <option value="other">Other</option>
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Amount ($)</label>
                <input
                  type="number"
                  step="0.01"
                  value={formData.amount}
                  onChange={(e) => setFormData({ ...formData, amount: e.target.value })}
                  required
                  className="w-full px-4 py-2 border rounded-lg"
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Description</label>
                <input
                  type="text"
                  value={formData.description}
                  onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                  className="w-full px-4 py-2 border rounded-lg"
                />
              </div>
              <button
                type="submit"
                className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700"
              >
                Add Entry
              </button>
            </form>
          </div>
        )}

        {analysis && (
          <div className="bg-white rounded-lg shadow p-6 mb-6">
            <h2 className="text-xl font-semibold mb-4">AI Budget Analysis</h2>
            <div className="grid md:grid-cols-3 gap-4 mb-4">
              <div>
                <p className="text-sm text-gray-600">Total Spent</p>
                <p className="text-2xl font-bold text-red-600">${totalSpent.toFixed(2)}</p>
              </div>
              <div>
                <p className="text-sm text-gray-600">Budget Remaining</p>
                <p className="text-2xl font-bold text-green-600">
                  ${(analysis.budget_remaining || 0).toFixed(2)}
                </p>
              </div>
            </div>
            {analysis.recommendations && (
              <div className="mt-4">
                <h3 className="font-semibold mb-2">Recommendations</h3>
                <ul className="space-y-2">
                  {analysis.recommendations.slice(0, 3).map((rec: any, idx: number) => (
                    <li key={idx} className="text-sm">
                      <strong>{rec.item}</strong> - ${rec.cost} ({rec.category})
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}

        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-semibold mb-4">Budget Entries</h2>
          {entries.length === 0 ? (
            <p className="text-gray-600">No budget entries yet. Add your first entry above!</p>
          ) : (
            <div className="space-y-4">
              {entries.map((entry) => (
                <div key={entry.id} className="flex justify-between items-start border-b pb-4">
                  <div>
                    <p className="font-semibold capitalize">{entry.category}</p>
                    <p className="text-gray-600">{entry.description || 'No description'}</p>
                    <p className="text-sm text-gray-500">
                      {new Date(entry.created_at).toLocaleDateString()}
                    </p>
                  </div>
                  <p className="text-lg font-bold text-red-600">${entry.amount.toFixed(2)}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

