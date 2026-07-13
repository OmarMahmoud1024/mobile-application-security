# Mobile Application Security

Reverse engineering and static/dynamic analysis of iOS and Android apps, plus a full defensive scanner for a real Android CVE — three assignments from the *Security of Mobile Devices* (SMD) course, UPB.

## Skills demonstrated

| Area | Tools / Technologies | Project |
|---|---|---|
| iOS static analysis | `strings`, IPA/plist inspection, Asset Catalog Tinkerer, storyboard analysis | [`ios-reverse-engineering-headbook-ctf`](ios-reverse-engineering-headbook-ctf) |
| iOS binary reverse engineering | Ghidra (function/struct analysis), CyberChef decryption | [`ios-reverse-engineering-headbook-ctf`](ios-reverse-engineering-headbook-ctf) |
| Android static analysis | `jadx`, `apktool`, `strings`/`grep`, AndroidManifest/resource analysis | [`android-reverse-engineering-ctf-collection`](android-reverse-engineering-ctf-collection) |
| Android dynamic analysis | Emulator/device testing, `adb`, `logcat`, WebView exploitation (XSS) | [`android-reverse-engineering-ctf-collection`](android-reverse-engineering-ctf-collection) |
| Applied crypto in RE context | AES-ECB identification via CyberChef, MD5 hash bruteforcing, Base64/Caesar decoding | [`android-reverse-engineering-ctf-collection`](android-reverse-engineering-ctf-collection) |
| Android platform security research | APK signing schemes (v1/v2/v3), CVE-2017-13156 (Janus), Python static-analysis tooling | [JanusGuard ↗](https://github.com/Dave080302/JanusGuard) *(team project, hosted on my teammate's account — see below)* |

## Projects

- **[ios-reverse-engineering-headbook-ctf](ios-reverse-engineering-headbook-ctf)** — 7 iOS CTF challenges against a sample app ("Headbook") and an intro-level target: extracting flags from `Info.plist`, asset catalogs, and storyboards via static inspection, and from decompiled logic and struct names via Ghidra, including one requiring CyberChef to decrypt a hardcoded AES-encrypted value once the key/IV were recovered from the binary.
- **[android-reverse-engineering-ctf-collection](android-reverse-engineering-ctf-collection)** — 7 Android CTF challenges: extracting flags from compiled resources (`resources.arsc`), breaking a broken MD5 hashing scheme in a login flow via bruteforce, exploiting a `WebView` with JavaScript enabled to trigger XSS, decrypting an AES-ECB "uncrackable" value, and reverse-engineering a multi-threaded flag-reconstruction obfuscation scheme (including a from-scratch Python solver that parses the decompiled Java to recover thread ordering and apply the underlying Caesar shift).
- **[JanusGuard](https://github.com/Dave080302/JanusGuard)** *(external, team project with David-Tudor Anghel)* — a from-scratch Python static analyzer that detects Android CVE-2017-13156 ("Janus") signature-bypass risk indicators in APK files: signing-scheme detection (v1/v2/v3), DEX/ZIP structural anomaly checks, a risk-scoring engine, and Markdown/HTML/JSON reporting, backed by a 47-test pytest suite. This is my assignment 3 for the course; the repository lives under my teammate's account, linked here for visibility.

Every individual challenge write-up in this repo includes a short video walkthrough link.

## Author

Omar Mahmoud — Security of Mobile Devices (SMD), University Politehnica of Bucharest.
