import sys, os, re, json, subprocess, glob, time, math
sys.path.insert(0, '/downloads/v3/full'); sys.path.insert(0, '/downloads/v3/counter2'); sys.path.insert(0, '/downloads/v3')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R
import mg
from render import T, TITLES, tile, wimg, font, oc, ob, clamp, paste_s, shadow, mask_boxes as _mb0, CARDS, BADL

def mask_boxes(i):
    out = _mb0(i)
    p = f'/downloads/v3/b2/xmask/{i:02d}.json'
    if os.path.exists(p):
        out = out if out is not None else {}
        for k, bx in json.load(open(p)).items():
            k = int(k)
            out.setdefault(k, [])
            out[k] = out[k] + [tuple(b) for b in bx]
    return out

W, H = 1920, 1080
INK = (17, 18, 22); COB = (36, 88, 216); DEEP = (24, 42, 119); RED = (216, 74, 67); ORA = (232, 117, 53); PAPER = (244, 243, 239)
TC = [COB, ORA, DEEP, RED, COB, ORA]
OUT = '/downloads/v3/b2/parts'
_bgc = {}
KEYAR = {'برومبت', 'البرومبت', 'الأجنت', 'أجنت', 'الكود', 'السيرفر', 'التوكن', 'توكن', 'المفتاح', 'الدومين', 'الواجهة', 'Backend', 'الـBackend'}


def bgimg(t):
    k = int(t * 18) % 120
    if k in _bgc: return _bgc[k]
    a = mg.bg(t); im = Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).convert('RGBA')
    if len(_bgc) < 130: _bgc[k] = im
    return im


def keyword(w, labels):
    if re.search('[A-Za-z]', w): return True
    c = re.sub(r'[،,.؟:!?؛]', '', w)
    return c in KEYAR or c in labels


def caption(im, pt, i, labels, y_base=1000, cx=960, MAXW=1500):
    d = T[str(i)]; cur = None
    for ch in d['chunks']:
        if ch[0][0] - .02 <= pt: cur = ch
    if cur is None: return
    idx = d['chunks'].index(cur); nxt = d['chunks'][idx + 1][0][0] if idx + 1 < len(d['chunks']) else d['dur']
    if pt > nxt - .02: return
    mgd = []
    for t0, w in cur:
        if mgd and re.fullmatch(r'[A-Za-z0-9.\-+#]+[،,.؟?!:]*', w) and re.fullmatch(r'[A-Za-z0-9.\-+# ]+', mgd[-1][1]) and re.search('[A-Za-z]', mgd[-1][1]):
            mgd[-1] = (mgd[-1][0], mgd[-1][1] + ' ' + w)
        else: mgd.append((t0, w))
    cur = mgd

    def lay(size):
        sp = int(size * .28); items = [wimg(w, size, ORA if keyword(w, labels) else (255, 255, 255)) for _, w in cur]
        lines = [[]]; cw = 0
        for (t0, w), (img, tw) in zip(cur, items):
            if cw + tw + (sp if lines[-1] else 0) > MAXW and lines[-1]: lines.append([]); cw = 0
            lines[-1].append((t0, img, tw)); cw += tw + (sp if len(lines[-1]) > 1 else 0)
        return lines, sp
    size = 58 if MAXW > 1200 else 52; lines, sp = lay(size)
    if len(lines) > 2: size = 44; lines, sp = lay(size)
    out = clamp((nxt - pt) / .15); n = len(lines); y0 = y_base - (n - 1) * 44 - 30
    for li, ln in enumerate(lines):
        tot = sum(t for _, _, t in ln) + sp * (len(ln) - 1); x = cx + tot / 2
        for t0, img, tw in ln:
            u = clamp((pt - t0) / .2)
            if u > 0: paste_s(im, img, x - tw / 2, y0 + li * 84 + 20 * (1 - oc(u)), (.8 + .2 * ob(u)) if u < 1 else 1, clamp(u * 2.5) * out)
            x -= tw + sp


_ring = {}


def ring(r, col, al, w=4):
    k = (r, col, al, w)
    if k in _ring: return _ring[k]
    L = Image.new('RGBA', (r * 2 + 20, r * 2 + 20), (0, 0, 0, 0))
    ImageDraw.Draw(L).ellipse((10, 10, r * 2 + 10, r * 2 + 10), outline=col + (al,), width=w)
    _ring[k] = L; return L


def glow(im, cx, cy, r, col, al):
    L = Image.new('RGBA', (r * 2, r * 2), (0, 0, 0, 0))
    ImageDraw.Draw(L).ellipse((r * .35, r * .35, r * 1.65, r * 1.65), fill=col + (int(al),))
    L = L.filter(ImageFilter.GaussianBlur(r * .3)); im.alpha_composite(L, (int(cx - r), int(cy - r)))


