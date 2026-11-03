def encrypt(plain_text, substitution_map):
    cipher_text = ""
    for char in plain_text:
        if char.isalpha():
            is_upper = char.isupper()
            char = char.upper()
            index = ord(char) - ord('A')
            cipher_char = substitution_map[index]
            cipher_text += cipher_char if is_upper else cipher_char.lower()
        else:
            cipher_text += char
    return cipher_text

def decrypt(cipher_text, substitution_map):
    reverse_map = {v: k for k, v in zip(substitution_map, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')}
    plain_text = ""
    for char in cipher_text:
        if char.isalpha():
            is_upper = char.isupper()
            char = char.upper()
            cipher_char = reverse_map[char]
            plain_text += cipher_char if is_upper else cipher_char.lower()
        else:
            plain_text += char
    return plain_text

# Peta substitusi
substitution_map = ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', 'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Z', 'X', 'C', 'V', 'B', 'N', 'M']

# Contoh penggunaan
plain_text = "ORF_EZY{ziol_ol_g_yqsx_wxz_lg_tq_ln}"
cipher_text = encrypt(plain_text, substitution_map)
print("Encrypted:", cipher_text)

decrypted_text = decrypt(cipher_text, substitution_map)
print("Decrypted:", decrypted_text)

