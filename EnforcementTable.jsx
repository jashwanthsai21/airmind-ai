import React, { useState, useMemo } from 'react'
import PriorityBadge from './PriorityBadge'

const DEFAULT_VIOLATIONS = [
  { id: 1,  location: 'Anand Vihar Bus Terminal',    type: 'Vehicular',    priority: 'High',   aqiImpact: 18, status: 'Pending',  inspector: 'Team Alpha', action: 'Deploy mobile emission testing unit',           reported: '2024-06-10T06:30:00Z' },
  { id: 2,  location: 'Okhla Industrial Area Ph-2',  type: 'Industrial',   priority: 'High',   aqiImpact: 22, status: 'Active',   inspector: 'Team Beta',  action: 'Issue show-cause notice + factory inspection',  reported: '2024-06-10T07:15:00Z' },
  { id: 3,  location: 'Punjabi Bagh Flyover Site',   type: 'Construction', priority: 'High',   aqiImpact: 14, status: 'Pending',  inspector: 'Unassigned', action: 'Halt site — dust suppression violation',        reported: '2024-06-10T08:00:00Z' },
  { id: 4,  location: 'Rohini Sector 14 Dump',       type: 'Biomass',      priority: 'Medium', aqiImpact: 9,  status: 'Resolved', inspector: 'Team Gamma', action: 'Clear waste pile, fine issued',                  reported: '2024-06-09T14:00:00Z' },
  { id: 5,  location: 'Narela Industrial Cluster',   type: 'Industrial',   priority: 'Medium', aqiImpact: 17, status: 'Active',   inspector: 'Team Alpha', action: 'Boiler inspection — excess SO₂',                reported: '2024-06-10T09:00:00Z' },
  { id: 6,  location: 'Sarai Kale Khan Depot',       type: 'Vehicular',    priority: 'Medium', aqiImpact: 11, status: 'Pending',  inspector: 'Unassigned', action: 'Overloaded trucks — PUC check',                 reported: '2024-06-10T10:30:00Z' },
  { id: 7,  location: 'Dwarka Expressway Project',   type: 'Construction', priority: 'Low',    aqiImpact: 7,  status: 'Active',   inspector: 'Team Beta',  action: 'No green net hoarding — compliance notice',     reported: '2024-06-10T11:00:00Z' },
  { id: 8,  location: 'Mayapuri Scrap Market',       type: 'Industrial',   priority: 'Low',    aqiImpact: 5,  status: 'Resolved', inspector: 'Team Gamma', action: 'Illegal metal burning — FIR filed',             reported: '2024-06-09T16:30:00Z' },
]

const STATUS_STYLES = {
  Pending:  'bg-yellow-500/15 text-yellow-400 border border-yellow-500/30',
  Active:   'bg-blue-500/15 text-blue-400 border border-blue-500/30',
  Resolved: 'bg-green-500/15 text-green-400 border border-green-500/30',
}

const TYPE_STYLES = {
  Vehicular:    'bg-orange-500/15 text-orange-400',
  Industrial:   'bg-red-500/15 text-red-400',
  Construction: 'bg-yellow-500/15 text-yellow-300',
  Biomass:      'bg-purple-500/15 text-purple-400',
}

function AqiImpactBar({ value }) {
  const max   = 25
  const pct   = Math.min((value / max) * 100, 100)
  const color = value >= 15 ? '#ef4444' : value >= 8 ? '#f97316' : '#eab308'
  return (
    <div className="flex items-center gap-2">
      <div className="w-16 h-1.5 bg-gray-700 rounded-full overflow-hidden">
        <div className="h-full rounded-full" style={{ width: `${pct}%`, backgroundColor: color }} />
      </div>
      <span className="text-xs font-semibold" style={{ color }}>+{value}</span>
    </div>
  )
}

