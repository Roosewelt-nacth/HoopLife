"""Render the posters with headless Edge.
Usage: python render.py [poster|event]   (default: both)
Writes out/hooplife-<name>-feed.png (1080x1350) and out/hooplife-<name>-story.png (1080x1920)."""
import subprocess, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
names = sys.argv[1:] or ['poster', 'event']
for name in names:
    for tag, h, q in [('feed', 1350, ''), ('story', 1920, '?f=story')]:
        out = HERE / 'out' / f'hooplife-{name}-{tag}.png'
        url = (HERE / f'{name}.html').as_uri() + q
        subprocess.run([EDGE, '--headless=new', '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                        f'--window-size=1080,{h}', '--virtual-time-budget=6000',
                        f'--screenshot={out}', url], check=True, capture_output=True)
        print(out)
