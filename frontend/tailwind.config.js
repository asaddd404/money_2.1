/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#6D28D9',
          dark: '#4C1D95',
          light: '#A78BFA',
        },
        accent: {
          DEFAULT: '#22C55E',
          light: '#86EFAC',
        },
        surface: '#FFFFFF',
        background: '#F8FAFC',
        'text-main': '#1E293B',
        'text-secondary': '#64748B',
      },
      fontFamily: {
        sans: ['Plus Jakarta Sans', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        'xl': '0.75rem',
        '2xl': '1rem',
      },
      boxShadow: {
        'soft': '0 2px 15px -3px rgba(109, 40, 217, 0.08), 0 10px 20px -2px rgba(109, 40, 217, 0.06)',
      },
    },
  },
  plugins: [],
}
