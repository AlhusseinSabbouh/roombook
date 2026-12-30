// The only place that calls the server.
import { forget, session } from '@/stores/session'

async function send(method, path, data) {
  const headers = { 'Content-Type': 'application/json' }
  if (session.token) headers.Authorization = `Token ${session.token}`

  const response = await fetch(`/api/${path}`, { method, headers, body: data && JSON.stringify(data) })
  const answer = await response.json().catch(() => ({}))
  if (response.status === 401) forget()
  if (!response.ok) {
    throw new Error(reason(answer) || `Something went wrong (error ${response.status}).`)
  }
  return answer
}

// The server answers {"detail": "..."} for a broken rule, or {"field": ["..."]} for a wrong field.
function reason(answer) {
  if (answer.detail) return answer.detail
  return Object.entries(answer)
    .map(([field, problems]) => `${field}: ${[].concat(problems).join(' ')}`)
    .join(' ')
}

export const signIn = (username, password) => send('POST', 'accounts/sign-in/', { username, password })

export const getHours = () => send('GET', 'rooms/hours/')
export const getRooms = () => send('GET', 'rooms/')
export const startRepair = (roomId, note) => send('POST', `rooms/${roomId}/start-repair/`, { note })
export const finishRepair = (roomId) => send('POST', `rooms/${roomId}/finish-repair/`)

export const getBookings = (date) => send('GET', `bookings/?date=${date}`)
export const bookRoom = (booking) => send('POST', 'bookings/', booking)
export const getMyBookings = () => send('GET', 'bookings/mine/')
export const renameBooking = (id, title) => send('POST', `bookings/${id}/rename/`, { title })

export const getReport = (kind, date) => send('GET', `reports/${kind}/?date=${date}`)
