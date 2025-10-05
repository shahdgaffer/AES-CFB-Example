from Crypto.Cipher import AES
import os


def cfb_encrypt(key, plaintext):
    iv = os.urandom(16)
    cipher = AES.new(key, AES.MODE_CFB, iv=iv)
    ciphertext = cipher.encrypt(plaintext)
    return iv, ciphertext

def cfb_decrypt(key, iv, ciphertext):
    cipher = AES.new(key, AES.MODE_CFB, iv=iv)
    plaintext = cipher.decrypt(ciphertext)
    return plaintext


key = b"communication333"  
plaintext = b"shahdahmedgaffer"  


iv, ciphertext = cfb_encrypt(key, plaintext)
print("IV (Initialization Vector):", iv.hex())
print("key:", key.decode('utf-8'))
print("plaintext:", plaintext.decode('utf-8'))
print("Ciphertext:", ciphertext.hex())
decrypted_plaintext = cfb_decrypt(key, iv, ciphertext)
print("Decrypted Plaintext:", decrypted_plaintext.decode('utf-8'))