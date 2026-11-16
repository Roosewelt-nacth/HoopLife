"""Builds Street-Hooper-Sheet.html: splices the approved Funko ninja + B1 ball code (lines 55-292 of the mascot page) into src-sheet.html."""
import io, os
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "..", "03_Mascot", "funko-ninja", "HoopLife-Funko-Ninja.html")
lines = io.open(src, encoding="utf-8").read().split("\n")
figure = "\n".join(lines[54:292])
hooper = io.open(os.path.join(here, "..", "07_Sheet", "hooper.js"), encoding="utf-8").read()
tpl = io.open(os.path.join(here, "src-sheet.html"), encoding="utf-8").read()
io.open(os.path.join(here, "Street-Hooper-Sheet.html"), "w", encoding="utf-8", newline="\n").write(tpl.replace("/*FIGURE*/", figure).replace("/*HOOPER*/", hooper))
print("built")
