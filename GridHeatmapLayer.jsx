import React, { useMemo } from 'react'
import { Rectangle, Tooltip } from 'react-leaflet'
import { aqiColor, aqiCategory } from '../../utils/aqiUtils'

// Generate a mock grid of AQI values centered around a lat/lng
function generateMockGrid(centerLat, centerLng, rows = 8, cols = 8) {
  const latSpan = 0.12
  const lngSpan = 0.18
  const cells = []
  const cellH = latSpan / rows
  const cellW = lngSpan / cols

  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      // Gaussian-ish distribution with some noise to look realistic
      const dy = (r - rows / 2) / (rows / 2)
      const dx = (c - cols / 2) / (cols / 2)
      const dist = Math.sqrt(dx * dx + dy * dy)
      const baseAqi = 240 - dist * 80 + (Math.random() - 0.5) * 60
      const aqi = Math.max(20, Math.min(480, Math.round(baseAqi)))

      const south = centerLat - latSpan / 2 + r * cellH
      const north = south + cellH
      const west  = centerLng - lngSpan / 2 + c * cellW
      const east  = west + cellW

      cells.push({ id: `${r}-${c}`, bounds: [[south, west], [north, east]], aqi })
    }
  }
  return cells
}

export default function GridHeatmapLayer({
  centerLat = 28.6139,
  centerLng = 77.2090,
  rows = 8,
  cols = 8,
  opacity = 0.4,
  customGrid = null,
}) {
  const grid = useMemo(
    () => customGrid || generateMockGrid(centerLat, centerLng, rows, cols),
    [centerLat, centerLng, rows, cols, customGrid]
  )

  return (
    <>
      {grid.map(cell => {
        const color = aqiColor(cell.aqi)
        const cat   = aqiCategory(cell.aqi)
        return (
          <Rectangle
            key={cell.id}
            bounds={cell.bounds}
            pathOptions={{
              color:       'transparent',
              fillColor:   color,
              fillOpacity: opacity,
              weight:      0,
            }}
          >
            <Tooltip sticky>
              <div className="text-xs">
                <span style={{ color }} className="font-bold">AQI {cell.aqi}</span>
                {' — '}{cat.label}
              </div>
            </Tooltip>
          </Rectangle>
        )
      })}
    </>
  )
}
