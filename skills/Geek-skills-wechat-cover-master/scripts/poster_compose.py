#!/usr/bin/env python3
"""Create a designed typography layer and integrate it with a hero image. Requires Pillow."""
import argparse, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PALETTES = {
    'dark-gold': ((12, 17, 23), (224, 181, 105), (250, 246, 236)),
    'editorial': ((241, 237, 226), (190, 55, 48), (27, 31, 34)),
    'tech': ((8, 18, 34), (73, 205, 222), (245, 250, 255)),
    'culture': ((42, 34, 31), (225, 128, 82), (255, 244, 226)),
    'finance': ((245, 243, 237), (186, 43, 48), (31, 34, 37)),
}

def font_candidates():
    return ['/System/Library/Fonts/PingFang.ttc','/System/Library/Fonts/Supplemental/Arial Unicode.ttf',
      '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
      '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc','C:/Windows/Fonts/msyhbd.ttc','C:/Windows/Fonts/msyh.ttc']

def get_font(path, size):
    if path and os.path.isfile(path): return ImageFont.truetype(path, size)
    for p in font_candidates():
        if os.path.isfile(p): return ImageFont.truetype(p, size)
    raise SystemExit('No Chinese-capable font found. Pass --font /path/to/font.')

def cover_crop(img, size):
    w,h=size; scale=max(w/img.width,h/img.height)
    img=img.resize((round(img.width*scale),round(img.height*scale)),Image.Resampling.LANCZOS)
    x=(img.width-w)//2; y=(img.height-h)//2
    return img.crop((x,y,x+w,y+h))

def split_lines(text, font, maxw, draw):
    out=[]
    for para in text.split('|'):
        line=''
        for ch in para:
            test=line+ch
            if line and draw.textbbox((0,0),test,font=font,stroke_width=0)[2] > maxw:
                out.append(line); line=ch
            else: line=test
        if line: out.append(line)
    return out

