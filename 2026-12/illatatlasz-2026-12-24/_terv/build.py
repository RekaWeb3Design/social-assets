import sys, json, datetime
sys.path.insert(0, '/home/claude/post2')
from data2 import P2
BASE = 'https://raw.githubusercontent.com/RekaWeb3Design/social-assets/illatatlasz-2026-12/2026-12/illatatlasz-2026-12-24/'
ORDER = ['memories', 'memories-gold', 'gentleman', 'candy', 'gold-dust', 'soho', 'smesh', 'khalifa', 'nectar-dafrique', 'space-cake', 'hello-baby',
         'the-wolf', 'aura', 'morocco', 'sugar-bowl', 'endless-love', 'dominance', 'tenerife', 'miami-zest', 'endless-sea', 'unique-blue']
EMO = {'memories': '🎄', 'memories-gold': '🍯', 'gentleman': '🎩', 'candy': '🍬', 'gold-dust': '✨', 'soho': '🎷', 'smesh': '🍊', 'khalifa': '🥂',
       'nectar-dafrique': '🌍', 'space-cake': '🚀', 'hello-baby': '💌', 'the-wolf': '🐺', 'aura': '🦚', 'morocco': '🕌', 'sugar-bowl': '🧁',
       'endless-love': '🌹', 'dominance': '🍍', 'tenerife': '🐢', 'miami-zest': '🌴', 'endless-sea': '🌊', 'unique-blue': '🐋'}
GTAG = {'női parfüm': '#nőiparfüm', 'férfi parfüm': '#férfiparfüm', 'uniszex parfüm': '#uniszexparfüm'}
def disp(k): return P2[k]['name'].title().replace("D'Afrique", "d'Afrique")
def lst(xs):
    xs = [x[0] for x in xs]
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' és ' + xs[-1]
def notes_line(p): return f"{lst(p['top'])} az elején, {lst(p['heart'])} a szívében, {lst(p['base'])} a végén."
def caption(k, kind, ch):
    p = P2[k]; n = disp(k); hook = ' '.join(p['hook']); e = EMO[k]; slug = f'superz-{k}'
    if kind == 't1': head = f"{hook} {e}\n\nSUPERZ. {n} – {p['gender']}. " + notes_line(p).capitalize()
    elif kind == 't2': head = f"{hook} {e}\n\n{p['who']}\nSUPERZ. {n} – {p['gender']}: {p['top'][0][0]}, {p['heart'][0][0]} és {p['base'][0][0]}."
    else: head = f"Mi van a SUPERZ. {n} üvegében? Lapozz! {e}\n\n{p['gender'].capitalize()}. " + notes_line(p).capitalize()
    if ch == 'pin':
        return f"{hook} SUPERZ. {n} – {p['gender']}: {lst(p['top'][:2])}, {lst(p['base'][:2])}. Kuponkód: ILLATATLASZ10 #reklám"
    link = f"Link: illatatlasz.hu/parfum/{slug}" if ch == 'tt' else f"A parfüm oldala: illatatlasz.hu/parfum/{slug}"
    tags = f"#parfüm {GTAG[p['gender']]} #superz #illatjegyek" + (" #illatatlasz" if ch == 'tt' else '') + " #reklám"
    return f"{head}\n\n{link}\nKuponkód: ILLATATLASZ10 (−10% a magyar SUPERZ.-nél), a superz.com-on: REKA10\n\n{p['q']} Írd meg kommentben!\n\n{tags}"
def files(k, kind, ch):
    f = {'ig': 'ig', 'tt': 'tt', 'pin': 'pin'}[ch]
    if kind == 'car': return [f'{k}_car{i}_{f}.jpg' for i in range(1, 6)] if ch != 'pin' else [f'{k}_car1_pin.jpg']
    return [f'{k}_{kind}_{f}.jpg']
def ttitle(k, kind):
    p = P2[k]; return (f'Mi van a SUPERZ. {disp(k)} üvegében?' if kind == 'car' else ' '.join(p['hook']))[:90]
# schedule
start = datetime.date(2026, 12, 24); slots = []
t2_first = ['gentleman', 'candy']
for i, k in enumerate(ORDER):
    d = start + datetime.timedelta(days=i)
    slots.append((d, 'A', k, 't1'))
    if i < 2: slots.append((d, 'B', t2_first[i], 't2'))
    else: slots.append((d, 'B', ORDER[i - 2], 'car'))
tail = [(ORDER[19], 'car'), (ORDER[20], 'car')] + [(k, 't2') for k in ORDER if k not in t2_first]
d = start + datetime.timedelta(days=len(ORDER)); j = 0
while j < len(tail):
    a = tail[j]; slots.append((d, 'A', a[0], a[1])); j += 1
    if j < len(tail):
        b = tail[j]; slots.append((d, 'B', b[0], b[1])); j += 1
    d += datetime.timedelta(days=1)
TIME = {'A': 11, 'B': 15}; MIN = {'tt': 0, 'ig': 15, 'pin': 30}
posts = []
for d, s, k, kind in slots:
    for ch in ['tt', 'ig', 'pin']:
        posts.append(dict(date=str(d), slot=s, key=k, kind=kind, ch=ch, due=f'{d}T{TIME[s]:02d}:{MIN[ch]:02d}:00+01:00',
                          text=caption(k, kind, ch), files=[BASE + x for x in files(k, kind, ch)], title=ttitle(k, kind),
                          pin_title=f"SUPERZ. {disp(k)}: {' '.join(P2[k]['hook'])}"[:100], url=f'https://illatatlasz.hu/parfum/superz-{k}/', name=disp(k)))
json.dump(posts, open('/home/claude/post2/plan/posts.json', 'w'), ensure_ascii=False, indent=1)
print(len(slots), len(posts), slots[-1][0])
for d, s, k, kind in slots: print(d, s, k, kind)
