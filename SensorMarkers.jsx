import React from 'react'
import { CircleMarker, Popup } from 'react-leaflet'
import { aqiCategory, aqiColor } from '../../utils/aqiUtils'

const MOCK_SENSORS = [
  { id: 1, name: 'Central Monitor',   lat: 28.6139, lng: 77.2090, aqi: 187, pm25: 72.4, pm10: 118.3, status: 'Online'  },
  { id: 2, name: 'North Zone',        lat: 28.6600, lng: 77.2300, aqi: 210, pm25: 88.1, pm10: 134.2, status: 'Online'  },
  { id: 3, name: 'South Zone',        lat: 28.5700, lng: 77.1800, aqi: 162, pm25: 60.2, pm10: 98.5,  status: 'Online'  },
  { id: 4, name: 'East Corridor',     lat: 28.6200, lng: 77.3100, aqi: 225, pm25: 94.7, pm10: 148.0, status: 'Online'  },
  { id: 5, name: 'West Sector',       lat: 28.6100, lng: 77.0900, aqi: 145, pm25: 52.1, pm10: 88.7,  status: 'Online'  },
  { id: 6, name: 'Airport Zone',      lat: 28.5562, lng: 77.1000, aqi: 133, pm25: 47.8, pm10: 80.2,  status: 'Offline' },
  { id: 7, name: 'University Campus', lat: 28.6878, lng: 77.2090, aqi: 198, pm25: 81.2, pm10: 122.6, status: 'Online'  },
]

function SensorPopup({ sensor }) {
  const cat = aqiCategory(sensor.aqi)
  return (
    <div style={{ minWidth: 180 }}>
      <div className="font-bold text-sm mb-1">{sensor.name}</div>
      <div
        className="inline-block text-xs text-white font-semibold px-2 py-0.5 rounded-full mb-2"
        style={{ backgroundColor: cat.color }}
      >
        AQI {sensor.aqi} — {cat.label}
      </div>
      <table className="text-xs w-full">
        <tbody>
          <tr><td className="text-gray-500 pr-2">PM2.5</td><td className="font-medium">{sensor.pm25} µg/m³</td></tr>
          <tr><td className="text-gray-500 pr-2">PM10</td><td className="font-medium">{sensor.pm10} µg/m³</td></tr>
          <tr>
            <td className="text-gray-500 pr-2">Status</td>
            <td className={`font-medium ${sensor.status === 'Online' ? 'text-green-600' : 'text-red-500'}`}>
              {sensor.status}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  )
}

export default function SensorMarkers({ sensors = null, onMarkerClick = null }) {
  const data = sensors || MOCK_SENSORS

  return (
    <>
      {data.map(sensor => {
        const color   = sensor.status === 'Offline' ? '#6b7280' : aqiColor(sensor.aqi)
        const radius  = sensor.status === 'Offline' ? 8 : 10 + Math.min((sensor.aqi / 500) * 12, 12)

        return (
          <CircleMarker
            key={sensor.id}
            center={[sensor.lat, sensor.lng]}
            radius={radius}
            pathOptions={{
              color:       color,
              fillColor:   color,
              fillOpacity: sensor.status === 'Offline' ? 0.25 : 0.55,
              weight:      sensor.status === 'Offline' ? 1 : 2,
            }}
            eventHandlers={onMarkerClick ? { click: () => onMarkerClick(sensor) } : {}}
          >
            <Popup>
              <SensorPopup sensor={sensor} />
            </Popup>
          </CircleMarker>
        )
      })}
    </>
  )
}
