import base64
from cryptography.hazmat.primitives import serialization
from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import pad

ENC_PUBLIC_KEY = "MCowBQYDK2VuAyEA49QOXeFYy9H4bkiYl4HsWGEc7J0uy8JLOKNVIY2PfTI="
ENC_PRIVATE_KEY = "MC4CAQAwBQYDK2VuBCIEICiY3HCZX8dptCpiBMwQ3B/AcnSj74j5KBNi5//MdDlC"

private_key = serialization.load_der_private_key(
    base64.b64decode(ENC_PRIVATE_KEY),
    password=None
)
public_key = serialization.load_der_public_key(
    base64.b64decode(ENC_PUBLIC_KEY)
)
shared_key = private_key.exchange(public_key)

cipher = AES.new(shared_key, AES.MODE_ECB)
plaintext = "hello-ondc"
ct = cipher.encrypt(pad(plaintext.encode('utf-8'), AES.block_size))
print(base64.b64encode(ct).decode())
