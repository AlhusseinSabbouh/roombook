import { fileURLToPath, URL } from 'node:url'
import vue from '@vitejs/plugin-vue'
import { defineConfig } from 'vite'

// lab.py passes the ports. These are the defaults for `npm run dev`.
const apiPort = process.env.API_PORT || 8000
const webPort = Number(process.env.WEB_PORT || 5173)

export default defineConfig({
  plugins: [vue()],
  resolve: { alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) } },
  server: {
    host: '127.0.0.1',
    port: webPort,
    strictPort: true,
    allowedHosts: ['.app.github.dev'],
    proxy: { '/api': `http://127.0.0.1:${apiPort}` },
  },
})
