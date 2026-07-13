# iOS Reverse Engineering — Headbook CTF

**Skills:** IPA inspection, `strings`, Asset Catalog Tinkerer, Ghidra (iOS binaries), CyberChef

Seven flag-retrieval challenges against a sample iOS app ("Headbook") across two difficulty levels, plus an intro-level target, each solved with a different static (and occasionally light dynamic) analysis technique.

## Challenges

| # | Technique | Write-up |
|---|---|---|
| Intro Level 1 | `strings` ruled out hardcoded flag → found in app assets via Asset Catalog Tinkerer | [`intro-level1-asset-catalog.md`](challenge-writeups/intro-level1-asset-catalog.md) |
| v1 Challenge 1 | Flag hardcoded directly in `Info.plist`, found via `strings` | [`v1-challenge1-info-plist-strings.md`](challenge-writeups/v1-challenge1-info-plist-strings.md) |
| v1 Challenge 2 | Flag embedded in a PNG asset, found via Asset Catalog Tinkerer | [`v1-challenge2-asset-catalog.md`](challenge-writeups/v1-challenge2-asset-catalog.md) |
| v1 Challenge 3 | Ghidra static analysis — flag reconstructed from a logging function's `cf_x` parameter names | [`v1-challenge3-ghidra-log-params.md`](challenge-writeups/v1-challenge3-ghidra-log-params.md) |
| v1 Challenge 4 | Ghidra static analysis — flag reconstructed from struct names in `LoginViewController` | [`v1-challenge4-ghidra-struct-names.md`](challenge-writeups/v1-challenge4-ghidra-struct-names.md) |
| v1 Challenge 5 | Flag hardcoded in `Main.storyboardc`, found by direct file inspection | [`v1-challenge5-storyboard-strings.md`](challenge-writeups/v1-challenge5-storyboard-strings.md) |
| v2 Challenge 1 | Ghidra to locate the decryption routine/key/IV, then CyberChef to decrypt the hardcoded encrypted flag | [`v2-challenge1-hardcoded-key-decrypt.md`](challenge-writeups/v2-challenge1-hardcoded-key-decrypt.md) |

Each write-up above includes a short video walkthrough link. Flag screenshots for the challenges are in [`screenshots/`](screenshots).
