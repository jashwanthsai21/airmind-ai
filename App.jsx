import React, { useState, useEffect } from 'react'
import MapView from './components/MapView'
import SensorMarkers from './components/SensorMarkers'
import GridHeatmapLayer from './components/GridHeatmapLayer'
import EnforcementTable from './components/EnforcementTable'
import HealthAdvisoryCard from './components/HealthAdvisoryCard'
import RouteRiskWidget from './components/RouteRiskWidget'
import PriorityBadge from './components/PriorityBadge'

const CITIES = [
  { id: 'delhi', name: 'Delhi', lat: 28.6139, lng: 77.2090, aqi: 187 },
  { id: 'mumbai', name: 'Mumbai', lat: 19.0760, lng: 72.8777, aqi: 112 },
  { id: 'bangalore', name: 'Bangalore', lat: 12.9716, lng: 77.5946, aqi: 95 },
  { id: 'hyderabad', name: 'Hyderabad', lat: 17.3850, lng: 78.4867, aqi: 121 },
]

const TABS = [
  { id: 'dashboard', label: '🏠 Dashboard', icon: 'home' },
  { id: 'map', label: '🗺️ Map', icon: 'map' },
  { id: 'enforcement', label: '⚖️ Enforcement', icon: 'enforcement' },
  { id: 'health', label: '💊 Health', icon: 'health' },
  { id: 'route', label: '🛣️ Routes', icon: 'route' },
]

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard')
  const [selectedCity, setSelectedCity] = useState('delhi')
  const [currentAQI, setCurrentAQI] = useState(187)
  const [mapCenter, setMapCenter] = useState([28.6139, 77.2090])

  // Update map and AQI when city changes
  useEffect(() => {
    const city = CITIES.find(c => c.id === selectedCity)
    if (city) {
      setMapCenter([city.lat, city.lng])
      setCurrentAQI(city.aqi)
    }
  }, [selectedCity])

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      {/* Header */}
      <header className="border-b border-gray-700 bg-gray-800">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="text-3xl">🌍</div>
              <div>
                <h1 className="text-2xl font-bold">AIRMIND AI</h1>
                <p className="text-gray-400 text-xs">Air Quality Intelligence Platform</p>
              </div>
            </div>
            <select
              value={selectedCity}
              onChange={e => setSelectedCity(e.target.value)}
              className="bg-gray-700 border border-gray-600 text-white rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              {CITIES.map(city => (
                <option key={city.id} value={city.id}>
                  {city.name} - AQI {city.aqi}
                </option>
              ))}
            </select>
          </div>
        </div>
      </header>

      {/* Main Navigation */}
      <nav className="border-b border-gray-700 bg-gray-800/50 sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4">
          <div className="flex gap-1 overflow-x-auto">
            {TABS.map(tab => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`px-4 py-3 text-sm font-medium transition-colors whitespace-nowrap ${
                  activeTab === tab.id
                    ? 'border-b-2 border-blue-500 text-blue-400'
                    : 'text-gray-400 hover:text-white'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-6">
        {/* Dashboard Tab */}
        {activeTab === 'dashboard' && (
          <div className="space-y-6">
            {/* Key Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              <div className="bg-gray-800 rounded-xl border border-gray-700 p-4">
                <p className="text-gray-400 text-sm mb-1">Current AQI</p>
                <p className="text-4xl font-bold text-orange-400">{currentAQI}</p>
                <p className="text-gray-500 text-xs mt-1">
                  {currentAQI > 200 ? 'Very Poor' : currentAQI > 100 ? 'Poor' : 'Moderate'}
                </p>
              </div>
              <div className="bg-gray-800 rounded-xl border border-gray-700 p-4">
                <p className="text-gray-400 text-sm mb-1">Active Violations</p>
                <p className="text-4xl font-bold text-red-400">12</p>
                <p className="text-gray-500 text-xs mt-1">3 High Priority</p>
              </div>
              <div className="bg-gray-800 rounded-xl border border-gray-700 p-4">
                <p className="text-gray-400 text-sm mb-1">Monitoring Stations</p>
                <p className="text-4xl font-bold text-green-400">15</p>
                <p className="text-gray-500 text-xs mt-1">All Online</p>
              </div>
              <div className="bg-gray-800 rounded-xl border border-gray-700 p-4">
                <p className="text-gray-400 text-sm mb-1">Population at Risk</p>
                <p className="text-3xl font-bold text-yellow-400">2.4M</p>
                <p className="text-gray-500 text-xs mt-1">Sensitive Groups</p>
              </div>
            </div>

            {/* Health Advisory */}
            <HealthAdvisoryCard aqi={currentAQI} city={CITIES.find(c => c.id === selectedCity)?.name} />

            {/* Route Widget */}
            <RouteRiskWidget defaultDestination="home_work" />
          </div>
        )}

        {/* Map Tab */}
        {activeTab === 'map' && (
          <div className="rounded-xl border border-gray-700 overflow-hidden h-[600px]">
            <MapView center={mapCenter} zoom={11}>
              <SensorMarkers />
              <GridHeatmapLayer centerLat={mapCenter[0]} centerLng={mapCenter[1]} />
            </MapView>
          </div>
        )}

        {/* Enforcement Tab */}
        {activeTab === 'enforcement' && (
          <div className="space-y-4">
            <h2 className="text-2xl font-bold">Enforcement Violations</h2>
            <EnforcementTable showActions={true} />
          </div>
        )}

        {/* Health Tab */}
        {activeTab === 'health' && (
          <div className="space-y-4">
            <h2 className="text-2xl font-bold">Health & Advisories</h2>
            <HealthAdvisoryCard aqi={currentAQI} city={CITIES.find(c => c.id === selectedCity)?.name} lang="en" />
          </div>
        )}

        {/* Route Planning Tab */}
        {activeTab === 'route' && (
          <div className="space-y-4">
            <h2 className="text-2xl font-bold">Route Risk Planner</h2>
            <RouteRiskWidget defaultDestination="home_work" />
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-gray-700 bg-gray-800 mt-12 py-6">
        <div className="max-w-7xl mx-auto px-4">
          <div className="text-center text-gray-400 text-sm">
            <p>AIRMIND AI - Making air quality intelligence accessible to all</p>
            <p className="mt-2">© 2024 AIRMIND Team. Built for cleaner air.</p>
          </div>
        </div>
      </footer>
    </div>
  )
}
