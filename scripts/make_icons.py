from PIL import Image, ImageDraw
import math, os
S = 1024
bg = (6, 57, 43)
gold = (243, 217, 123)
os.makedirs("resources", exist_ok=True)
def crescent(draw, cx, cy, r, fill, bgc):
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=fill)
    draw.ellipse([cx-r*0.35, cy-r*1.05, cx+r*1.25, cy+r*0.75], fill=bgc)
def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi/2 + i*math.pi/5
        rad = r if i % 2 == 0 else r*0.45
        pts.append((cx+rad*math.cos(ang), cy+rad*math.sin(ang)))
    draw.polygon(pts, fill=fill)
img = Image.new("RGBA", (S, S), bg + (255,))
d = ImageDraw.Draw(img)
d.rounded_rectangle([24, 24, S-24, S-24], radius=180, outline=gold, width=14)
crescent(d, 470, 512, 300, gold, bg)
star(d, 700, 330, 95, gold)
img.save("resources/icon-only.png")
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
mask = Image.new("L", (S, S), 0)
md = ImageDraw.Draw(mask)
md.ellipse([170, 212, 770, 812], fill=255)
md.ellipse([365, 197, 845, 737], fill=0)
goldimg = Image.new("RGBA", (S, S), gold + (255,))
img = Image.composite(goldimg, img, mask)
d = ImageDraw.Draw(img)
star(d, 700, 330, 95, gold)
img.save("resources/icon-foreground.png")
Image.new("RGBA", (S, S), bg + (255,)).save("resources/icon-background.png")
W = 2732
img = Image.new("RGBA", (W, W), bg + (255,))
d = ImageDraw.Draw(img)
crescent(d, W//2-120, W//2, 430, gold, bg)
star(d, W//2+330, W//2-260, 140, gold)
img.save("resources/splash.png")
img.save("resources/splash-dark.png")
print("icons ok")
