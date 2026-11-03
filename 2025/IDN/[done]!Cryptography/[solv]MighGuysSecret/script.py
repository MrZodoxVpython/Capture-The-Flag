import string

# Extended alphabet including digits and lowercase letters
alphabet = string.digits + string.ascii_lowercase
alphabet_size = len(alphabet)

# Ciphertext and key
ciphertext = "v067j1723qk40f5v33z656afwse60kdf67u9606"
key = "idnmantab"

# Generate the full key to match ciphertext length
full_key = (key * ((len(ciphertext) // len(key)) + 1))[:len(ciphertext)]

# Vigenère decryption function
def vigenere_decrypt(ciphertext, key, alphabet):
    decrypted = []
    for c_char, k_char in zip(ciphertext, key):
        if c_char in alphabet and k_char in alphabet:
            c_index = alphabet.index(c_char)
            k_index = alphabet.index(k_char)
            decrypted_index = (c_index - k_index) % len(alphabet)
            decrypted.append(alphabet[decrypted_index])
        else:
            decrypted.append(c_char)
    return ''.join(decrypted)

# Decrypt the text
plaintext = vigenere_decrypt(ciphertext, full_key, alphabet)
print("Decrypted:", plaintext)

