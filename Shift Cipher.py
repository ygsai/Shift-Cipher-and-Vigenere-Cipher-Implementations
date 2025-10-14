def shiftcipher_encrypt(message, key):
    cipher = []
    for char in message:
        if char.isalpha():
            uppercase_char = char.upper()#convert to upper and then get their order
            char_ascii_val = ord(uppercase_char)
            offset = ord('A')#ascii of a upper"65"
            ordered_char=char_ascii_val-offset#the req. alpha vals for cipher
            shifted = (ordered_char+key)%26 
            ascii_char_val=shifted+offset
            ascii_char=chr(ascii_char_val)
            cipher.append(ascii_char)
        else:
            cipher.append(char)#append if not alphabetic 
    return ''.join(cipher)

def shift_decrypt(cipher, key):
    message = []
    for char in cipher:
        if char.isalpha():
            uppercase_char = char.upper()
            char_ascii_val = ord(uppercase_char)
            offset = ord('A')
            ordered_char=char_ascii_val-offset
            shifted = (ordered_char-key)%26 
            ascii_char_val=shifted+offset
            ascii_char=chr(ascii_char_val)
            message.append(ascii_char)
        else:
            message.append(char)
    return ''.join(message)

test_cases = [("WORLD",3),("HELLO WORLD",3),("SECURITY IS IMPORTANT",7),
    ("CRYPTOGRAPHY IS FUN",4),("WELCOME TO THE LAB",10),
    ("KEEP YOUR PASSWORD SAFE",13),("DATA ENCRYPTION PROJECT",5)]
print("Shift Cipher Results:")
print(" ")
for i, (plain_txt, key) in enumerate(test_cases, 1):
    enc_txt = shiftcipher_encrypt(plain_txt, key)
    dec_txt = shift_decrypt(enc_txt, key)
    print(f"Message #{i}: {plain_txt}")
    print(f"Shift Key: {key}")
    print(f"Encrypted: {enc_txt}")
    print(f"Decrypted: {dec_txt}")
    print(" ")

 