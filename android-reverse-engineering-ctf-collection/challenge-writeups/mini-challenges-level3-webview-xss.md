# Mini Android Challenges

## Challenge 3

1.I opened the apk in jadx to investigate the source code, and found the `ChallengeThree` class
3.I noticed that the app uses a `WebView` and enables javascript using `setJavaScriptEnabled(true)`
4.The input from the textbox is passed directly into `webView.loadData()` as `text/html`
5.This means the app is rendering the user input as html instead of normal text
6.I tested this by entering an html payload in the input box
7.The payload executed and showed an alert, proving that the WebView is vulnerable to XSS

### Payload used:

<img src=x onerror=alert(1)>

### Result:

The app showed a JavaScript alert with `1`, confirming that javascript execution worked inside the WebView.

### Video: https://youtu.be/PbYYEX4oiMs