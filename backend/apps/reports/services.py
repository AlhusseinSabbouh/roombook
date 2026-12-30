from datetime import timedelta

from apps.bookings.models import Booking
from apps.rooms.models import Room


def day_report(d):
    res = []
    for r in Room.objects.all():
        x = Booking.objects.filter(room=r, date=d)
        n = 0
        m = 0
        for b in x:
            n += 1
            m += (b.end.hour * 60 + b.end.minute) - (b.start.hour * 60 + b.start.minute)
        if len(x) > 0:
            a = round(m / n)
        else:
            a = 0
        res.append({"room": r.name, "meetings": n, "minutes": m, "average": a})
    return res


def week_report(d):
    d1 = d - timedelta(days=d.weekday())
    d2 = d1 + timedelta(days=6)
    res = []
    for r in Room.objects.all():
        x = Booking.objects.filter(room=r, date__gte=d1, date__lte=d2)
        if len(x) == 0:
            continue
        n = 0
        m = 0
        for b in x:
            n += 1
            m += (b.end.hour * 60 + b.end.minute) - (b.start.hour * 60 + b.start.minute)
        a = m // n
        res.append({"room": r.name, "meetings": n, "minutes": m, "average": a})
    return res
