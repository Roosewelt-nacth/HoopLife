"""Builds HoopLife-World.html: splices the approved Funko ninja + B1 ball code (lines 55-292 of the mascot page, unchanged)
into src-world.html.  Run:  python build.py"""
import io, os
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "..", "03_Mascot", "funko-ninja", "HoopLife-Funko-Ninja.html")
lines = io.open(src, encoding="utf-8").read().split("\n")
figure = "\n".join(lines[54:292])
tpl = io.open(os.path.join(here, "src-world.html"), encoding="utf-8").read()
io.open(os.path.join(here, "HoopLife-World.html"), "w", encoding="utf-8", newline="\n").write(tpl.replace("/*FIGURE*/", figure))
print("built")
