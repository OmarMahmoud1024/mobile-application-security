import hashlib
import itertools
import string

target = "84e343a0486ff05530df6c705c8bb4"
print("Password hash found:","",target)

def app_md5(word):
    digest = hashlib.md5(word.encode()).digest()
    return ''.join(format(b, 'x') for b in digest)

for length in range(1, 9):
    for chars in itertools.product(string.ascii_lowercase, repeat=length):
        decoded_hash = ''.join(chars)

        if app_md5(decoded_hash) == target:
            print("decoded hash:", decoded_hash)
            exit()
print("decoding faile")
