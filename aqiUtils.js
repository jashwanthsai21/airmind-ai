/**
 * AIRMIND AI - AQI Utility Functions
 * Provides AQI calculations, categorization, and color coding
 */

/**
 * Determine AQI category based on numeric AQI value
 * @param {number} aqi - Air Quality Index value
 * @returns {object} - Category with label and color
 */
export function aqiCategory(aqi) {
  if (aqi <= 50) {
    return { label: 'Good', color: '#22c55e' }
  }
  if (aqi <= 100) {
    return { label: 'Satisfactory', color: '#84cc16' }
  }
  if (aqi <= 200) {
    return { label: 'Moderate', color: '#eab308' }
  }
  if (aqi <= 300) {
    return { label: 'Poor', color: '#f97316' }
  }
  if (aqi <= 400) {
    return { label: 'Very Poor', color: '#ef4444' }
  }
  return { label: 'Severe', color: '#7f1d1d' }
}

/**
 * Get color for AQI value
 * @param {number} aqi - Air Quality Index value
 * @returns {string} - Hex color code
 */
export function aqiColor(aqi) {
  return aqiCategory(aqi).color
}

/**
 * Get health risk level for AQI
 * @param {number} aqi - Air Quality Index value
 * @returns {object} - Risk level with label and severity
 */
export function getRiskLevel(aqi) {
  const category = aqiCategory(aqi)
  
  const riskMap = {
    'Good': { label: 'Very Low', severity: 'info' },
    'Satisfactory': { label: 'Low', severity: 'success' },
    'Moderate': { label: 'Moderate', severity: 'warning' },
    'Poor': { label: 'High', severity: 'alert' },
    'Very Poor': { label: 'Very High', severity: 'danger' },
    'Severe': { label: 'Critical', severity: 'critical' },
  }
  
  return riskMap[category.label] || { label: 'Unknown', severity: 'unknown' }
}

/**
 * Get health advisory for AQI level
 * @param {number} aqi - Air Quality Index value
 * @param {string} lang - Language code (en, hi, te, etc.)
 * @returns {string} - Health advisory text
 */
export function getHealthAdvisory(aqi, lang = 'en') {
  const category = aqiCategory(aqi)
  
  const advisories = {
    en: {
      'Good': 'Air quality is good. Outdoor activities are safe for all.',
      'Satisfactory': 'Air quality is satisfactory. Sensitive groups should limit outdoor exertion.',
      'Moderate': 'Moderate pollution. Reduce outdoor activity and wear N95 mask outdoors.',
      'Poor': 'Poor air quality. Avoid outdoor exercise. Wear N95/N99 mask at all times.',
      'Very Poor': 'Very poor air. Stay indoors. Do not open windows unnecessarily.',
      'Severe': '⚠️ SEVERE air quality. Do not go outdoors. Seal all ventilation gaps.',
    },
    hi: {
      'Good': 'वायु गुणवत्ता अच्छी है। बाहरी गतिविधियाँ सभी के लिए सुरक्षित हैं।',
      'Satisfactory': 'वायु गुणवत्ता संतोषजनक है। संवेदनशील समूहों को बाहरी व्यायाम सीमित करना चाहिए।',
      'Moderate': 'मध्यम प्रदूषण। बाहरी गतिविधि कम करें और N95 मास्क पहनें।',
      'Poor': 'खराब वायु गुणवत्ता। बाहरी व्यायाम से बचें। हर समय N95/N99 मास्क पहनें।',
      'Very Poor': 'बहुत खराब वायु। घर के अंदर रहें। खिड़कियाँ न खोलें।',
      'Severe': '⚠️ गंभीर वायु गुणवत्ता। किसी भी परिस्थिति में बाहर न जाएं।',
    },
    te: {
      'Good': 'గాలి నాణ్యత మంచిది. సందర్భోచితమైన కార్యకలాపాలు అందరికీ సురక్షితం.',
      'Satisfactory': 'గాలి నాణ్యత సంతృప్తికరం. సున్నితమైన గ్రూపులు బయట వ్యాయామం నియంత్రించాలి.',
      'Moderate': 'మోస్తరు కాలుష్యం. బయట కార్యకలాపాలు తగ్గించండి మరియు N95 మాస్క్ ధరించండి.',
      'Poor': 'పేలవమైన గాలి నాణ్యత. బయట వ్యాయామం మానండి. ఎల్లప్పుడు N95/N99 మాస్క్ ధరించండి.',
      'Very Poor': 'చాలా పేలవమైన గాలి. ఇంటిలో ఉండండి. కిటికీలు తెరవకండి.',
      'Severe': '⚠️ తీవ్రమైన గాలి నాణ్యత. ఏ పరిస్థితిలోనూ బయటకు వెళ్ళకండి.',
    },
  }
  
  const langAdvisories = advisories[lang] || advisories.en
  return langAdvisories[category.label] || advisories.en[category.label]
}

/**
 * Format AQI value for display
 * @param {number} aqi - Air Quality Index value
 * @returns {string} - Formatted AQI string
 */
export function formatAQI(aqi) {
  return Math.round(aqi).toString()
}

/**
 * Calculate PM2.5 from AQI
 * @param {number} aqi - Air Quality Index value
 * @returns {number} - Estimated PM2.5 concentration
 */
export function aqiToPM25(aqi) {
  return Math.round(aqi * 0.39 * 10) / 10
}

/**
 * Calculate PM10 from AQI
 * @param {number} aqi - Air Quality Index value
 * @returns {number} - Estimated PM10 concentration
 */
export function aqiToPM10(aqi) {
  return Math.round(aqi * 0.63 * 10) / 10
}

/**
 * Get pollutant status
 * @param {number} concentration - Pollutant concentration
 * @param {string} pollutant - Pollutant name (PM25, PM10, NO2, SO2, O3, CO)
 * @returns {string} - Status message
 */
export function getPollutantStatus(concentration, pollutant) {
  const thresholds = {
    'PM25': { good: 30, fair: 60, poor: 90, critical: 120 },
    'PM10': { good: 50, fair: 100, poor: 150, critical: 200 },
    'NO2': { good: 40, fair: 80, poor: 120, critical: 160 },
    'SO2': { good: 20, fair: 50, poor: 80, critical: 110 },
    'O3': { good: 50, fair: 100, poor: 150, critical: 200 },
    'CO': { good: 1, fair: 2, poor: 3, critical: 4 },
  }

  const threshold = thresholds[pollutant]
  if (!threshold) return 'Unknown'

  if (concentration <= threshold.good) return 'Good'
  if (concentration <= threshold.fair) return 'Fair'
  if (concentration <= threshold.poor) return 'Poor'
  if (concentration <= threshold.critical) return 'Critical'
  return 'Severe'
}

/**
 * Calculate air quality trend
 * @param {number} current - Current AQI
 * @param {number} previous - Previous AQI
 * @returns {object} - Trend info
 */
export function calculateTrend(current, previous) {
  const diff = current - previous
  if (diff > 10) {
    return { direction: 'worsening', change: diff, icon: '📈' }
  }
  if (diff < -10) {
    return { direction: 'improving', change: Math.abs(diff), icon: '📉' }
  }
  return { direction: 'stable', change: 0, icon: '➡️' }
}

export default {
  aqiCategory,
  aqiColor,
  getRiskLevel,
  getHealthAdvisory,
  formatAQI,
  aqiToPM25,
  aqiToPM10,
  getPollutantStatus,
  calculateTrend,
}
