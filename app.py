import argparse
import base64
import json
import math
from pathlib import Path
from PIL import Image

def pose(images, offsets):
    frame=images[0].copy()
    for image,x in zip(images[1:],offsets[1:]):
        frame.alpha_composite(image,(x,0))
    return frame

def preview_frames(images):
    widths=[round(images[0].width*.04*i/(len(images)-1)) for i in range(len(images))]
    cache={}
    result=[]
    for step in range(16):
        offsets=tuple(round(-width*math.cos(step*math.tau/16)) for width in widths)
        if offsets not in cache:
            cache[offsets]=pose(images,offsets)
        result.append(cache[offsets])
    return result

def export(paths, dest):
    if len(paths)<2:
        raise ValueError("supply at least two PNG layers, back to front")
    images=[]
    for path in paths:
        with Image.open(path) as image:
            if image.format!="PNG":
                raise ValueError("layers must be PNG")
            images.append(image.convert("RGBA"))
    w,h=images[0].size
    if any(im.size!=(w,h) for im in images):
        raise ValueError("layers need the same canvas size")
    if any(im.getchannel("A").getextrema()[0]==255 for im in images[1:]):
        raise ValueError("foreground layers need transparency")
    tags=[]
    for i,path in enumerate(paths):
        encoded=base64.b64encode(path.read_bytes()).decode("ascii")
        offset=round(w*0.04*i/(len(paths)-1))
        tags.append(f'<img alt="" style="--offset:{offset}px" src="data:image/png;base64,{encoded}">')
    settings=f'width:{w}px;height:{h}px;'
    page='<!doctype html><meta charset=utf-8><title>Parallax loop</title><style>*{margin:0}main{position:relative;overflow:hidden;'+settings+'}img{position:absolute;inset:0;animation:pan 4s ease-in-out infinite alternate}@keyframes pan{from{transform:translateX(calc(0px - var(--offset)))}to{transform:translateX(var(--offset))}}</style><main>'+''.join(tags)+'</main>'
    dest.mkdir(parents=True,exist_ok=True)
    (dest/"overlay.html").write_text(page,encoding="utf-8")
    frames=preview_frames(images)
    frames[0].save(dest/"preview.webp",save_all=True,append_images=frames[1:],duration=500,loop=0,lossless=True)
    return f"{len(paths)} layers, {w} x {h} OBS browser source -> {dest}"

def main():
    p=argparse.ArgumentParser(description="Bundle ordered RGBA scene layers as an offline OBS browser source.")
    p.add_argument("layers",nargs="*",type=Path)
    p.add_argument("--demo",action="store_true")
    p.add_argument("--config",type=Path,help="Read ordered layers[].file entries from a banana3 task config.")
    p.add_argument("--layers-dir",type=Path,help="Directory containing the PNG layers.")
    p.add_argument("--out",type=Path,default=Path("out"))
    a=p.parse_args()
    try:
        paths=sorted(Path("examples").glob("*.png")) if a.demo else a.layers
        if a.config:
            config=json.loads(a.config.read_text(encoding="utf-8"))
            paths=[(a.layers_dir or a.config.parent)/item["file"] for item in config["layers"]]
        print(export(paths,a.out))
    except (OSError,ValueError,KeyError,TypeError) as e:
        p.exit(2,f"error: {e}\n")
if __name__=="__main__":
    main()
