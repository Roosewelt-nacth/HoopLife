"""Builds Street-Hooper-Lawrance.html.
 - /*BALLTEX*/ : the approved B1 ball texture code (lines 253-277 of the funko page)
 - /*PENCIL*/  : the pencil shader + render helpers (from 07_Sheet/src-sheet.html)"""
import io, os
here = os.path.dirname(os.path.abspath(__file__))
funko = io.open(os.path.join(here, "..", "03_Mascot", "funko-ninja", "HoopLife-Funko-Ninja.html"), encoding="utf-8").read().split("\n")
balltex = "\n".join(funko[252:277])
sheet = io.open(os.path.join(here, "..", "07_Sheet", "src-sheet.html"), encoding="utf-8").read()
a = sheet.index("  // ---------- pencil shader ----------"); b = sheet.index("  // ---------- the views")
pencil = sheet[a:b].replace("vec3(0.62)", "vec3(0.88)").replace("0.95);\n", "0.97);\n")
tpl = io.open(os.path.join(here, "src-hooper.html"), encoding="utf-8").read()
io.open(os.path.join(here, "Street-Hooper-Lawrance.html"), "w", encoding="utf-8", newline="\n").write(tpl.replace("/*BALLTEX*/", balltex).replace("/*PENCIL*/", pencil))
print("built")