export default function EnforcementTable({
  violations = DEFAULT_VIOLATIONS,
  onRowClick = null,
  selectedId = null,
  showActions = false,
  onStatusChange = null,
}) {
  const [sortKey, setSortKey]   = useState('aqiImpact')
  const [sortDir, setSortDir]   = useState('desc')
  const [filterPriority, setFilterPriority] = useState('All')
  const [filterStatus,   setFilterStatus]   = useState('All')
  const [search, setSearch]                 = useState('')

  function toggleSort(key) {
    if (sortKey === key) setSortDir(d => d === 'desc' ? 'asc' : 'desc')
    else { setSortKey(key); setSortDir('desc') }
  }

  const filtered = useMemo(() => {
    return violations
      .filter(v => filterPriority === 'All' || v.priority === filterPriority)
      .filter(v => filterStatus   === 'All' || v.status   === filterStatus)
      .filter(v => !search || v.location.toLowerCase().includes(search.toLowerCase()))
      .sort((a, b) => {
        const av = a[sortKey], bv = b[sortKey]
        if (typeof av === 'number') return sortDir === 'desc' ? bv - av : av - bv
        return sortDir === 'desc'
          ? String(bv).localeCompare(String(av))
          : String(av).localeCompare(String(bv))
      })
  }, [violations, sortKey, sortDir, filterPriority, filterStatus, search])

  const SortIcon = ({ col }) => {
    if (sortKey !== col) return <span className="text-gray-600 ml-1 text-xs">↕</span>
    return <span className="text-blue-400 ml-1 text-xs">{sortDir === 'desc' ? '↓' : '↑'}</span>
  }

  const COLS = [
    { key: 'priority',  label: 'Priority'     },
    { key: 'location',  label: 'Location'     },
    { key: 'type',      label: 'Type'         },
    { key: 'aqiImpact', label: 'AQI Impact'   },
    { key: 'action',    label: 'Action'       },
    { key: 'inspector', label: 'Inspector'    },
    { key: 'status',    label: 'Status'       },
  ]

  return (
    <div className="space-y-3">
      {/* Filters */}
      <div className="flex flex-wrap gap-2 items-center">
        <input
          type="text"
          placeholder="Search location…"
          value={search}
          onChange={e => setSearch(e.target.value)}
          className="bg-gray-800 border border-gray-600 text-white placeholder-gray-500 rounded-lg px-3 py-1.5 text-sm focus:outline-none focus:ring-1 focus:ring-blue-500 w-52"
        />
        <select
          value={filterPriority}
          onChange={e => setFilterPriority(e.target.value)}
          className="bg-gray-800 text-white border border-gray-600 rounded-lg px-3 py-1.5 text-sm focus:outline-none"
        >
          {['All', 'High', 'Medium', 'Low'].map(p => <option key={p}>{p}</option>)}
        </select>
        <select
          value={filterStatus}
          onChange={e => setFilterStatus(e.target.value)}
          className="bg-gray-800 text-white border border-gray-600 rounded-lg px-3 py-1.5 text-sm focus:outline-none"
        >
          {['All', 'Pending', 'Active', 'Resolved'].map(s => <option key={s}>{s}</option>)}
        </select>
        <span className="text-gray-500 text-xs ml-auto">{filtered.length} records</span>
      </div>

      {/* Table */}
      <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-gray-700">
                {COLS.map(col => (
                  <th
                    key={col.key}
                    onClick={() => toggleSort(col.key)}
                    className="text-left px-4 py-3 text-gray-400 text-xs uppercase tracking-wider cursor-pointer hover:text-white select-none whitespace-nowrap"
                  >
                    {col.label}<SortIcon col={col.key} />
                  </th>
                ))}
                {showActions && <th className="text-left px-4 py-3 text-gray-400 text-xs uppercase tracking-wider">Actions</th>}
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-700/50">
              {filtered.map(v => (
                <tr
                  key={v.id}
                  onClick={() => onRowClick?.(v)}
                  className={`transition-colors hover:bg-gray-700/40 ${onRowClick ? 'cursor-pointer' : ''} ${selectedId === v.id ? 'bg-gray-700/60 ring-1 ring-inset ring-blue-500/40' : ''}`}
                >
                  <td className="px-4 py-3">
                    <PriorityBadge priority={v.priority} />
                  </td>
                  <td className="px-4 py-3 text-white font-medium max-w-[180px] truncate">{v.location}</td>
                  <td className="px-4 py-3">
                    <span className={`px-2 py-0.5 rounded-md text-xs font-medium ${TYPE_STYLES[v.type] || 'bg-gray-600 text-gray-300'}`}>
                      {v.type}
                    </span>
                  </td>
                  <td className="px-4 py-3"><AqiImpactBar value={v.aqiImpact} /></td>
                  <td className="px-4 py-3 text-gray-300 max-w-[220px] truncate text-xs">{v.action}</td>
                  <td className="px-4 py-3 text-gray-400 text-xs whitespace-nowrap">{v.inspector}</td>
                  <td className="px-4 py-3">
                    <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${STATUS_STYLES[v.status]}`}>
                      {v.status}
                    </span>
                  </td>
                  {showActions && (
                    <td className="px-4 py-3">
                      <div className="flex gap-1">
                        <button
                          onClick={e => { e.stopPropagation(); onStatusChange?.(v.id, 'Active') }}
                          className="text-xs bg-blue-600/20 text-blue-400 border border-blue-500/30 px-2 py-0.5 rounded hover:bg-blue-600/40 transition-colors"
                        >
                          Activate
                        </button>
                        <button
                          onClick={e => { e.stopPropagation(); onStatusChange?.(v.id, 'Resolved') }}
                          className="text-xs bg-green-600/20 text-green-400 border border-green-500/30 px-2 py-0.5 rounded hover:bg-green-600/40 transition-colors"
                        >
                          Resolve
                        </button>
                      </div>
                    </td>
                  )}
                </tr>
              ))}
              {filtered.length === 0 && (
                <tr>
                  <td colSpan={showActions ? 8 : 7} className="text-center py-10 text-gray-500 text-sm">
                    No violations match your filters.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
