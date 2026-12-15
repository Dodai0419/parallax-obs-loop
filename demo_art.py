from pathlib import Path
from PIL import Image,ImageDraw
ex=Path("examples")
ex.mkdir(exist_ok=True)
up=Path(__file__).resolve().parents[2]
for i in range(3):
    im=Image.new("RGBA",(240,136),(22,31,61,255) if i==0 else (0,0,0,0))
    d=ImageDraw.Draw(im)
    if i==0:
        d.ellipse((145,14,186,55),fill="#ffd7a1")
        for x in range(11,239,17):
            d.point((x,7+(x*7)%50),fill="white")
    elif i==1:
        d.polygon([(-20,112),(38,50),(76,87),(133,42),(193,91),(246,61),(260,150),(-20,150)],fill="#576786")
    else:
        for x in range(-10,255,17):
            y=61+(x*3)%30
            d.polygon([(x,y),(x-16,126),(x+16,126)],fill="#243d49")
        d.rectangle((0,123,240,136),fill="#202f3d")
    im.save(ex/f"{i}.png")
