/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'aqi-good': '#22c55e',
        'aqi-satisfactory': '#84cc16',
        'aqi-moderate': '#eab308',
        'aqi-poor': '#f97316',
        'aqi-very-poor': '#ef4444',
        'aqi-severe': '#7f1d1d',
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
      },
    },
  },
  plugins: [],
}
