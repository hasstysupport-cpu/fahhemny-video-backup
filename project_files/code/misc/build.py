import sys, math, subprocess, json, os
from functools import lru_cache
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
D = '/downloads/'
FD = '/downloads/v3/fonts/IBMPlexSansArabic-'
INK, PAPER, PALE = (17, 18, 22), (244, 243, 239), (233, 231, 225)
COB, DEEP, RED, ORG = (36, 88, 216), (24, 42, 119), (216, 74, 67), (232, 117, 53)

SHOTS = {
    'land': 'cloud-browser-20261204-105051.png', 'dash': 'cloud-browser-20261204-105047.png',
    'lesson': 'cloud-browser-20261204-104746.png', 'q0': 'cloud-browser-20261204-104921.png',
    'q1': 'cloud-browser-20261204-104923.png', 'q5': 'cloud-browser-20261204-105001.png',
    'conf': 'cloud-browser-20261204-105006.png', 'res1': 'cloud-browser-20261204-105020.png',
    'res2': 'cloud-browser-20261204-105022.png', 'fc1': 'cloud-browser-20261204-105034.png',
    'fc2': 'cloud-browser-20261204-105042.png',
}


@lru_cache(None)
def shot(k):
    im = Image.open(D + SHOTS[k]).convert('RGB')
    box = (1330, 842, 1600, 900)  # mask account name/email in sidebar corner
    reg = im.crop(box).filter(ImageFilter.GaussianBlur(14))
    im.paste(reg, box)
    return im


@lru_cache(None)
def F(size, w='Bold'):
    return ImageFont.truetype(FD + w + '.ttf', size)


def ease(x):
    x = max(0, min(1, x)); return 1 - (1 - x) ** 3


