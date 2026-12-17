"""The mask scan's main fixes, before and after (production log 43): for each row, the composite archived before the
scan (`archive/lipsync/<out>/comp_scan_before/`) and the current one, cropped and scaled, side by side, labelled.
Usage: .venv/bin/python -I scripts/mask_scan_fixes.py   -> review/m4/mask_scan_fixes.jpg
"""
import json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H=1280,720
F='assets/gen/lipsync/faces'; A='archive/lipsync'
ROWS=[  # clip, out, box, frame, zoom, label
 ('v06_open','verse_06/v06_open',(330,330,780,720),213,1,'TM20 verse 6, frame 213: the twin\'s lantern doubled, snow under it; the maintainer\'s stepped, a white blob'),
 ('v06_open','verse_06/v06_open',(330,330,780,720),44,1,'TM20 verse 6, frame 44'),
 ('v02_open','verse_02/v02_open_v3',(330,300,560,720),112,1,'TM08 verse 2, frame 112: a pale stripe down the lead\'s side; the lantern by the pilot\'s sleeve cut'),
 ('v10_open','verse_10/v10_open',(430,500,620,690),110,2,'TM54 verse 10, frame 110: the lantern cut square by the maintainer\'s coat'),
 ('v04_open','verse_04/v04_open',(400,300,480,400),29,3,'TM13 verse 4, frame 29: the pilot\'s collar as a streak down the lead\'s coat'),
 ('v04_open','verse_04/v04_open',(790,600,870,700),86,3,'TM13 verse 4, frame 86: a passing hand as a pink sliver at the maintainer\'s sleeve'),
 ('v09_shout','verse_09/v09_shout',(440,480,540,640),26,2,'TM49 verse 9 shout, frame 26: dark blotches in the snow by the lead\'s coat'),
]
def frame(p,i):
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"select=eq(n\\,{i})","-vframes","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(H,W,3)
font=ImageFont.load_default()
tiles=[]
for clip,out,(x0,y0,x1,y1),i,z,lab in ROWS:
    ims=[]
    for tag,p in (('before',f'{A}/{out}/comp_scan_before/comp_s1225.mp4'),('now',f'{F}/{out}/comp_s1225.mp4')):
        im=Image.fromarray(frame(p,i)[y0:y1,x0:x1]).resize(((x1-x0)*z,(y1-y0)*z),Image.NEAREST)
        ImageDraw.Draw(im).text((4,4),tag,fill=(255,255,0),font=font); ims.append(im)
    w=ims[0].width*2+6; h=ims[0].height+18
    t=Image.new('RGB',(max(w,906),h),(20,20,20)); t.paste(ims[0],(0,18)); t.paste(ims[1],(ims[0].width+6,18))
    ImageDraw.Draw(t).text((2,3),lab,fill=(255,255,255),font=font); tiles.append(t)
Wt=max(t.width for t in tiles)
sheet=Image.new('RGB',(Wt,sum(t.height+8 for t in tiles)),(0,0,0)); y=0
for t in tiles: sheet.paste(t,(0,y)); y+=t.height+8
sheet.save('review/m4/mask_scan_fixes.jpg',quality=90); print(sheet.size)
