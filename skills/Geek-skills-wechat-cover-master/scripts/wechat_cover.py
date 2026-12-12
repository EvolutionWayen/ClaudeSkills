#!/usr/bin/env python3
"""Deterministic WeChat cover composer. Requires Pillow."""
import argparse, os, re, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WEC = (1645, 700)
XHS = (1080, 1440)
PALETTES = {
    "business-luxury": ((13, 23, 39), (205, 177, 124), (247, 244, 235)),
    "technology-future": ((8, 18, 38), (55, 190, 230), (245, 249, 255)),
    "minimal-editorial": ((242, 239, 230), (38, 83, 160), (25, 29, 35)),
    "finance-news": ((247, 244, 237), (185, 48, 49), (30, 34, 38)),
    "human-interview": ((31, 28, 27), (218, 170, 112), (255, 249, 239)),
    "knowledge-visual": ((245, 242, 232), (52, 128, 104), (31, 39, 37)),
    "culture-lifestyle": ((43, 37, 34), (225, 128, 83), (255, 246, 230)),
}
KEYWORDS = {
    "technology-future": ["AI", "人工智能", "大模型", "科技", "芯片", "机器人", "数字化", "算法", "智能体", "云"],
    "finance-news": ["财经", "股市", "投资", "宏观", "经济", "利率", "财报", "市场", "基金"],
    "human-interview": ["专访", "对话", "人物", "创始人", "CEO", "故事", "访谈"],
    "knowledge-visual": ["教程", "方法论", "指南", "知识", "框架", "步骤", "科普", "原理", "拆解"],
    "culture-lifestyle": ["旅行", "美食", "文化", "艺术", "设计", "生活", "城市", "阅读"],
    "business-luxury": ["招聘", "领导力", "企业", "战略", "管理", "品牌", "保险", "金融服务", "人才", "组织"],
}
def choose_style(text, requested):
    if requested != "auto": return requested
    for style in ["human-interview", "finance-news", "technology-future", "business-luxury", "knowledge-visual", "culture-lifestyle"]:
        if any(k.lower() in text.lower() for k in KEYWORDS.get(style, [])): return style
    return "minimal-editorial"

def font_path(user_path=None):
    candidates = [user_path, "/System/Library/Fonts/PingFang.ttc",
      "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
      "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
      "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
      "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
      "C:/Windows/Fonts/msyhbd.ttc", "C:/Windows/Fonts/msyh.ttc"]
    for p in candidates:
        if p and os.path.isfile(p): return p
    return None

def load_font(path, size):
    try:
        return ImageFont.truetype(path, size) if path else ImageFont.load_default()
    except Exception:
        return ImageFont.load_default()

def fit_cover(img, size):
    w,h = size
    scale = max(w/img.width, h/img.height)
    nw,nh = int(img.width*scale), int(img.height*scale)
    img = img.resize((nw,nh), Image.Resampling.LANCZOS)
    left=(nw-w)//2; top=(nh-h)//2
    return img.crop((left,top,left+w,top+h))

def make_background(size, style, input_path):
    w,h=size
    if input_path:
        img=Image.open(input_path).convert("RGB")
        img=fit_cover(img,size).convert("RGBA")
    else:
        base, accent, fg=PALETTES[style]
        img=Image.new("RGBA",size,base+(255,))
        d=ImageDraw.Draw(img)
        # restrained editorial abstract shapes
        if style in ("minimal-editorial","finance-news","knowledge-visual"):
            d.ellipse((int(w*.68),-int(h*.35),int(w*1.12),int(h*.45)), fill=accent+(35,))
            d.rectangle((int(w*.78),int(h*.48),int(w*1.04),int(h*1.2)), fill=accent+(28,))
            for i in range(6):
                x=int(w*.70+i*w*.045)
                d.line((x,int(h*.15),x,int(h*.88)), fill=accent+(35,), width=2)
        else:
            d.ellipse((int(w*.68),-int(h*.5),int(w*1.15),int(h*.5)), fill=accent+(28,))
            d.polygon([(int(w*.72),h),(w,int(h*.40)),(w,h)], fill=accent+(25,))
    # title readability veil
    base, accent, fg=PALETTES[style]
    overlay=Image.new("RGBA",size,(0,0,0,0))
    od=ImageDraw.Draw(overlay)
    # left-to-right alpha gradient
    max_alpha=185 if style not in ("minimal-editorial","finance-news","knowledge-visual") else 25
    for x in range(w):
        t=x/w
        a=int(max_alpha*(1-t)**1.8)
        od.line((x,0,x,h), fill=(base[0],base[1],base[2],a))
    img=Image.alpha_composite(img,overlay)
    return img

