import statistics,sys,time,tempfile
from pathlib import Path
from PIL import Image,ImageDraw
from app import preview_frames,pose
import math
def prepare(tmp):
    global layers,widths
    layers=[Image.new("RGBA",(96,54),(33,50,90,255))]
    for i in range(1,4):
        layer=Image.new("RGBA",(96,54))
        ImageDraw.Draw(layer).rectangle((10*i,8*i,10*i+35,8*i+18),fill=(20*i,150,28,180))
        layers.append(layer)
    widths=[round(96*.04*i/3) for i in range(4)]
def slow():
    return [pose(layers,[round(-w*math.cos(step*math.tau/16)) for w in widths]).tobytes() for step in range(16)]
def fast():
    return [im.tobytes() for im in preview_frames(layers)]

def batch(fn):
    samples=[]
    for _ in range(7):
        t=time.perf_counter()
        for _ in range(5):
            fn()
        samples.append((time.perf_counter()-t)/5)
    return min(samples),statistics.median(samples)

if __name__=="__main__":
    with tempfile.TemporaryDirectory() as tmp:
        prepare(Path(tmp))
        assert slow()==fast()
        a,b=batch(fast)[0],batch(fast)[0]
        print("A/A spread %.1f%%" % (100*abs(a-b)/min(a,b)))
        if abs(a-b)>min(a,b)*.15:
            print("NOISY MACHINE: re-run later")
            sys.exit(3)
        for name,fn in (("reference",slow),("export kernel",fast)):
            lo,med=batch(fn)
            print("%s %.3f-%.3f ms"%(name,1000*lo,1000*med))
