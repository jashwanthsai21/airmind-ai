import React, { useState, useMemo } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Cell, ResponsiveContainer } from 'recharts'

const ROUTE_DB = {
  home_work: [
    { id: 1, name: 'NH-8 Main Road',      exposure: 198, distance: '12 km', time: '40 min', mode: '🚗', risk: 'High'     },
    { id: 2, name: 'Metro Blue Line',     exposure: 72,  distance: '14 km', time: '28 min', mode: '🚇', risk: 'Low'      },
    { id: 3, name: 'Ring Road South',     exposure: 215, distance: '10 km', time: '35 min', mode: '🚗', risk: 'High'     },
    { id: 4, name: 'Cycle Track East',    exposure: 230, distance: '8 km',  time: '30 min', mode: '🚴', risk: 'High'     },
    { id: 5, name: 'Inner Lane (bypass)', exposure: 142, distance: '13 km', time: '42 min', mode: '🚗', risk: 'Moderate' },
  ],
  school: [
    { id: 1, name: 'Main Street Route',   exposure: 175, distance: '4 km',  time: '20 min', mode: '🚶', risk: 'Moderate' },
    { id: 2, name: 'Park Path',           exposure: 85,  distance: '5 km',  time: '25 min', mode: '🚶', risk: 'Low'      },
    { id: 3, name: 'Bus Route 45',        exposure: 120, distance: '6 km',  time: '30 min', mode: '🚌', risk: 'Moderate' },
  ],
  hospital: [
    { id: 1, name: 'Express Highway',     exposure: 248, distance: '18 km', time: '45 min', mode: '🚗', risk: 'High'     },
    { id: 2, name: 'Metro + Auto',        exposure: 95,  distance: '19 km', time: '50 min', mode: '🚇', risk: 'Low'      },
    { id: 3, name: 'Ambulance Lane',      exposure: 180, distance: '17 km', time: '38 min', mode: '🚑', risk: 'Moderate' },
  ],
}

const DESTINATIONS = [
  { id: 'home_work', label: 'Home → Work'    },
  { id: 'school',    label: 'Home → School'  },
  { id: 'hospital',  label: 'Home → Hospital'},
]

const RISK_CONFIG = {
  Low:      { color: '#22c55e', bg: 'bg-green-500/15 border-green-500/30',  text: 'text-green-400',  icon: '✅' },
  Moderate: { color: '#eab308', bg: 'bg-yellow-500/15 border-yellow-500/30',text: 'text-yellow-400', icon: '⚠️' },
  High:     { color: '#ef4444', bg: 'bg-red-500/15 border-red-500/30',      text: 'text-red-400',    icon: '🔴' },
}

function RouteCard({ route, isRecommended }) {
  const cfg = RISK_CONFIG[route.risk] || RISK_CONFIG.Moderate
  return (
    <div className={`relative rounded-xl border p-3 transition-all ${cfg.bg} ${isRecommended ? 'ring-2 ring-green-500/50' : ''}`}>
      {isRecommended && (
        <span className="absolute -top-2.5 left-3 bg-green-500 text-white text-xs font-bold px-2 py-0.5 rounded-full">
          Best Route
        </span>
      )}
      <div className="flex items-start justify-between gap-2 mt-1">
        <div>
          <p className="text-white font-medium text-sm">{route.mode} {route.name}</p>
          <div className="flex gap-3 text-xs text-gray-400 mt-0.5">
            <span>📍 {route.distance}</span>
            <span>⏱ {route.time}</span>
          </div>
        </div>
        <div className="text-right shrink-0">
          <p className={`text-sm font-bold ${cfg.text}`}>AQI {route.exposure}</p>
          <p className={`text-xs font-semibold ${cfg.text}`}>{cfg.icon} {route.risk}</p>
        </div>
      </div>
      <div className="mt-2">
        <div className="h-1.5 bg-gray-700/50 rounded-full overflow-hidden">
          <div
            className="h-full rounded-full transition-all duration-700"
            style={{ width: `${Math.min((route.exposure / 300) * 100, 100)}%`, backgroundColor: cfg.color }}
          />
        </div>
        <p className="text-xs text-gray-500 mt-0.5">Avg exposure along route</p>
      </div>
    </div>
  )
}

