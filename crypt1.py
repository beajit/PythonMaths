from Crypto.Cipher import AES
# Encryption
encryption_suite = AES.new('This is a key12312345678', AES.MODE_CBC, 'This is an IV456')
plain_text="A really secret message. Not for prying eyes.   "
len = len(plain_text)
remainder=len%16
if remainder >0:
	remainder=16-remainder
trailing_spaces=" "
trailing_spaces=trailing_spaces*remainder
plain_text=plain_text+trailing_spaces
cipher_text = encryption_suite.encrypt(plain_text)
print cipher_text
# Decryption
plaint_text=""
decryption_suite = AES.new('This is a key12312345678', AES.MODE_CBC, 'This is an IV456')
plain_text = decryption_suite.decrypt(cipher_text)
print plain_text
