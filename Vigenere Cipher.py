def vigenere_cipher_encrypt(message, keyword):
    cipher = []
    keyword = keyword.upper() 
    keyword_len = len(keyword)  # how many chars in key
    key_index = 0  # position of the key char
    for char in message:
        if char.isalpha():
            key_char = keyword[key_index%keyword_len]  # to get the right char in key
            key = ord(key_char)-ord('A')  # correct shifted val in cipher
            uppercase_char = char.upper()
            offset = ord('A')  # ascii of 'A'(65)
            char_ascii_val = ord(uppercase_char)
            ordered_char = char_ascii_val-offset
            shifted = (ordered_char+key)%26
            ascii_char_val=shifted+offset
            ascii_char=chr(ascii_char_val)
            cipher.append(ascii_char)  
            key_index += 1
        else:
            cipher.append(char)
    return ''.join(cipher)

def vigenere_cipher_decrypt(cipher, keyword):
    message = []
    keyword = keyword.upper()  
    keyword_len = len(keyword)
    key_index = 0
    for char in cipher:
        if char.isalpha():
            key_char = keyword[key_index%keyword_len]  # to get the right char in key
            key = ord(key_char)-ord('A')  # correct shifted val in cipher
            uppercase_char = char.upper()
            offset = ord('A')  # ascii of 'A'(65)
            char_ascii_val = ord(uppercase_char)
            ordered_char = char_ascii_val-offset
            shifted = (ordered_char-key)%26
            ascii_char_val=shifted+offset
            ascii_char=chr(ascii_char_val)
            message.append(ascii_char)  
            key_index += 1
        else:
            message.append(char)
    return ''.join(message)

test_cases = [("NETWORK SECURITY","GUARD"),("HELLO WORLD","LEMON"),
    ("SECURITY IS IMPORTANT","WATER"),("CRYPTOGRAPHY IS FUN","MANGO"),
    ("WELCOME TO THE LAB","CLOUD"),("KEEP YOUR PASSWORD SAFE","TIGER"),
    ("DATA ENCRYPTION PROJECT","BRAIN")]
print("Vigenere Cipher Results:")
print(" ")
for plain_txt, keyword in test_cases:
    enc_txt = vigenere_cipher_encrypt(plain_txt, keyword)
    dec_txt = vigenere_cipher_decrypt(enc_txt, keyword)
    print(f"Message: {plain_txt}")
    print(f"Vigenere Key: {keyword}")
    print(f"Encrypted: {enc_txt}")
    print(f"Decrypted: {dec_txt}")
    print(" ")
