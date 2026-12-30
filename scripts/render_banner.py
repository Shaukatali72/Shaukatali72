"""Generate the original low-motion profile banner with Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
import os

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = Path('/System/Library/Fonts/Supplemental')
def font(size, bold=False, mono=False):
    candidates = (
        [os.environ.get('PROFILE_MONO_FONT'), '/System/Library/Fonts/Menlo.ttc',
         '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'] if mono else
        [os.environ.get('PROFILE_BOLD_FONT' if bold else 'PROFILE_FONT'),
         str(FONT_DIR / ('Arial Bold.ttf' if bold else 'Arial.ttf')),
         '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else
         '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
    )
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()

W,H = 960,310
base = Image.new('RGB',(W,H),'#0b1120')
d=ImageDraw.Draw(base)
# Restrained dark gradient with three orbital arcs, no external brand assets.
for y in range(H):
    t=y/(H-1)
    d.line((0,y,W,y), fill=(10+int(5*t),17+int(9*t),31+int(11*t)))
for x in range(22,W,32):
    for y in range(18,H,32):
        d.point((x,y),fill='#26374a')
for r in (75,105,135):
    d.ellipse((870-r,40-r,870+r,40+r),outline='#20394b',width=1)
d.rounded_rectangle((15,15,W-16,H-16),radius=20,outline='#29475b',width=1)
d.rounded_rectangle((33,32,927,72),radius=9,fill='#142234')
for i,c in enumerate(('#f87171','#fbbf24','#34d399')):
    d.ellipse((48+i*18,48,56+i*18,56),fill=c)
d.text((118,43),'shaukatali@dev  /  profile',font=font(15,mono=True),fill='#9cb4cb')
d.text((785,43),'●  ONLINE',font=font(14,True),fill='#54dabd')
d.text((45,89),'HELLO, WORLD.  /  BUILDING MOBILE EXPERIENCES',font=font(15,True),fill='#63dce4')
d.text((42,116),'Shaukatali Momin',font=font(50,True),fill='#f1f5f9')
d.text((45,179),'Flutter Developer  ·  Mobile Engineer',font=font(23),fill='#c7d7e8')
d.rounded_rectangle((44,223,915,274),radius=10,fill='#0a1421',outline='#25415a')
d.text((59,237),'$ ',font=font(21,True,True),fill='#5eead4')
lines=['flutter build experiences','python build reliable APIs','ai evaluate and iterate']
frames=[]; durations=[]
for line in lines:
    steps=list(range(0,len(line)+1,3))
    if steps[-1]!=len(line):steps.append(len(line))
    for step in steps:
        im=base.copy(); a=ImageDraw.Draw(im); f=font(20,mono=True)
        a.text((88,238),line[:step],font=f,fill='#dbeafe')
        x=int(88+a.textlength(line[:step],font=f))+3
        a.rectangle((x,239,x+8,258),fill='#5eead4')
        frames.append(im); durations.append(105 if step<len(line) else 1750)
    im=base.copy(); a=ImageDraw.Draw(im)
    a.text((88,238),line,font=font(20,mono=True),fill='#dbeafe')
    frames.append(im); durations.append(450)
out=ROOT/'assets'/'developer-terminal.gif'
frames[0].save(out,save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=1)
frames[-1].save(ROOT/'assets'/'developer-terminal-static.png',optimize=True)
print(out, out.stat().st_size, 'bytes')