def text_mask(text, font, size, stroke=0):
    tmp=Image.new('L',(8,8),0); d=ImageDraw.Draw(tmp)
    b=d.textbbox((0,0),text,font=font,stroke_width=stroke)
    m=Image.new('L',(b[2]-b[0]+16,b[3]-b[1]+16),0)
    ImageDraw.Draw(m).text((8-b[0],8-b[1]),text,font=font,fill=255,stroke_width=stroke,stroke_fill=255)
    return m

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',required=True,help='Hero image or generated poster base')
    ap.add_argument('--title',required=True,help='Use | to force line breaks')
    ap.add_argument('--subtitle',default='')
    ap.add_argument('--label',default='')
    ap.add_argument('--output',required=True)
    ap.add_argument('--font',default='')
    ap.add_argument('--style',choices=PALETTES,default='dark-gold')
    ap.add_argument('--type-mode',choices=['monumental','editorial','compressed','expanded','outline'],default='monumental')
    ap.add_argument('--relation',choices=['shared-light','occlusion-safe','negative-space','path-accent'],default='shared-light')
    ap.add_argument('--anchor',choices=['left','center','right'],default='left')
    ap.add_argument('--x',type=float,default=.065); ap.add_argument('--y',type=float,default=.23)
    ap.add_argument('--max-width',type=float,default=.60)
    ap.add_argument('--title-scale',type=float,default=.31,help='Font size as fraction of canvas height')
    ap.add_argument('--safe-margin',type=float,default=.055)
    args=ap.parse_args()
    img=Image.open(args.input).convert('RGBA'); img=cover_crop(img,(1645,700)); w,h=img.size
    base,accent,fg=PALETTES[args.style]
    font=get_font(args.font or None, max(24,int(h*args.title_scale)))
    draw=ImageDraw.Draw(img)
    maxw=int(w*args.max_width)
    lines=split_lines(args.title,font,maxw,draw)
    if len(lines)>3: raise SystemExit(f'Title wraps to {len(lines)} lines; revise title or increase --max-width.')
    x=int(w*args.x); y=int(h*args.y)
    if args.anchor=='center':
        x=w//2
    elif args.anchor=='right': x=w-int(w*args.x)
    spacing=int(font.size*.12)
    # Typography is rendered as its own high-resolution layer so it can be styled and masked.
    layer=Image.new('RGBA',(w,h),(0,0,0,0)); ld=ImageDraw.Draw(layer)
    cursor=y
    for line in lines:
        bbox=ld.textbbox((0,0),line,font=font,stroke_width=0)
        tw=bbox[2]-bbox[0]
        tx=x if args.anchor=='left' else (x-tw//2 if args.anchor=='center' else x-tw)
        # Intentional title behavior, not generic text styling.
        if args.type_mode=='compressed':
            # Tight, dense display treatment via a restrained dark extrusion.
            ld.text((tx+2,cursor+3),line,font=font,fill=(0,0,0,115),stroke_width=1,stroke_fill=(0,0,0,90))
            ld.text((tx,cursor),line,font=font,fill=fg+(255,),stroke_width=0)
        elif args.type_mode=='outline':
            ld.text((tx,cursor),line,font=font,fill=(0,0,0,0),stroke_width=max(2,font.size//36),stroke_fill=accent+(255,))
        elif args.type_mode=='expanded':
            # Slightly open spacing for short titles.
            cx=tx
            for ch in line:
                ld.text((cx,cursor),ch,font=font,fill=accent+(255,))
                cx += ld.textbbox((0,0),ch,font=font)[2] + int(font.size*.055)
        elif args.type_mode=='editorial':
            ld.text((tx,cursor),line,font=font,fill=fg+(255,))
            ld.rectangle((tx,cursor+font.size+4,tx+min(tw,int(font.size*1.1)),cursor+font.size+10),fill=accent+(255,))
        else: # monumental
            ld.text((tx+3,cursor+5),line,font=font,fill=(0,0,0,125),stroke_width=1,stroke_fill=(0,0,0,100))
            ld.text((tx,cursor),line,font=font,fill=accent+(255,))
        cursor += font.size + spacing
    # Shared-light treatment: a subtle color wash and grain-like softness around the type edges.
    if args.relation=='shared-light':
        glow=layer.getchannel('A').filter(ImageFilter.GaussianBlur(max(5,font.size*.10)) )
        tint=Image.new('RGBA',(w,h),accent+(0,)); tint.putalpha(glow.point(lambda p:int(p*.18)))
        img=Image.alpha_composite(img,tint)
    img=Image.alpha_composite(img,layer)
    # Integration cues are intentionally restrained and tied to selected relationship.
    d=ImageDraw.Draw(img)
    if args.relation=='path-accent':
        py=min(h-28,cursor+12); d.line((max(0,x-8),py,min(w-30,x+int(w*.28)),py),fill=accent+(220,),width=3)
    elif args.relation=='negative-space':
        # Small alignment tick anchors the title block to the image's visual grid.
        d.line((max(0,x-18),y-12,max(0,x-18),min(h-1,y+int(h*.42))),fill=accent+(180,),width=2)
    # Supporting copy follows a separate, quiet hierarchy.
    sy=min(h-70,cursor+int(h*.045))
    if args.subtitle:
        sf=get_font(args.font or None,max(18,int(h*.045)))
        d.text((x,sy),args.subtitle,font=sf,fill=fg+(235,),stroke_width=0)
    if args.label:
        lf=get_font(args.font or None,max(16,int(h*.033)))
        ly=max(18,int(h*.09))
        d.text((x,ly),args.label,font=lf,fill=accent+(255,))
    # Ensure output directory exists and save.
    os.makedirs(os.path.dirname(os.path.abspath(args.output)),exist_ok=True)
    img.convert('RGB').save(args.output,'PNG',optimize=True)
    print(f'OK canvas={w}x{h} lines={len(lines)} type={args.type_mode} relation={args.relation} output={args.output}')

if __name__=='__main__': main()