const CustomTooltip = ({ active, payload, label }) => {
  if (!active || !payload?.length) return null
  return (
    <div className="bg-gray-900 border border-gray-700 rounded-lg p-2 text-xs">
      <p className="text-gray-400 mb-1 truncate max-w-[140px]">{label}</p>
      <p style={{ color: payload[0]?.fill }}>Exposure: <strong>AQI {payload[0]?.value}</strong></p>
    </div>
  )
}

export default function RouteRiskWidget({ defaultDestination = 'home_work' }) {
  const [destination, setDestination] = useState(defaultDestination)
  const [origin, setOrigin]           = useState('Connaught Place, Delhi')

  const routes = useMemo(() => ROUTE_DB[destination] || ROUTE_DB.home_work, [destination])
  const sorted = useMemo(() => [...routes].sort((a, b) => a.exposure - b.exposure), [routes])
  const best   = sorted[0]

  const chartData = routes.map(r => ({
    name:     r.name.length > 16 ? r.name.slice(0, 16) + '…' : r.name,
    exposure: r.exposure,
    risk:     r.risk,
  }))

  return (
    <div className="bg-gray-800 rounded-2xl border border-gray-700 p-5 space-y-5">
      <div>
        <h3 className="text-white font-semibold mb-1">Route Exposure Planner</h3>
        <p className="text-gray-400 text-xs">Compare AQI exposure across commute routes</p>
      </div>

      {/* Input row */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
        <div>
          <label className="text-gray-400 text-xs mb-1 block">Start Location</label>
          <input
            value={origin}
            onChange={e => setOrigin(e.target.value)}
            className="w-full bg-gray-900 border border-gray-600 text-white placeholder-gray-500 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-1 focus:ring-blue-500"
            placeholder="Enter start location…"
          />
        </div>
        <div>
          <label className="text-gray-400 text-xs mb-1 block">Destination</label>
          <select
            value={destination}
            onChange={e => setDestination(e.target.value)}
            className="w-full bg-gray-900 text-white border border-gray-600 rounded-lg px-3 py-2 text-sm focus:outline-none"
          >
            {DESTINATIONS.map(d => <option key={d.id} value={d.id}>{d.label}</option>)}
          </select>
        </div>
      </div>

      {/* Bar chart */}
      <div>
        <p className="text-gray-400 text-xs mb-2 uppercase tracking-wider">Exposure Comparison</p>
        <ResponsiveContainer width="100%" height={120}>
          <BarChart data={chartData} margin={{ top: 0, right: 0, left: -30, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis dataKey="name" tick={{ fill: '#9ca3af', fontSize: 9 }} />
            <YAxis tick={{ fill: '#9ca3af', fontSize: 9 }} domain={[0, 300]} />
            <Tooltip content={<CustomTooltip />} />
            <Bar dataKey="exposure" radius={[3, 3, 0, 0]}>
              {chartData.map((d, i) => (
                <Cell
                  key={i}
                  fill={
                    d.risk === 'Low'      ? '#22c55e' :
                    d.risk === 'Moderate' ? '#eab308' : '#ef4444'
                  }
                  opacity={routes[i]?.id === best?.id ? 1 : 0.6}
                />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Route cards */}
      <div className="space-y-3">
        <p className="text-gray-400 text-xs uppercase tracking-wider">All Routes</p>
        {sorted.map(r => (
          <RouteCard key={r.id} route={r} isRecommended={r.id === best?.id} />
        ))}
      </div>

      {/* Summary */}
      <div className="bg-gray-900 rounded-xl p-3 flex items-center gap-3">
        <span className="text-2xl">💡</span>
        <p className="text-gray-300 text-xs">
          Taking <span className="text-white font-semibold">{best?.mode} {best?.name}</span> reduces your
          exposure by up to{' '}
          <span className="text-green-400 font-semibold">
            {Math.round(((Math.max(...routes.map(r => r.exposure)) - best?.exposure) / Math.max(...routes.map(r => r.exposure))) * 100)}%
          </span>{' '}
          compared to the worst route.
        </p>
      </div>
    </div>
  )
}
