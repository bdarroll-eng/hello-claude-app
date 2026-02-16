import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    // Proxy: when React calls /api/*, forward it to Flask on port 5050
    proxy: {
      '/api': 'http://localhost:5050'
    }
  }
})
