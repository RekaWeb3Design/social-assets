"""Papírkollázs képposztok + karusszelek kódból (Illatatlasz)."""
import sys, functools, random
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, '/home/claude/post2'); sys.path.insert(0, '/home/claude/post')
from collage import *
from PIL import Image
from data2 import P2 as P; E = '/home/claude/'
FMT = {'ig': (1080, 1350), 'tt': (1080, 1920), 'pin': (1000, 1500)}
T = 99
def disp(p): return p['name'].title().replace("D'Afrique", "d'Afrique")

@functools.lru_cache(None)
def el(path, size):
    im = Image.open(E + path + '.png').convert('RGBA')
    s = size / max(im.width, im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return shadowed(im, (8, 12), 9, 100)

@functools.lru_cache(None)
def bot(name, h): return sticker(name, h)

def canvas(w, h, col, seed):
    return grain_tex(w, h, col, 7, seed).convert('RGBA')

def wrap(txt, font, size, maxw):
    f = F(font, size); words = txt.split(); lines = []; cur = ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if f.getlength(t) + 44 > maxw and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur); return lines

def text_block(c, txt, cx, y, maxw, col, fg, size, font, seed, step=None, rot=(-1.5, 1.5)):
    lines = wrap(txt, font, size, maxw); step = step or size + 46
    for i, ln in enumerate(lines):
        put(c, label(ln, col, fg, size, font, seed + i), cx, y + i * step, rot=rot[i % 2])
    return y + len(lines) * step

def header(c, p, w, y, k):
    put(c, label('SUPERZ.', INK, CREAM, int(w * 0.042), 'pop', 9), w / 2, y, rot=-1.5)
    ransom(c, p['name'], T, 0, w / 2, y + w * 0.13, int(w * 0.1), maxw=w - 90)

def coupon(c, p, w, y):
    put(c, label('Kuponkód: ILLATATLASZ10', p['bg'][1], CREAM, int(w * 0.05), 'pop', 63), w / 2, y, rot=-2)
    put(c, label('−10% a SUPERZ.-nél · illatatlasz.hu', CREAM, INK, int(w * 0.036), 'semi', 64), w / 2, y + w * 0.1, rot=1.5)

def grid(c, items, w, y0, y1, size, seed):
    n = len(items)
    rows = [items] if n <= 3 else [items[:2], items[2:]] if n == 4 else [items[:3], items[3:]]
    if n == 3: rows = [items[:2], items[2:]]
    rh = (y1 - y0) / len(rows)
    for ri, row in enumerate(rows):
        for ci, (txt, path) in enumerate(row):
            x = w * (ci + 1) / (len(row) + 1); y = y0 + rh * (ri + 0.42)
            r = random.Random(seed + ri * 10 + ci)
            put(c, el(path, size), x, y, rot=r.uniform(-7, 7))
            put(c, label(txt, CREAM, INK, int(w * 0.036), 'semi', seed + ri * 10 + ci), x, y + size * 0.58, rot=r.uniform(-2.5, 2.5))

def notes_card(key, fmt):  # T1
    p = P[key]; w, h = FMT[fmt]; c = canvas(w, h, p['bg'][0], 11)
    tall = h / w > 1.5
    header(c, p, w, h * (0.07 if tall else 0.06), 1)
    put(c, label(p['gender'], p['bg'][1], CREAM, int(w * 0.04), 'pop', 11), w / 2, h * (0.205 if tall else 0.235), rot=-1.5)
    notes = p['top'][:2] + p['heart'][:2] + p['base'][:2]
    rest = p['heart'][2:] + p['base'][2:] + p['top'][2:]
    while len(notes) < 6 and rest: notes.append(rest.pop(0))
    bh = h * (0.34 if tall else 0.38); cy = h * (0.52 if tall else 0.555)
    put(c, bot(p['bottle'], int(bh)), w / 2, cy, scale=1, rot=-2)
    sz = int(w * (0.17 if tall else 0.145))
    ys = [cy - bh * 0.36, cy, cy + bh * 0.36]
    for i, (txt, path) in enumerate(notes):
        side = i % 2; row = i // 2
        x = w * (0.13 if side == 0 else 0.87); y = ys[row]
        put(c, el(path, sz), x, y, rot=(-8 if side == 0 else 8))
        lw = F('semi', int(w * 0.033)).getlength(txt) + 60; lx = min(max(x, lw / 2 + 8), w - lw / 2 - 8)
        put(c, label(txt, CREAM, INK, int(w * (0.033 if len(txt) <= 12 else 0.029)), 'semi', 20 + i), lx, y + sz * 0.55, rot=(-2 if side == 0 else 2))
    coupon(c, p, w, h * (0.86 if tall else 0.845))
    return c.convert('RGB')