def hero(im, t, pi, ic, cx, cy, size, u0):
    glow(im, cx, cy, int(size * 1.1), COB, 70 * clamp(u0))
    for rr, al in ((int(size * .78), 80), (int(size * 1.0), 46), (int(size * 1.25), 24)):
        s = (.8 + .2 * oc(u0)) * (1 + .03 * math.sin(t * 2.2 + rr))
        paste_s(im, ring(rr, (110, 160, 255), al), cx, cy, s, clamp(u0 * 2))
    bt = 1 + .03 * math.sin(t * 2.6)
    paste_s(im, tile('lu', ic, TC[pi % 6], size), cx, cy + 5 * math.sin(t * 2.0), (.5 + .5 * ob(clamp(u0))) * bt, clamp(u0 * 2))


def callout(im, x, y, term, pi, u, size=104):
    _, kind, name, lab = term
    rtl = bool(re.search('[\u0600-\u06ff]', lab)); sz = 62
    ff = font(sz)
    while ff.getlength(lab, direction='rtl' if rtl else 'ltr') > 620 and sz > 34: sz -= 3; ff = font(sz)
    tw = ff.getlength(lab, direction='rtl' if rtl else 'ltr')
    L = Image.new('RGBA', (int(tw) + 70, int(sz * 1.9)), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((35, 12), lab, font=ff, fill=ORA + (255,), direction='rtl' if rtl else 'ltr', language='ar' if rtl else 'en')
    off = 60 * (1 - oc(u))
    t_ = tile(kind, name, TC[pi % 6], size)
    paste_s(im, t_, x + off, y, (.6 + .4 * ob(u)) if u < 1 else 1, clamp(u * 2.5))
    lx = x - size / 2 - 22 - tw / 2 - 35 + off
    paste_s(im, L, lx, y, 1, clamp(u * 2.5))


def phone(im, i, f, mb, nfr, t):
    fl = 5 * math.sin(t * 1.1)
    x0, y0, sw, sh_ = 230, int(75 + fl), 480, 930
    sd = shadow((sw + 28, sh_ + 28), 56, 30, 150); im.alpha_composite(sd, (int(x0 - 14 - 120), int(y0 - 14 - 120 + 16)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0 - 14, y0 - 14, x0 + sw + 14, y0 + sh_ + 14), 54, fill=(10, 11, 15, 255), outline=(82, 90, 112, 255), width=3)
    fr = R.get_foot(i, f, mb, nfr).resize((sw, sh_), Image.LANCZOS)
    dd = ImageDraw.Draw(fr)
    for yy in range(0, 78):
        dd.line((0, yy, sw, yy), fill=(14, 15, 19))
    for yy in range(sh_ - 52, sh_):
        dd.line((0, yy, sw, yy), fill=(14, 15, 19))
    m = Image.new('L', (sw, sh_), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw - 1, sh_ - 1), 40, fill=255)
    im.paste(fr, (int(x0), int(y0)), m)


