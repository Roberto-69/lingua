"""Prende la pagina dell'artifact (index.html) e la rende installabile sul telefono:
aggiunge manifest, icone e service worker. Si rilancia ogni volta che si aggiorna index.html."""
import io, os, re, hashlib
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(D, "index.html")
s = io.open(P, encoding="utf-8").read()
HEAD = '''<!-- sito -->
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#ef5f12">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Lingua">
<link rel="icon" href="img/icon-192.png">
<link rel="apple-touch-icon" href="img/icon-180.png">
<!-- /sito -->
'''
SW = '''<!-- sito -->
<script>if("serviceWorker" in navigator&&location.protocol==="https:")addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));</script>
<!-- /sito -->
'''
s = re.sub(r"<!-- sito -->.*?<!-- /sito -->\n", "", s, flags=re.S)
s = s.replace("<title>Lingua</title>\n", "<title>Lingua</title>\n" + HEAD, 1)
s = s.replace("</body>", SW + "</body>", 1)
assert s.count("<!-- sito -->") == 2
io.open(P, "w", encoding="utf-8", newline="").write(s)
# versione della cache = impronta dei file, così il telefono prende sempre l'ultima
h = hashlib.sha256()
for root, _, files in os.walk(D):
    if ".git" in root or "tools" in root: continue
    for f in sorted(files):
        if f != "sw.js": h.update(open(os.path.join(root, f), "rb").read())
sw = os.path.join(D, "sw.js")
t = io.open(sw, encoding="utf-8").read()
t = re.sub(r'const CACHE="[^"]*"', 'const CACHE="lingua-' + h.hexdigest()[:10] + '"', t)
io.open(sw, "w", encoding="utf-8", newline="").write(t)
print("ok", h.hexdigest()[:10])
