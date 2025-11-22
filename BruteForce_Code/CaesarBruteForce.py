def caesar_bruteforce(ciphertext):
    """
    Melakukan brute-force dekripsi pada Caesar Cipher.

    Args:
        ciphertext (str): Teks terenkripsi (cipherteks).

    Returns:
        list: Daftar tuple berisi (key, plaintext hasil dekripsi).
    """
    results = []
    # Caesar Cipher memiliki 26 kemungkinan geseran (0-25).
    # Geseran 0 (key=0) adalah plaintext asli.
    # Kita mulai dari key=1 karena key=0 tidak mendekripsi.
    for key in range(1, 26):
        plaintext = ""
        for char in ciphertext:
            if 'A' <= char <= 'Z':
                # Dekripsi huruf kapital: (C - K) mod 26
                char_index = ord(char) - ord('A')
                # Penjumlahan + 26 dijamin hasilnya positif sebelum modulus
                decrypted_index = (char_index - key + 26) % 26
                decrypted_char = chr(decrypted_index + ord('A'))
                plaintext += decrypted_char
            elif 'a' <= char <= 'z':
                # Dekripsi huruf kecil: (c - k) mod 26
                char_index = ord(char) - ord('a')
                decrypted_index = (char_index - key + 26) % 26
                decrypted_char = chr(decrypted_index + ord('a'))
                plaintext += decrypted_char
            else:
                # Karakter lain (spasi, tanda baca, dll.) dibiarkan
                plaintext += char

        results.append((key, plaintext))

    return results


ciphertext = "DPDQ"

print(f"Cipherteks: **{ciphertext}**\n")
print("--- Hasil Brute-Force ---")

decryption_results = caesar_bruteforce(ciphertext)

for key, plaintext in decryption_results:
    if key <= 26:
        print(f"Key {key:02}: {plaintext}")
    
