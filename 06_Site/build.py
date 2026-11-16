"""Builds HoopLife-Site.html: splices the approved Funko ninja + B1 ball code (lines 55-292 of the mascot page, unchanged)
into src-site.html.  Run:  python build.py"""
import io, os
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "..", "03_Mascot", "funko-ninja", "HoopLife-Funko-Ninja.html")
lines = io.open(src, encoding="utf-8").read().split("\n")
figure = "\n".join(lines[54:292])
figure = figure.replace('(function () {', '', 1).replace('"use strict";', '', 1)      # the site wraps everything in its own function
hooper = io.open(os.path.join(here, "..", "07_Sheet", "hooper.js"), encoding="utf-8").read()
tpl = io.open(os.path.join(here, "src-site.html"), encoding="utf-8").read()
io.open(os.path.join(here, "HoopLife-Site.html"), "w", encoding="utf-8", newline="\n").write(tpl.replace("/*FIGURE*/", figure).replace("/*HOOPER*/", hooper))
print("built")
