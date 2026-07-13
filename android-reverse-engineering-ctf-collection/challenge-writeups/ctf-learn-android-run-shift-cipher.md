# CTF Learn, Android, run

1. I started this challenge by using the android emulator to start up to see what happens when it runs
2. The app only had one button that when clicked, keeps running until the app is closed, so the flag or a hint must be in the background
3. Checked the logs using logcat but there were no useful info so i started looking for the button listener in jadx
4. Found that the button lead to a function that creates a directory `/roman`, and a `result.txt` in that directory, and appends a lot of text in this file
5. After viewing the text file using adb with the application running, it appeared that the text is saved in fragments and then is replaced with the next value, so it had to be extracted all together to retreive the flag
6. After retreiving the full text, it was obvious that the text contains a flag, and that it's a shift cipher due to the flag's patter being visible in the text, the shift was applied and the flag was revealed

### Flag: FLAG{Ch4ll4ng3-5UcC33D3d-c0nt1nUe!}

### Video: https://youtu.be/YNJ3GbT-7S0