def wrap_text(text, font, max_width, draw):
    lines=[]
    for para in text.split("\n"):
        line=""
        for ch in para:
            test=line+ch
            if line and draw.textbbox((0,0),test,font=font)[2] > max_width:
                lines.append(line); line=ch
            else: line=test
        if line: lines.append(line)
    return lines or [text]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input", help="background image")
    ap.add_argument("--title", required=True)
    ap.add_argument("--label", default="深度观察")
    ap.add_argument("--output", required=True)
    ap.add_argument("--style", default="auto", choices=["auto"]+list(PALETTES))
    ap.add_argument("--platform", default="wechat", choices=["wechat","xiaohongshu"])
    ap.add_argument("--font", help="path to a Chinese-capable font")
    ap.add_argument("--highlight", action="append", default=[])
    args=ap.parse_args()
    style=choose_style(args.title+" "+args.label,args.style)
    size=WEC if args.platform=="wechat" else XHS
    img=make_background(size,style,args.input)
    d=ImageDraw.Draw(img)
    fpath=font_path(args.font)
    base, accent, fg=PALETTES[style]
    w,h=size
    margin=int(w*.065)
    is_light=style in ("minimal-editorial","finance-news","knowledge-visual")
    text_color=fg if is_light else (250,250,248)
    accent_color=accent
    # Label pill
    lab_size=max(22,int(h*.042))
    lab_font=load_font(fpath,lab_size)
    lab_bbox=d.textbbox((0,0),args.label,font=lab_font)
    pill_w=lab_bbox[2]+42; pill_h=lab_size+24
    pill_y=int(h*.16) if args.platform=="wechat" else int(h*.48)
    pill_fill=(accent_color[0],accent_color[1],accent_color[2],42)
    d.rounded_rectangle((margin,pill_y,margin+pill_w,pill_y+pill_h),radius=12,fill=pill_fill,outline=accent_color+(220,),width=2)
    d.text((margin+20,pill_y+9),args.label,font=lab_font,fill=text_color)
    # Headline fit
    maxw=int(w*.66) if args.platform=="wechat" else int(w*.86)
    maxh=int(h*.52) if args.platform=="wechat" else int(h*.34)
    start=int(h*.145) if args.platform=="wechat" else int(h*.12)
    chosen=None
    for fs in range(int(h*.15),max(24,int(h*.065))-1,-2):
        f=load_font(fpath,fs)
        lines=wrap_text(args.title,f,maxw,d)
        line_h=int(fs*1.22)
        if len(lines)*line_h <= maxh and len(lines)<=4:
            chosen=(f,lines,line_h); break
    if chosen is None:
        f=load_font(fpath,int(h*.065)); chosen=(f,wrap_text(args.title,f,maxw,d)[:5],int(h*.08))
    f,lines,line_h=chosen
    y=pill_y+pill_h+int(h*.055)
    # Keep title in the left safe region
    for line in lines:
        # Basic whole-line accent if user-specified phrase appears
        color=accent_color if any(term and term in line for term in args.highlight) else text_color
        # shadow
        d.text((margin+3,y+4),line,font=f,fill=(0,0,0,125),stroke_width=1,stroke_fill=(0,0,0,90))
        d.text((margin,y),line,font=f,fill=color,stroke_width=0)
        y+=line_h
    os.makedirs(os.path.dirname(os.path.abspath(args.output)),exist_ok=True)
    img.convert("RGB").save(args.output,"PNG",optimize=True)
    print(f"OK style={style} size={w}x{h} output={args.output}")

if __name__=="__main__": main()
