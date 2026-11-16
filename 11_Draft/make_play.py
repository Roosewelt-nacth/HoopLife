"""Builds play.html (the walkable circuit on its own page) from the earlier site build.
 - drops the painted landing hero; hides the long content sections (kept hidden so the scripts keep working)
 - points the checkpoint buttons and header links at the new home.html
 - defaults to the Night theme (red glow on black) to match the new direction
Run:  python make_play.py   (after python ../06_Site/build.py)"""
import io, os, re
here = os.path.dirname(os.path.abspath(__file__))
s = io.open(os.path.join(here, "..", "06_Site", "HoopLife-Site.html"), encoding="utf-8").read()

# 1. remove the painted landing hero
s = re.sub(r'<section class="cover" id="cover">.*?</section>\s*(?=<section class="hero" id="world">)', "", s, count=1, flags=re.S)
# 2. hide everything between the circuit and the footer (JS still finds its elements)
a = s.index('<section class="play" id="runs">'); b = s.index("</main>", a)
s = s[:a] + '<div hidden id="hiddenSections">' + s[a:b] + "</div>" + s[b:]
# 3. links go to the new home page
s = s.replace('href: "#', 'href: "home.html#')
s = s.replace('<a class="pill cta" href="#join">Join</a>', '<a class="pill cta" href="home.html#join">Home</a>')
s = s.replace('<a class="brand" href="#top"', '<a class="brand" href="home.html"')
s = s.replace('<a class="pill" href="#runs">Skip to the plain site ↓</a>', '<a class="pill" href="home.html#runs">Back to the site</a>')
s = s.replace("../", "../").replace('href="intro-video.html"', 'href="../05_Intro-v1/HoopLife-Intro.html"')
# 4. night theme by default, and a page title
s = s.replace('theme = "day"; try { theme = localStorage.getItem("hl_theme") || "day"; }', 'theme = "night"; try { theme = localStorage.getItem("hl_theme_play") || "night"; }')
s = s.replace('localStorage.setItem("hl_theme", theme)', 'localStorage.setItem("hl_theme_play", theme)')
s = s.replace('<body class="t-day">', '<body class="t-night">').replace("<title>HoopLife Community · Chennai</title>", "<title>HoopLife · Run the circuit · DRAFT</title>")
s = s.replace('var _t=localStorage.getItem("hl_theme")', 'var _t=localStorage.getItem("hl_theme_play")')
io.open(os.path.join(here, "play.html"), "w", encoding="utf-8", newline="\n").write(s)
print("play.html written", len(s))
