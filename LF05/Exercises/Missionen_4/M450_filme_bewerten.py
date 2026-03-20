aufgabe3 = "Lieblingsfilme bewerten"

# Erstelle eine Liste filme mit 3 Tupeln, z. B.: ("Inception", 9)
#
# Gib alle Filme mit Bewertung formatiert aus:
# z.B.: "Inception hat eine Bewertung von 9."
#
# Finde den Film mit der höchsten Bewertung und gib ihn extra aus.

filme = [("Inception", 9), ("The Matrix", 8), ("Interstellar", 10)]
print(filme)

for titel, bewertung in filme:
    print(f"{titel} hat eine Bewertung von {bewertung}.")

bester_film = max(filme, key=lambda x: x[1])
print(f"\n{bester_film[0]} hat die höchste Bewertung mit {bester_film[1]}.")

