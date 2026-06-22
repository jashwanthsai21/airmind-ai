import React from 'react'
import { aqiCategory } from '../../utils/aqiUtils'

const ADVISORIES = {
  en: {
    Good: {
      headline: 'Air quality is good.',
      icon: '😊',
      recs: [
        'Outdoor activities are safe for all groups.',
        'Windows can be kept open freely.',
        'No special precautions needed.',
      ],
    },
    Satisfactory: {
      headline: 'Air quality is satisfactory.',
      icon: '🙂',
      recs: [
        'Sensitive groups should limit prolonged outdoor exertion.',
        'Keep windows open during cooler hours (early morning).',
        'N95 mask optional for those with respiratory conditions.',
      ],
    },
    Moderate: {
      headline: 'Moderate pollution — take precautions.',
      icon: '😷',
      recs: [
        'Reduce prolonged outdoor activity.',
        'Wear an N95 mask outdoors during peak hours.',
        'Keep windows closed between 8–10 AM and 6–9 PM.',
        'Use air purifiers indoors.',
      ],
    },
    Poor: {
      headline: 'Poor air quality — protect yourself.',
      icon: '🤢',
      recs: [
        'Avoid all outdoor exercise.',
        'Wear N95 / N99 mask at all times outdoors.',
        'Children and elderly must stay indoors.',
        'Run air purifier on high setting.',
        'Seal gaps in doors and windows.',
      ],
    },
    'Very Poor': {
      headline: 'Very poor air — serious health risk.',
      icon: '😨',
      recs: [
        'Stay indoors as much as possible.',
        'Do not open windows or doors unnecessarily.',
        'Wear mask even indoors if no air purifier.',
        'Avoid cooking on open flame.',
        'Postpone all non-essential travel.',
      ],
    },
    Severe: {
      headline: '⚠️ SEVERE — health emergency.',
      icon: '☠️',
      recs: [
        'Do not go outdoors under any circumstances.',
        'Seal all ventilation gaps.',
        'Wear N99 respirator indoors if at-risk.',
        'Contact health helpline if you experience respiratory distress.',
        'Schools and outdoor gatherings should be cancelled.',
      ],
    },
  },
  hi: {
    Good:         { headline: 'वायु गुणवत्ता अच्छी है।',              icon: '😊', recs: ['बाहरी गतिविधियाँ सुरक्षित हैं।', 'खिड़कियाँ खुली रख सकते हैं।', 'कोई विशेष सावधानी आवश्यक नहीं।'] },
    Satisfactory: { headline: 'वायु संतोषजनक है।',                    icon: '🙂', recs: ['संवेदनशील व्यक्ति लंबे समय तक बाहर न रहें।', 'सुबह की ठंडे समय में खिड़कियाँ खोलें।'] },
    Moderate:     { headline: 'मध्यम प्रदूषण — सावधानी बरतें।',      icon: '😷', recs: ['बाहरी गतिविधि कम करें।', 'N95 मास्क पहनें।', 'पीक समय में खिड़कियाँ बंद रखें।', 'एयर प्यूरीफायर चलाएं।'] },
    Poor:         { headline: 'खराब वायु गुणवत्ता — खुद की रक्षा करें।', icon: '🤢', recs: ['बाहरी व्यायाम से बचें।', 'N95/N99 मास्क पहनें।', 'बच्चे और बुजुर्ग घर के अंदर रहें।', 'एयर प्यूरीफायर तेज़ गति पर चलाएं।'] },
    'Very Poor':  { headline: 'बहुत खराब वायु — गंभीर स्वास्थ्य खतरा।', icon: '😨', recs: ['जितना हो सके घर के अंदर रहें।', 'खिड़कियाँ न खोलें।', 'अनावश्यक यात्रा स्थगित करें।'] },
    Severe:       { headline: '⚠️ गंभीर — स्वास्थ्य आपातकाल।',       icon: '☠️', recs: ['किसी भी परिस्थिति में बाहर न जाएं।', 'सभी वेंटिलेशन बंद करें।', 'श्वसन समस्या पर हेल्पलाइन से संपर्क करें।'] },
  },
  te: {
    Good:         { headline: 'గాలి నాణ్యత మంచిది.',                  icon: '😊', recs: ['బహిరంగ కార్యకలాపాలు సురక్షితం.', 'కిటికీలు స్వేచ్ఛగా తెరిచి ఉంచవచ్చు.'] },
    Satisfactory: { headline: 'గాలి సంతృప్తికరంగా ఉంది.',             icon: '🙂', recs: ['సున్నితమైన వ్యక్తులు ఎక్కువ సేపు బయట ఉండకూడదు.'] },
    Moderate:     { headline: 'మోస్తరు కాలుష్యం — జాగ్రత్తగా ఉండండి.', icon: '😷', recs: ['బహిరంగ కార్యకలాపాలు తగ్గించండి.', 'N95 మాస్క్ ధరించండి.', 'గరిష్ట సమయంలో కిటికీలు మూయండి.'] },
    Poor:         { headline: 'పేలవమైన గాలి — మిమ్మల్ని రక్షించుకోండి.', icon: '🤢', recs: ['బహిరంగ వ్యాయామం మానండి.', 'N95 మాస్క్ ధరించండి.', 'పిల్లలు, వృద్ధులు ఇంటిలోనే ఉండండి.'] },
    'Very Poor':  { headline: 'చాలా పేలవమైన గాలి — ప్రమాదకరం.',       icon: '😨', recs: ['పూర్తిగా లోపల ఉండండి.', 'కిటికీలు తెరవకండి.'] },
    Severe:       { headline: '⚠️ తీవ్రమైన — ఆరోగ్య అత్యవసరం.',      icon: '☠️', recs: ['ఏ పరిస్థితిలోనూ బయటకు వెళ్ళకండి.', 'అన్ని వెంటిలేషన్ మూసివేయండి.'] },
  },
}

