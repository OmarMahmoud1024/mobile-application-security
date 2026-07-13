# Headbook IOS CTFs lv2

## Challenge 1

1. I started this challenge by looking for a hardcoded flag using `strings`
2. Found an encrypted flag and started looking for a hardcoded key
3. Found the encryption key and started searching for the decryption function in `ghidra` to learn the decryption method
4. The decryption function, along with the correct key length and IV were in the source code
5. Used the paraemeters I found to decrypt the flag using Cyberchef's decryption tool

### Flag: flag-71F5243A-A55D-4E97-893A-8C3C4B34A938

### Video: https://youtu.be/PyDQsUbAlCs
