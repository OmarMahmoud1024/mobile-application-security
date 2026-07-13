# KGB Messenger

## Challenge (Alerts)

1.Started by running the app on the Android emulator to observe its behavior
2.The app immediately showed an `Integrity Error` message indicating it only runs on Russian devices, so I moved to static analysis
3.Decompiled the APK using `APKTool` to inspect the app structure and files
4.Checked the AndroidManifest.xml to identify the entry point of the app, which led to MainActivity
5.Opened the app in `JADX` and inspected MainActivity, where i found that in the onCreate function, the app performs two checks: A fake check for the device being “Russia”, and a second check comparing the system USER variable with a string resource R.string.User
6.Followed the reference R.string.User, which pointed to a resource ID `0x7f0d0000`
7.Located the ID using recursive `grep`, confirming it corresponds to the string resource named `User`
8.Searched for the User string in strings.xml and found a Base64 encoded value which when decoded revealed the flag

### Flag: FLAG{57ERL1NG_4RCH3R}

### Video: https://youtu.be/nT1EMNyh7zc


