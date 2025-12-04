# Original bugged code:
# 
# def encode(text, key):
#     cipher = make_cipher(key)

#     ciphertext_chars = []
#     for i in text:
#         ciphered_char = chr(65 + cipher.index(i))
#         ciphertext_chars.append(ciphered_char)

#     return "".join(ciphertext_chars)


# def decode(encrypted, key):
#     cipher = make_cipher(key)

#     plaintext_chars = []
#     for i in encrypted:
#         plain_char = cipher[65 - ord(i)]
#         plaintext_chars.append(plain_char)

#     return "".join(plaintext_chars)


# def make_cipher(key):
#     alphabet = [chr(i + 98) for i in range(1, 26)]
#     cipher_with_duplicates = list(key) + alphabet

#     cipher = []
#     for i in range(0, len(cipher_with_duplicates)):
#         if cipher_with_duplicates[i] not in cipher_with_duplicates[:i]:
#             cipher.append(cipher_with_duplicates[i])

#     return cipher

# # When you run this file, these next lines will show you the expected
# # and actual outputs of the functions above.
# print(f"""
#  Running: encode("theswiftfoxjumpedoverthelazydog", "secretkey")
# Expected: EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL
#   Actual: {encode('theswiftfoxjumpedoverthelazydog', 'secretkey')}
# """)

# print(f"""
#  Running: decode("EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL", "secretkey")
# Expected: theswiftfoxjumpedoverthelazydog
#   Actual: {decode('EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL', 'secretkey')}
# """)


# Debugged code:
# Problem 1:
# 
# ValueError: 'a' is not in list
# 
# The line alphabet = [chr(i + 98) for i in range(1, 26)]
# creates a list of lowercase letters starting from 'c' (ASCII 99)
# and going up to 'z' (ASCII 122). It skips the first letter 'a' (ASCII 97).
# The text you are trying to encode, 'theswiftfoxjumpedoverthelazydog',
# contains the character 'a' at the end. When the encode function
# processes the character 'a', it calls cipher.index(i)
# (which is cipher.index('a')). Since 'a' is not in the cipher list,
# Python raises a ValueError.
# 
# Fixed by changing
#   alphabet = [chr(i + 98) for i in range(1, 26)]
# to 
#   alphabet = [chr(i + 97) for i in range(26)] 
# 
# Problem 2:
#  
# Error in decode function
# 
# The line plain_char = cipher[65 - ord(i)] attempts to use
# subtraction (65 - ord(i)) to find the index of the character
# in the cipher list, which will always result in a negative
# number or a very large index that is outside the bounds of the
# list, leading to an IndexError. 
# 
# To decode correctly, you need to find the position of the
# encrypted uppercase character relative to the start of the
# uppercase alphabet ('A') and use that position to index into
# your cipher list to retrieve the original lowercase character.
# 
# Fixed by changing
#   plain_char = cipher[65 - ord(i)]
# to
#   plain_char = cipher[ord(i) - 65]




def encode(text, key):
    cipher = make_cipher(key)

    ciphertext_chars = []
    for i in text:
        ciphered_char = chr(65 + cipher.index(i))
        ciphertext_chars.append(ciphered_char)

    return "".join(ciphertext_chars)


def decode(encrypted, key):
    cipher = make_cipher(key)

    plaintext_chars = []
    for i in encrypted:
        plain_char = cipher[ord(i) - 65]
        plaintext_chars.append(plain_char)

    return "".join(plaintext_chars)


def make_cipher(key):
    alphabet = [chr(i + 97) for i in range(26)]
    cipher_with_duplicates = list(key) + alphabet

    cipher = []
    for i in range(0, len(cipher_with_duplicates)):
        if cipher_with_duplicates[i] not in cipher_with_duplicates[:i]:
            cipher.append(cipher_with_duplicates[i])

    return cipher

# When you run this file, these next lines will show you the expected
# and actual outputs of the functions above.
print(f"""
 Running: encode("theswiftfoxjumpedoverthelazydog", "secretkey")
Expected: EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL
  Actual: {encode('theswiftfoxjumpedoverthelazydog', 'secretkey')}
""")

print(f"""
 Running: decode("EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL", "secretkey")
Expected: theswiftfoxjumpedoverthelazydog
  Actual: {decode('EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL', 'secretkey')}
""")

