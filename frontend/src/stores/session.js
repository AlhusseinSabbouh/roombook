// Who is signed in. The browser remembers it after a reload.
import { reactive } from 'vue'

const KEY = 'roombook'
const saved = JSON.parse(localStorage.getItem(KEY) || 'null')

export const session = reactive({ token: saved?.token || null, user: saved?.user || null })

export function remember({ token, user }) {
  Object.assign(session, { token, user })
  localStorage.setItem(KEY, JSON.stringify({ token, user }))
}

export function forget() {
  Object.assign(session, { token: null, user: null })
  localStorage.removeItem(KEY)
}
