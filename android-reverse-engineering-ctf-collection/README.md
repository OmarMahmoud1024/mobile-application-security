# Android Reverse Engineering CTF Collection

**Skills:** `jadx`, `apktool`, `strings`/`grep`, `adb`/`logcat`, WebView/XSS, AES-ECB identification, MD5 bruteforcing

Seven Android flag-retrieval challenges, ranging from trivial static extraction to full decompiled-source analysis with custom Python solvers.

## Challenges

| # | Technique | Write-up |
|---|---|---|
| Hacktivity CTF Mobile One | Flag hardcoded in compiled `resources.arsc`, found via `strings`/`grep` on the unzipped APK | [`hacktivity-mobile-one-resources-arsc.md`](challenge-writeups/hacktivity-mobile-one-resources-arsc.md) |
| KGB Messenger — Login | `jadx` decompilation found a broken MD5 scheme (`String.format("%x", b)` doesn't zero-pad bytes); recreated the hashing logic in Python and bruteforced the password | [`kgb-messenger-login-md5-bruteforce.md`](challenge-writeups/kgb-messenger-login-md5-bruteforce.md), code: [`kgb_login_decode_the_hash.py`](kgb_login_decode_the_hash.py) |
| CTF Learn, Android, run | Reverse-engineered a multi-threaded obfuscation scheme where flag fragments were scattered across decompiled Java classes; wrote a Python script to parse the decompiled source, recover thread ordering, and apply the underlying Caesar shift | [`ctf-learn-android-run-shift-cipher.md`](challenge-writeups/ctf-learn-android-run-shift-cipher.md), code: [`ctf_learn_android_run_solve.py`](ctf_learn_android_run_solve.py) |
| Uncrackable Level 1 | Located an AES-ECB encrypted value + key in decompiled source via `jadx`; decrypted with CyberChef (no IV needed in ECB mode) | [`uncrackable-level1-aes-ecb.md`](challenge-writeups/uncrackable-level1-aes-ecb.md) |
| Mini Android Challenges — Level 3 | Found a `WebView` with JavaScript enabled rendering raw user input as HTML; confirmed reflected XSS with `<img src=x onerror=alert(1)>` | [`mini-challenges-level3-webview-xss.md`](challenge-writeups/mini-challenges-level3-webview-xss.md) |
| Mini Android Challenges — Level 5 | Found and decoded a Base64-encoded flag string embedded in decompiled source | [`mini-challenges-level5-base64-broadcast.md`](challenge-writeups/mini-challenges-level5-base64-broadcast.md) |
| KGB Messenger — Alerts | Bypassed a fake device-region check, traced a resource-ID reference through the compiled resources with recursive `grep`, and decoded the resulting Base64 string | [`kgb-messenger-alerts-base64-resource.md`](challenge-writeups/kgb-messenger-alerts-base64-resource.md) |

## Code

- **`kgb_login_decode_the_hash.py`** — recreates the app's broken (non-zero-padded) MD5 hex-encoding scheme and bruteforces lowercase password candidates against the leaked hash.
- **`ctf_learn_android_run_solve.py`** — parses decompiled Java source directly (regex-based extraction of thread-registration order and embedded char/long fields), reconstructs the scattered ciphertext fragments in the correct order, and applies a Caesar shift to recover the flag — full static automation with no manual reassembly.

Each write-up includes a short video walkthrough link.
