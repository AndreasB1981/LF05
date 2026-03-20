# Cäsar-Chiffre bruteforcen
#
# Schreibe ein Programm, das alle möglichen Lösungen
# eines Cäsar-chiffrierten Strings ausgibt.
#
# Was bedeutet "vxumxgssokxkt sginz yvgyy"?
#
# Wer die Cäsar-Chiffre nicht kennt: https://de.wikipedia.org/wiki/Caesar-Verschlüsselung



def caesar_bruteforce(ciphertext):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for shift in range(1, 26):
        result = ""
        for char in ciphertext:
            if char in alphabet:
                index = (alphabet.index(char) - shift) % 26
                result += alphabet[index]
            else:
                result += char
        print(f"Shift {shift:02d}: {result}")

# Beispieltext
ciphertext = "vxumxgssokxkt sginz yvgyy"
caesar_bruteforce(ciphertext)

ciphertext = "kdoor lku olhehq"
caesar_bruteforce(ciphertext)