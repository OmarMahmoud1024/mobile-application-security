# KGB Messenger

## Challenge (Login)

1. Inspected the app using jadx and located the LoginActivity class to understand the login logic
2. Found that the username is compared against a string resource using `getResources().getString(R.string.username)`
3. Searched for the username string in `strings.xml` using grep and found the value codenameduchess
4. Observed that the password is hashed using MD5, and the MD5 hash is generated using `String.format("%x", b)`, which does not zero-pad bytes.
5. Located the stored password hash in strings.xml using grep, which was `84e343a0486ff05530df6c705c8bb4`
6. Recreated the same hashing logic in Python and brute-forced lowercase passwords until a match was found
7. Logged into the app using the credentials to see the flag

### Flag: FLAG{G00G13_PR0}

### Video: https://youtu.be/-VhhcQdlA3E