def hook_card(key, fmt):  # T2
    p = P[key]; w, h = FMT[fmt]; c = canvas(w, h, p['bg'][2], 12)
    tall = h / w > 1.5
    y = h * (0.09 if tall else 0.075)
    put(c, label(p['hook'][0], CREAM, INK, int(w * 0.062), 'lorai', 31), w / 2, y, rot=-2)
    put(c, label(p['hook'][1], p['bg'][1], CREAM, int(w * 0.07), 'pop', 32), w / 2, y + w * 0.13, rot=1.5)
    cy = h * (0.5 if tall else 0.46); bh = h * (0.33 if tall else 0.31)
    for i, m in enumerate(p['mood'][:2]):
        put(c, el(m, int(w * 0.23)), w * (0.15 if i == 0 else 0.85), cy + bh * (0.25 if i == 0 else -0.1), rot=(-8 if i == 0 else 7))
    put(c, bot(p['bottle'], int(bh)), w / 2, cy, rot=2)
    put(c, label('SUPERZ. ' + disp(p), INK, CREAM, int(w * 0.04), 'pop', 33), w / 2, cy + bh * 0.62, rot=-1.5)
    text_block(c, p['who'], w / 2, cy + bh * 0.62 + w * 0.1, w - 140, CREAM, INK, int(w * 0.033), 'lorai', 40, step=int(w * 0.072))
    coupon(c, p, w, h * (0.87 if tall else 0.865))
    return c.convert('RGB')

def carousel(key, fmt):
    p = P[key]; w, h = FMT[fmt]; tall = h / w > 1.5; out = []
    # 1 cover
    c = canvas(w, h, p['bg'][0], 21)
    header(c, p, w, h * (0.1 if tall else 0.07), 1)
    put(c, label(p['hook'][0] + ' ' + p['hook'][1], CREAM, INK, int(w * 0.045), 'lorai', 22), w / 2, h * (0.27 if tall else 0.28), rot=-1.5)
    put(c, bot(p['bottle'], int(h * (0.38 if tall else 0.44))), w / 2, h * (0.58 if tall else 0.62), rot=-2)
    put(c, label('Lapozz!', p['bg'][1], CREAM, int(w * 0.045), 'pop', 23), w * 0.72, h * (0.86 if tall else 0.9), rot=-3)
    out.append(c)
    for i, (title, items) in enumerate([('AZ ELEJÉN', p['top']), ('A SZÍVÉBEN', p['heart']), ('A VÉGÉN', p['base'])]):
        c = canvas(w, h, p['bg'][[2, 0, 2][i]], 30 + i)
        put(c, label(title, INK, CREAM, int(w * 0.055), 'pop', 40 + i), w / 2, h * 0.09, rot=(-1.5, 1.5, -1.5)[i])
        put(c, label(f'{i + 2}/5', CREAM, INK, int(w * 0.03), 'semi', 45 + i), w * 0.88, h * 0.09, rot=3)
        sz = int(min(w * 0.29, (h * 0.72) / (1 if len(items) <= 2 else 2) * 0.7))
        grid(c, items, w, h * 0.17, h * 0.9, sz, 50 + i * 7)
        put(c, label('SUPERZ. ' + disp(p), p['bg'][1], CREAM, int(w * 0.032), 'pop', 48 + i), w / 2, h * 0.94, rot=1)
        out.append(c)
    c = canvas(w, h, p['bg'][2], 39)
    put(c, label('KINEK VALÓ?', INK, CREAM, int(w * 0.055), 'pop', 60), w / 2, h * 0.08, rot=-1.5)
    yb = text_block(c, p['who'], w / 2, h * 0.17, w - 140, CREAM, INK, int(w * 0.042), 'lorai', 61)
    put(c, bot(p['bottle'], int(h * (0.3 if tall else 0.3))), w / 2, h * 0.5, rot=2)
    coupon(c, p, w, h * 0.71)
    put(c, label(p['q'], p['bg'][0], INK, int(w * 0.04), 'pop', 70), w / 2, h * 0.86, rot=-1.5)
    put(c, label('Írd meg kommentben!', CREAM, INK, int(w * 0.04), 'pop', 71), w / 2, h * 0.93, rot=1.5)
    out.append(c)
    return [x.convert('RGB') for x in out]

if __name__ == '__main__':
    import os
    keys = sys.argv[1].split(',') if len(sys.argv) > 1 else list(P)
    os.makedirs('/home/claude/post2/out', exist_ok=True)
    for k in keys:
        for f in FMT:
            notes_card(k, f).save(f'/home/claude/post2/out/{k}_t1_{f}.jpg', quality=92)
            hook_card(k, f).save(f'/home/claude/post2/out/{k}_t2_{f}.jpg', quality=92)
            for i, s in enumerate(carousel(k, f) if f != 'pin' else carousel(k, f)[:1]):
                s.save(f'/home/claude/post2/out/{k}_car{i + 1}_{f}.jpg', quality=92)
        print(k)
