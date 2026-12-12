#!/usr/bin/env python3
"""Technical QA plus visual-review derivatives. Does not claim aesthetic scoring."""
import argparse, os, sys
from PIL import Image, ImageOps, ImageStat, ImageEnhance

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('image')
p.add_argument('--platform', choices=['wechat', 'xiaohongshu'], default='wechat')
p.add_argument('--review-dir', help='Optional directory for thumbnail/grayscale/crop review images')
a = p.parse_args()

if not os.path.isfile(a.image):
    print('FAIL: file does not exist'); sys.exit(1)
try:
    probe = Image.open(a.image)
    fmt = probe.format
    probe.verify()
except Exception as e:
    print('FAIL: image cannot be decoded:', e); sys.exit(1)

im = Image.open(a.image).convert('RGB')
expected = (1645, 700) if a.platform == 'wechat' else (1080, 1440)
ratio = im.width / im.height
target = expected[0] / expected[1]
checks = [
    ('format', fmt == 'PNG', fmt),
    ('dimensions', im.size == expected, f'{im.width}x{im.height}, expected {expected[0]}x{expected[1]}'),
    ('aspect ratio', abs(ratio-target) < 0.015, f'{ratio:.3f}, expected {target:.3f}'),
    ('minimum resolution', im.width >= 900 and im.height >= 380, f'{im.width}x{im.height}'),
    ('non-blank image', ImageStat.Stat(im).stddev[0] + ImageStat.Stat(im).stddev[1] + ImageStat.Stat(im).stddev[2] > 8, 'channel variation check'),
]
failed = False
for name, ok, detail in checks:
    print(('PASS' if ok else 'FAIL'), name, detail)
    failed |= not ok

if a.review_dir:
    os.makedirs(a.review_dir, exist_ok=True)
    thumb = im.copy(); thumb.thumbnail((max(1, im.width//4), max(1, im.height//4)), Image.Resampling.LANCZOS)
    thumb.save(os.path.join(a.review_dir, 'thumbnail_25.png'))
    ImageOps.grayscale(im).save(os.path.join(a.review_dir, 'grayscale.png'))
    # Center crop to a 1.91:1 preview window, preserving source width where possible.
    crop_ratio = 1.91
    if im.width / im.height > crop_ratio:
        cw = int(im.height * crop_ratio); left = (im.width-cw)//2
        crop = im.crop((left, 0, left+cw, im.height))
    else:
        ch = int(im.width / crop_ratio); top = max(0, (im.height-ch)//2)
        crop = im.crop((0, top, im.width, min(im.height, top+ch)))
    crop.save(os.path.join(a.review_dir, 'center_crop.png'))
    print('REVIEW FILES', a.review_dir)

print('NOTE: technical QA cannot score concept originality, factual truth, typography quality, hierarchy or aesthetics.')
print('VISUAL REVIEW: NOT PERFORMED BY THIS SCRIPT. Inspect the original and review derivatives before assigning a score.')
sys.exit(1 if failed else 0)
