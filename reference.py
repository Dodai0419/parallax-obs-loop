import hashlib
def check(seed, actual):
    from PIL import Image
    bg=Image.new("RGBA",(19,13),(17,38,49,255))
    fg=Image.new("RGBA",bg.size,(seed*7,51,98,seed*11))
    x=seed%9-4
    if actual:
        from app import pose
        frame=pose([bg,fg],[0,x])
    else:
        layer=Image.new("RGBA",bg.size)
        layer.paste(fg,(x,0))
        frame=Image.alpha_composite(bg,layer)
    return hashlib.sha256(frame.tobytes()).hexdigest()
