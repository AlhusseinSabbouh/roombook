// Days are "2027-01-04" and times are "09:30", as in the API.
export const minutes = (clock) => Number(clock.slice(0, 2)) * 60 + Number(clock.slice(3, 5))

const two = (number) => String(number).padStart(2, '0')

export const isoDay = (day) => `${day.getFullYear()}-${two(day.getMonth() + 1)}-${two(day.getDate())}`

export const today = () => isoDay(new Date())

export function moveDay(iso, days) {
  const day = new Date(`${iso}T12:00`)
  day.setDate(day.getDate() + days)
  return isoDay(day)
}

export const longDay = (iso) =>
  new Date(`${iso}T12:00`).toLocaleDateString('en-GB', {
    weekday: 'long',
    day: 'numeric',
    month: 'long',
  })
