print("Datum (datetime.date)")
from datetime import date, datetime, timedelta

# Aktuelles Datum
heute = date.today()
print("Wert von heute:", heute)
print("Typ von heute:", type(heute))

# Erstellen eines Datums
geburt = date(1990, 7, 14)
print("Wert von geburt:", geburt)
print("Typ von geburt:", type(geburt))

# Komponenten auslesen
print("Jahr/Monat/Tag:", heute.year, heute.month, heute.day)

# Wochentag (0=Montag, 6=Sonntag)
print("Wochentag von heute (0=Mo):", heute.weekday())