def back(x):
    x = max(0, min(1, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def lerp(a, b, x): return a + (b - a) * x


@lru_cache(None)
def bgimg(col, grid):
    im = Image.new('RGB', (W, H), col)
    if grid:
        d = ImageDraw.Draw(im)
        lum = sum(col) / 3
        gc = tuple(int(c + (255 - c) * 0.07) if lum < 140 else int(c * 0.93) for c in col)
        for x in range(0, W, 90): d.line([(x, 0), (x, H)], fill=gc, width=1)
        for y in range(0, H, 90): d.line([(0, y), (W, y)], fill=gc, width=1)
    return im


def text_c(d, xy, txt, f, fill, anchor='mm'):
    d.text(xy, txt, font=f, fill=fill, anchor=anchor, direction='rtl', language='ar')


def L(f, w): return f.getlength(w, direction='rtl', language='ar')


def words_line(img, words, cx, cy, f, fill, t, t0, stagger=0.18, dur=0.35, rise=40, fills=None):
    d = ImageDraw.Draw(img)
    gap = int(f.size * 0.28)
    ws = [L(f, w) for w in words]
    total = sum(ws) + gap * (len(words) - 1)
    x = cx + total / 2
    for i, w in enumerate(words):
        x0 = x - ws[i]; x -= ws[i] + gap
        p = ease((t - t0 - i * stagger) / dur)
        if p <= 0: continue
        col = (fills[i] if fills else fill)
        if p >= 1:
            d.text((x0 + ws[i] / 2, cy), w, font=f, fill=col, anchor='mm', direction='rtl', language='ar')
        else:
            lay = Image.new('RGBA', (int(ws[i]) + 80, int(f.size * 1.8)), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.text((lay.width / 2, lay.height / 2), w, font=f, fill=col + (int(255 * p),), anchor='mm', direction='rtl', language='ar')
            img.paste(lay, (int(x0 - 40 + ws[i] / 2 - ws[i] / 2), int(cy - lay.height / 2 + rise * (1 - p))), lay)


def sticker(img, txt, cx, cy, ang, bg, fg, t, t0, size=54):
    p = back((t - t0) / 0.4)
    if p <= 0.02: return
    f = F(size, 'Bold'); wd = int(L(f, txt)) + 80; ht = int(size * 1.9)
    lay = Image.new('RGBA', (wd + 40, ht + 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((22, 28, 22 + wd, 28 + ht), 22, fill=(0, 0, 0, 70))
    ld.rounded_rectangle((20, 20, 20 + wd, 20 + ht), 22, fill=bg + (255,))
    ld.text((20 + wd / 2, 20 + ht / 2), txt, font=f, fill=fg, anchor='mm', direction='rtl', language='ar')
    lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
    lay = lay.resize((max(1, int(lay.width * p)), max(1, int(lay.height * p))), Image.BICUBIC)
    img.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)


WIN = (110, 24, 1700, 870)


def browser(img, k, box0, box1, t, d, pop=True):
    x, y, cw, ch = WIN
    sc = 0.94 + 0.06 * (ease(t / 0.45) if pop else 1)
    fx = ease(t / max(d, 0.1))
    b = [lerp(box0[i], box1[i], fx) for i in range(4)]
    hh = (b[2] - b[0]) * ch / cw; b[3] = b[1] + hh
    if b[3] > 900: b[1] -= b[3] - 900; b[3] = 900
    b[1] = max(0, b[1])
    src = shot(k).crop(tuple(int(v) for v in b)).resize((cw, ch), Image.BICUBIC)
    bar = 44
    win = Image.new('RGBA', (cw + 40, ch + bar + 40), (0, 0, 0, 0)); wd = ImageDraw.Draw(win)
    wd.rounded_rectangle((18, 30, 18 + cw, 30 + ch + bar), 22, fill=(0, 0, 0, 90))
    wd.rounded_rectangle((20, 20, 20 + cw, 20 + ch + bar), 20, fill=(235, 236, 240, 255))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        wd.ellipse((40 + i * 30, 34, 56 + i * 30, 50), fill=c)
    wd.rounded_rectangle((20 + cw / 2 - 260, 28, 20 + cw / 2 + 260, 62), 17, fill=(255, 255, 255, 255))
    wd.text((20 + cw / 2, 45), 'fahmni-mcv-ai.vercel.app', font=F(20, 'Regular'), fill=(90, 94, 105), anchor='mm')
    win.paste(src, (20, 20 + bar))
    if sc < 1:
        win = win.resize((int(win.width * sc), int(win.height * sc)), Image.BICUBIC)
    cx = x + cw / 2; cy = y + (ch + bar) / 2
    img.paste(win, (int(cx - win.width / 2), int(cy - win.height / 2)), win)


def strip(img, col, y, h, t, t0, rot=-2):
    p = ease((t - t0) / 0.5)
    if p <= 0: return
    lay = Image.new('RGBA', (W + 400, h), col + (255,)); lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(lay, (int(-200 - (1 - p) * 1000), y), lay)


def subtitle(img, txt, t, t0, t1):
    f = F(46, 'SemiBold'); words = txt.split(); lines = []; cur = ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if L(f, trial) > 1500 and cur:
            lines.append(cur); cur = w
        else: cur = trial
    lines.append(cur)
    lh = 68; bh = lh * len(lines) + 30
    mw = int(max(L(f, l) for l in lines) + 90)
    lay = Image.new('RGBA', (mw, bh), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    p = ease((t - t0) / 0.15)
    ld.rounded_rectangle((0, 0, mw - 1, bh - 1), 24, fill=(17, 18, 22, int(215 * p)))
    for i, l in enumerate(lines):
        ld.text((mw / 2, 15 + lh * i + lh / 2), l, font=f, fill=(255, 255, 255, int(255 * p)), anchor='mm', direction='rtl', language='ar')
    img.paste(lay, (int((W - mw) / 2), H - 48 - bh), lay)


def sc_hook(img, t, d, c):
    img.paste(bgimg(INK, True)); dd = ImageDraw.Draw(img)
    words_line(img, ['من', 'برومبت'], W / 2, 400, F(210, 'Bold'), PAPER, t, 0.15, 0.25)
    words_line(img, ['لمنصة', 'تعليمية', 'كاملة'], W / 2, 640, F(130, 'Bold'), ORG, t, 0.9, 0.22)
    p = ease((t - 1.6) / 0.6)
    dd.rectangle((W / 2 - 330 * p, 770, W / 2 + 330 * p, 780), fill=COB)


def sc_site(img, t, d, c):
    img.paste(bgimg(tuple(c['bg']), True))
    for i, (k, b0, b1, t0, t1) in enumerate(c['shots']):
        if t0 <= t < t1 or i == len(c['shots']) - 1:
            browser(img, k, b0, b1, t - t0, t1 - t0, pop=(i == 0))
            break
    if c.get('title'):
        sticker(img, c['title'], 330 + L(F(38), c['title']) / 2 * 0.2, 66, -1.5, tuple(c.get('tb', [17, 18, 22])), (244, 243, 239), t, 0.15, 38)
    for (txt, x, y, ang, bg, fg, ts) in c.get('stickers', []):
        sticker(img, txt, x, y, ang, tuple(bg), tuple(fg), t, ts)


def sc_big(img, t, d, c):
    img.paste(bgimg(tuple(c['bg']), True))
    f = F(c.get('size', 170), 'Bold'); lines = c['lines']; n = len(lines)
    cy0 = H / 2 - 40 - (n - 1) * f.size * 1.25 / 2
    for i, ln in enumerate(lines):
        words_line(img, ln.split(), W / 2, cy0 + i * f.size * 1.25, f, tuple(c['colors'][i]), t, 0.1 + i * 0.5, 0.2)
    if c.get('sub'):
        words_line(img, c['sub'].split(), W / 2, 860, F(54, 'Medium'), tuple(c['subc']), t, 1.2, 0.12)


def sc_agent(img, t, d, c):
    img.paste(bgimg(DEEP, True)); dd = ImageDraw.Draw(img)
    words_line(img, ['الأجنت'], W / 2, 190, F(180, 'Bold'), PAPER, t, 0.1)
    words_line(img, ['برنامج', 'ذكاء', 'اصطناعي', 'بينفذ', 'شغل', 'حقيقي'], W / 2, 360, F(64, 'Medium'), (200, 212, 245), t, 0.6, 0.12)
    for i, it in enumerate(['يكتب الكود', 'يجربه', 'يصلح أخطاءه']):
        t0 = 1.3 + i * 0.9; p = back((t - t0) / 0.45)
        if p <= 0.02: continue
        cx = 1460 - i * 500; cy = 680
        w = int(440 * p); h = int(260 * p)
        dd.rounded_rectangle((cx - w / 2 + 8, cy - h / 2 + 10, cx + w / 2 + 8, cy + h / 2 + 10), 30, fill=(10, 20, 70))
        dd.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 30, fill=PAPER)
        if p > 0.9:
            dd.ellipse((cx - 36, cy - 90, cx + 36, cy - 18), fill=ORG if i < 2 else COB)
            dd.text((cx, cy - 54), str(i + 1), font=F(48, 'Bold'), fill=PAPER, anchor='mm')
            text_c(dd, (cx, cy + 62), it, F(54, 'Bold'), INK)


def sc_prompt(img, t, d, c):
    img.paste(bgimg(PAPER, True)); dd = ImageDraw.Draw(img)
    words_line(img, ['البرومبت'], W / 2, 200, F(190, 'Bold'), COB, t, 0.1)
    dd.rounded_rectangle((300, 380, 1620, 690), 36, fill=INK)
    words_line(img, ['رسالة', 'بنكتب', 'فيها', 'للذكاء', 'الاصطناعي'], W / 2, 470, F(80, 'Bold'), PAPER, t, 0.9, 0.2)
    words_line(img, ['إحنا', 'عايزين', 'إيه', 'بالظبط'], W / 2, 600, F(80, 'Bold'), ORG, t, 2.2, 0.2)
    if int(t * 2) % 2 == 0: dd.rectangle((330, 570, 342, 640), fill=PAPER)


def sc_review(img, t, d, c):
    img.paste(bgimg(PAPER, True)); dd = ImageDraw.Draw(img)
    words_line(img, ['الذكاء', 'الاصطناعي', 'بيساعدنا', 'نكتب', 'أسرع'], W / 2, 190, F(90, 'Bold'), INK, t, 0.1, 0.18)
    words_line(img, ['لكن', 'إنت', 'اللي', 'بتقرر'], W / 2, 330, F(70, 'Medium'), (90, 94, 105), t, 1.5, 0.2)
    for i, (txt, col) in enumerate([('افهم المطلوب', COB), ('راجع', ORG), ('اختبر بنفسك', RED)]):
        t0 = 2.4 + i * 0.7; p = back((t - t0) / 0.45)
        if p <= 0.02: continue
        cx = 1500 - i * 540; cy = 700
        w = int(480 * p); h = int(300 * p)
        dd.rounded_rectangle((cx - w / 2 + 8, cy - h / 2 + 10, cx + w / 2 + 8, cy + h / 2 + 10), 34, fill=(200, 198, 190))
        dd.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 34, fill=col)
        if p > 0.9: text_c(dd, (cx, cy), txt, F(70, 'Bold'), PAPER)


def sc_roadmap(img, t, d, c):
    img.paste(bgimg(COB, True)); dd = ImageDraw.Draw(img)
    words_line(img, ['الرحلة', 'كاملة'], W / 2, 130, F(110, 'Bold'), PAPER, t, 0.05)
    for i, it in enumerate(c['items']):
        p = ease((t - c['t0'][i]) / 0.4)
        if p <= 0: continue
        y = 270 + i * 135; xo = (1 - p) * 900
        dd.rounded_rectangle((420 + xo, y, 1500 + xo, y + 112), 30, fill=PAPER)
        dd.ellipse((1500 - 104 + xo, y + 8, 1500 - 8 + xo, y + 104), fill=ORG)
        dd.text((1500 - 56 + xo, y + 56), str(i + 1), font=F(54, 'Bold'), fill=PAPER, anchor='mm')
        text_c(dd, (1500 - 130 + xo, y + 56), it, F(58, 'Bold'), INK, 'rm')


def sc_logo(img, t, d, c):
    img.paste(bgimg(INK, True)); dd = ImageDraw.Draw(img)
    p = max(0.05, back(t / 0.6))
    fs = int(250 * p)
    dd.text((W / 2 + 10, 450), 'فهّمني', font=F(fs, 'Bold'), fill=PAPER, anchor='rm', direction='rtl', language='ar')
    dd.text((W / 2 + 40, 455), 'AI', font=F(fs, 'Bold'), fill=ORG, anchor='lm')
    pp = ease((t - 0.5) / 0.6)
    dd.rectangle((W / 2 - 300 * pp, 610, W / 2 + 300 * pp, 618), fill=COB)
    words_line(img, c['tag'].split(), W / 2, 740, F(70, 'Medium'), (190, 195, 210), t, 0.8, 0.15)


SCENES = dict(hook=sc_hook, site=sc_site, big=sc_big, agent=sc_agent, prompt=sc_prompt, review=sc_review, roadmap=sc_roadmap, logo=sc_logo)
TL = json.load(open(os.environ.get('TL', '/downloads/v3/timeline.json')))


def render_scene(i, t):
    s = TL['scenes'][i]
    img = Image.new('RGB', (W, H))
    SCENES[s['fn']](img, t, s['end'] - s['start'], s['ctx'])
    return img


def frame(n):
    t = n / FPS
    idx = max(i for i, s in enumerate(TL['scenes']) if s['start'] <= t + 1e-6)
    s = TL['scenes'][idx]
    lt = t - s['start']
    img = render_scene(idx, lt)
    tr = 0.28
    if idx > 0 and lt < tr:
        pv = TL['scenes'][idx - 1]
        prev = render_scene(idx - 1, pv['end'] - pv['start'] - 0.01)
        p = ease(lt / tr)
        out = Image.new('RGB', (W, H)); out.paste(prev, (int(-W * 0.35 * p), 0))
        out.paste(img, (int(W * (1 - p)), 0)); img = out
    for (txt, a, b) in TL['subs']:
        if a <= t <= b: subtitle(img, txt, t, a, b)
    ImageDraw.Draw(img).rectangle((0, H - 8, int(W * t / TL['total']), H), fill=ORG)
    return n, img.tobytes()


if __name__ == '__main__':
    out = sys.argv[1]; n0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    n1 = int(sys.argv[3]) if len(sys.argv) > 3 else int(TL['total'] * FPS)
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as p:
        for n, b in p.imap(frame, range(n0, n1), chunksize=4):
            ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
