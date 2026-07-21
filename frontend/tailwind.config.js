/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        surface: {
          950: '#08090b',
          900: '#0e1013',
          850: '#15181d',
          800: '#1c2027',
          700: '#272c35',
          600: '#3a414d',
        },
        accent: {
          DEFAULT: '#e0393e',
          soft: '#f0666a',
          muted: '#7a1f22',
        },
        highlight: {
          DEFAULT: '#3b82f6',
          soft: '#60a5fa',
        },
        severity: {
          critical: '#dc2626',
          high: '#ea580c',
          medium: '#d97706',
          low: '#0891b2',
          info: '#64748b',
        },
      },
      fontFamily: {
        sans: ['Inter', 'Segoe UI', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'Cascadia Code', 'Consolas', 'monospace'],
      },
      keyframes: {
        'fade-in': {
          from: { opacity: '0', transform: 'translateY(4px)' },
          to: { opacity: '1', transform: 'translateY(0)' },
        },
      },
      animation: {
        'fade-in': 'fade-in 180ms ease-out',
      },
    },
  },
  plugins: [],
};