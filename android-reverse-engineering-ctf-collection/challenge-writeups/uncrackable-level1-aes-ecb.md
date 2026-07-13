# Uncrackable Lvl1

1.Launched the app and found out that a `secret` must be inputted indicated that this is the flag.
2.Inspected the apk for any hardcoded flags but there were none.
3.Inspected the source code using jadx and found a class that includes an encrypted value, a key, and a strings indicated this is AES encryption.
4.Used `Cyberchef` to decrypt the value in ECB mode considering there was no IV and the text `I want to believe` was outputted
5.Verified the text in the app proving it is the correct `secret`

### Flag: I want to believe
### Video: https://youtu.be/6cyyFdJaC9U