const RISK_LEVEL = {
  Good:         { label: 'Very Low',  color: 'text-green-400',  bg: 'bg-green-500/15 border-green-500/30' },
  Satisfactory: { label: 'Low',       color: 'text-lime-400',   bg: 'bg-lime-500/15 border-lime-500/30'   },
  Moderate:     { label: 'Moderate',  color: 'text-yellow-400', bg: 'bg-yellow-500/15 border-yellow-500/30' },
  Poor:         { label: 'High',      color: 'text-orange-400', bg: 'bg-orange-500/15 border-orange-500/30' },
  'Very Poor':  { label: 'Very High', color: 'text-red-400',    bg: 'bg-red-500/15 border-red-500/30'       },
  Severe:       { label: 'Critical',  color: 'text-red-300',    bg: 'bg-red-900/30 border-red-500/50'       },
}

export default function HealthAdvisoryCard({ aqi = 187, lang = 'en', city = 'Your City' }) {
  const cat     = aqiCategory(aqi)
  const t       = (ADVISORIES[lang] || ADVISORIES.en)[cat.label] || ADVISORIES.en.Moderate
  const risk    = RISK_LEVEL[cat.label]   || RISK_LEVEL.Moderate

  return (
    <div
      className="rounded-2xl p-5 border space-y-4"
      style={{ borderColor: cat.color + '40', background: cat.color + '0d' }}
    >
      {/* Header row */}
      <div className="flex items-start justify-between gap-4">
        <div className="flex-1">
          <p className="text-gray-400 text-xs mb-1">{city} · Live Reading</p>
          <div className="flex items-center gap-3 flex-wrap">
            <span className="text-4xl font-black" style={{ color: cat.color }}>{aqi}</span>
            <div>
              <span
                className="inline-block text-xs font-semibold text-white px-2.5 py-0.5 rounded-full"
                style={{ backgroundColor: cat.color }}
              >
                {cat.label}
              </span>
              <div className={`inline-flex items-center gap-1 ml-2 border rounded-full px-2 py-0.5 text-xs font-semibold ${risk.bg} ${risk.color}`}>
                Risk: {risk.label}
              </div>
            </div>
          </div>
          <p className="text-white font-semibold mt-2 text-sm">{t.headline}</p>
        </div>
        <div className="text-4xl shrink-0">{t.icon}</div>
      </div>

      {/* AQI scale bar */}
      <div className="space-y-1">
        <div className="flex gap-0.5 rounded-full overflow-hidden h-2">
          {[
            { color: '#22c55e', pct: 10  },
            { color: '#84cc16', pct: 10  },
            { color: '#eab308', pct: 20  },
            { color: '#f97316', pct: 20  },
            { color: '#ef4444', pct: 20  },
            { color: '#7f1d1d', pct: 20  },
          ].map((seg, i) => (
            <div key={i} className="h-full" style={{ width: `${seg.pct}%`, backgroundColor: seg.color }} />
          ))}
        </div>
        <div
          className="w-3 h-3 rounded-full border-2 border-white relative -mt-1 transition-all duration-500"
          style={{
            marginLeft: `${Math.min((aqi / 500) * 100, 98)}%`,
            backgroundColor: cat.color,
          }}
        />
        <div className="flex justify-between text-gray-600 text-xs mt-0.5">
          <span>0</span><span>100</span><span>200</span><span>300</span><span>400</span><span>500</span>
        </div>
      </div>

      {/* Recommendations */}
      <div>
        <p className="text-gray-400 text-xs uppercase tracking-wider mb-2">Recommended Actions</p>
        <ul className="space-y-1.5">
          {t.recs.map((rec, i) => (
            <li key={i} className="flex items-start gap-2 text-sm text-gray-300">
              <span style={{ color: cat.color }} className="shrink-0 mt-0.5 text-xs">✦</span>
              {rec}
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}