def compose(i, t, mb, nfr, intro=1.5):
    pi = i - 1; hic = TITLES[i][1]; title = TITLES[i][0]
    d = T[str(i)]
    terms = [x for x in d['terms'] if x[3] not in BADL]
    labels = {x[3] for x in terms}
    im = bgimg(t).copy()
    f = int(t * 30); has_phone = i not in CARDS
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((60, 36, 1860, 42), 3, fill=(40, 52, 96, 255))
    dr.rounded_rectangle((1860 - int(1800 * i / 39), 36, 1860, 42), 3, fill=COB + (255,))
    hu = clamp((t - .75) / .5)
    if hu > 0:
        sz = 72; ff = font(sz); rtl = bool(re.search('[\u0600-\u06ff]', title))
        while ff.getlength(title, direction='rtl' if rtl else 'ltr') > 800 and sz > 40: sz -= 3; ff = font(sz)
        tw = ff.getlength(title, direction='rtl' if rtl else 'ltr')
        L = Image.new('RGBA', (int(tw) + 60, int(sz * 1.7)), (0, 0, 0, 0)); ImageDraw.Draw(L).text((30, 10), title, font=ff, fill=(255, 255, 255, 255), direction='rtl' if rtl else 'ltr', language='ar' if rtl else 'en')
        off = int(30 * (1 - oc(hu)))
        paste_s(im, tile('lu', hic, TC[pi % 6], 112), 1790, 128 + off, 1, clamp(hu * 2))
        paste_s(im, L, 1700 - tw / 2 - 30, 132 + off, 1, clamp(hu * 2))
    lu = clamp((t - .9) / .6)
    if has_phone:
        if lu > 0:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            phone(lay, i, f, mb, nfr, t)
            a = lay.split()[3].point(lambda v: int(v * clamp(lu))); lay.putalpha(a)
            im.alpha_composite(lay)
        hero(im, t, pi, hic, 1030, 520, 230, clamp((t - 1.0) / .6))
        act = [x for x in terms if x[0] <= t]; ys = [330, 480, 630]
        for j, x in enumerate(act):
            if j < len(act) - 3: continue
            slot = j % 3; u2 = clamp((t - x[0]) / .38); yy = ys[slot]
            cu = clamp((t - x[0]) / .5)
            if cu > 0:
                pts = [(1180, 520), (1350, 520 + (yy - 520) * .6), (1560, yy)]
                dd = ImageDraw.Draw(im); n_ = int(30 * oc(cu)); prev = pts[0]
                for k in range(1, n_ + 1):
                    s_ = k / 30; bx = (1 - s_) ** 2 * pts[0][0] + 2 * (1 - s_) * s_ * pts[1][0] + s_ * s_ * pts[2][0]; by = (1 - s_) ** 2 * pts[0][1] + 2 * (1 - s_) * s_ * pts[1][1] + s_ * s_ * pts[2][1]
                    dd.line([prev, (bx, by)], fill=COB + (190,), width=3); prev = (bx, by)
            callout(im, 1740, yy, x, pi + j, u2)
    else:
        hero(im, t, pi, hic, 560, 540, 400, clamp((t - .5) / .7))
        act = [x for x in terms if x[0] <= t]; ys = [270, 450, 630, 810]
        for j, x in enumerate(act):
            if j < len(act) - 4: continue
            slot = j % 4; u2 = clamp((t - x[0]) / .38)
            yy = ys[slot]
            cu = clamp((t - x[0]) / .5)
            if cu > 0:
                pts = [(790, 540), (1000, 540 + (yy - 540) * .6), (1560, yy)]
                dd = ImageDraw.Draw(im); n_ = int(30 * oc(cu))
                prev = pts[0]
                for k in range(1, n_ + 1):
                    s = k / 30; bx = (1 - s) ** 2 * pts[0][0] + 2 * (1 - s) * s * pts[1][0] + s * s * pts[2][0]; by = (1 - s) ** 2 * pts[0][1] + 2 * (1 - s) * s * pts[1][1] + s * s * pts[2][1]
                    dd.line([prev, (bx, by)], fill=COB + (190,), width=3); prev = (bx, by)
            callout(im, 1740, yy, x, pi + j, u2, 120)
    if t < intro:
        ou = clamp(1 - (t - (intro - .45)) / .45) if t > intro - .45 else 1
        ov = Image.new('RGBA', (W, H), INK + (int(235 * ou),)); im.alpha_composite(ov)
        iu = clamp(t / .5)
        paste_s(im, tile('lu', hic, TC[pi % 6], 250), 960, 400, (.6 + .4 * ob(iu)), clamp(iu * 2) * ou)
        sz = 120; ff = font(sz); rtl = bool(re.search('[\u0600-\u06ff]', title))
        tw = ff.getlength(title, direction='rtl' if rtl else 'ltr')
        L = Image.new('RGBA', (int(tw) + 80, int(sz * 1.7)), (0, 0, 0, 0)); ImageDraw.Draw(L).text((40, 10), title, font=ff, fill=(255, 255, 255, 255), direction='rtl' if rtl else 'ltr', language='ar' if rtl else 'en')
        paste_s(im, L, 960, 640 + 20 * (1 - oc(iu)), 1, clamp(iu * 2.5) * ou)
        lab = f"الجزء {i} من 39"; ff2 = font(40, False); tw2 = ff2.getlength(lab, direction='rtl')
        L2 = Image.new('RGBA', (int(tw2) + 40, 70), (0, 0, 0, 0)); ImageDraw.Draw(L2).text((20, 6), lab, font=ff2, fill=ORA + (255,), direction='rtl', language='ar')
        paste_s(im, L2, 960, 750, 1, clamp((t - .2) / .4) * ou)
    if has_phone: caption(im, t, i, labels, y_base=930, cx=1290, MAXW=1000)
    else: caption(im, t, i, labels)
    return im.convert('RGB')


def render_part(i, prev_last, F0=0, F1=None, tag=''):
    os.makedirs(OUT, exist_ok=True)
    out = f'{OUT}/{i:02d}{tag}.mp4'
    mb = mask_boxes(i) or {}
    seg = sorted(glob.glob(f'/downloads/v3/full/seg/{i:02d}/*.jpg')); nfr = len(seg)
    D = T[str(i)]['dur']; n = int(round(D * 30)); F1 = n if F1 is None else min(F1, n)
    tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-g', '90', '-f', 'mp4', tmp], stdin=subprocess.PIPE)
    last = None
    for k in range(F0, F1):
        t = k / 30; fr = compose(i, t, mb, nfr)
        if prev_last is not None and t < .42: fr = R.trans(prev_last, fr, t / .42)
        p.stdin.write(fr.tobytes()); last = fr
    p.stdin.close(); p.wait(); os.rename(tmp, out)
    return last


if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'test':
        i = int(sys.argv[2]); mb = mask_boxes(i) or {}; nfr = len(glob.glob(f'/downloads/v3/full/seg/{i:02d}/*.jpg'))
        ts = [float(x) for x in sys.argv[3:]]; ims = [compose(i, t, mb, nfr).resize((960, 540)) for t in ts]
        s = Image.new('RGB', (960 * 2, 540 * ((len(ims) + 1) // 2)))
        for k, m in enumerate(ims): s.paste(m, ((k % 2) * 960, (k // 2) * 540))
        s.save('/downloads/v3/b2/test.png')
