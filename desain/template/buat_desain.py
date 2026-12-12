#!/usr/bin/env python3
"""Template desain serah terima: versi 01 (blok merah), 17 (sunburst pesta), 19 (story 9:16).

Contoh pakai:
  python3 desain/template/buat_desain.py \
      --foto /path/foto-serah-terima.jpg \
      --unit "Toyota Rush TRD Sportivo 1.5 AT 2019" \
      --lokasi "Karawang"

Hasil: desain/unit-baru/<nama-unit>/ berisi PNG (2x resolusi) + HTML sumbernya.
Default: model 17 (sunburst pesta) + model 20-37 (profesional, elegan, sederhana, dll, tanpa unsur pesta).
Pilih model tertentu: --model 17,21,35   |  semuanya: --model semua

Catatan foto:
- Pakai foto bersih (tanpa kotak teks/caption bawaan). Foto dipotong otomatis ("cover") ke tiap bingkai.
- Kalau orangnya terpotong, geser fokus: --fokus-x 50 --fokus-y 35 (persen; y kecil = tampilkan bagian atas foto).
- Wajah/plat nomor harus disamarkan SEBELUM dipakai kalau memang perlu. Skrip ini tidak menyamarkan apa pun.
"""
import argparse, math, os, random, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DESAIN = os.path.dirname(HERE)

RED, GREEN, INK = '#E31B23', '#8DC63F', '#111111'
YEL, YEL2, ORANGE, BLUE = '#FFD23F', '#FFE680', '#FF8A00', '#2D7FF9'

# ---- Data kontak (ubah di sini kalau berganti) ----
WANUM = '0877-4167-2766'
IGH = '@abumusakreditsyariah'
FBN = 'Abu Musa Kredit Syariah'
WEBS = 'abumusa.co.id'

ICON = {
 'IG': '<path d="M7.8 2h8.4A5.8 5.8 0 0 1 22 7.8v8.4a5.8 5.8 0 0 1-5.8 5.8H7.8A5.8 5.8 0 0 1 2 16.2V7.8A5.8 5.8 0 0 1 7.8 2zm-.2 2A3.6 3.6 0 0 0 4 7.6v8.8A3.6 3.6 0 0 0 7.6 20h8.8a3.6 3.6 0 0 0 3.6-3.6V7.6A3.6 3.6 0 0 0 16.4 4H7.6zM12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6zm5.3-3.2a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z"/>',
 'FB': '<path d="M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.5 1.49-3.89 3.77-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56V12h2.78l-.44 2.89h-2.34v6.99A10 10 0 0 0 22 12z"/>',
 'WEB': '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 9h-3a15.6 15.6 0 0 0-1.3-5.5A8 8 0 0 1 18.9 11zM12 4.1c.9 1.1 1.8 3.1 2 6.9H10c.2-3.8 1.1-5.8 2-6.9zM4.1 13h3a15.6 15.6 0 0 0 1.3 5.5A8 8 0 0 1 4.1 13zm3-2h-3a8 8 0 0 1 4.3-5.5A15.6 15.6 0 0 0 7.1 11zM12 19.9c-.9-1.1-1.8-3.1-2-6.9h4c-.2 3.8-1.1 5.8-2 6.9zm2.6-1.4a15.6 15.6 0 0 0 1.3-5.5h3a8 8 0 0 1-4.3 5.5z"/>',
 'WA': '<path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.9L2 22l5.25-1.38A9.9 9.9 0 1 0 12.04 2zm0 1.8a8.1 8.1 0 1 1-4.2 15.04l-.3-.18-3.1.82.83-3.03-.2-.31A8.1 8.1 0 0 1 12.04 3.8zM8.6 7.3c-.2 0-.52.08-.8.38-.27.3-1.04 1.02-1.04 2.5s1.07 2.9 1.22 3.1c.15.2 2.1 3.2 5.1 4.5 2.5 1.06 3 .85 3.55.8.55-.05 1.76-.72 2-1.42.25-.7.25-1.3.17-1.42-.07-.13-.27-.2-.57-.35-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.27-.47-2.4-1.5-.9-.8-1.5-1.78-1.67-2.08-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.2-.24-.57-.48-.5-.67-.5z"/>',
 'PIN': '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/>',
}

BASE_CSS = """
@font-face{font-family:'Poppins';font-weight:500;src:url('../../assets/fonts/poppins-latin-500-normal.woff2') format('woff2');}
@font-face{font-family:'Poppins';font-weight:600;src:url('../../assets/fonts/poppins-latin-600-normal.woff2') format('woff2');}
@font-face{font-family:'Poppins';font-weight:700;src:url('../../assets/fonts/poppins-latin-700-normal.woff2') format('woff2');}
@font-face{font-family:'Poppins';font-weight:800;src:url('../../assets/fonts/poppins-latin-800-normal.woff2') format('woff2');}
@font-face{font-family:'Playfair';font-weight:700;font-style:normal;src:url('../../assets/fonts/playfair-display-latin-700-normal.woff2') format('woff2');}
@font-face{font-family:'Playfair';font-weight:700;font-style:italic;src:url('../../assets/fonts/playfair-display-latin-700-italic.woff2') format('woff2');}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{background:#ddd;}
.canvas{position:relative;overflow:hidden;font-family:'Poppins',Arial,sans-serif;color:#111;}
.abs{position:absolute;}
.i{width:1.15em;height:1.15em;flex:none;}
.row{display:flex;align-items:center;}
"""

LOGO_H = '<img src="../../assets/logo-horizontal.png" alt="Abu Musa Kredit Syariah" style="display:block;height:{h}px;width:auto;">'

LOGO_V = '<img src="../../assets/logo-vertikal.png" alt="Abu Musa Kredit Syariah" style="display:block;height:{h}px;width:auto;">'

def icon(n):
    return f'<svg class="i" viewBox="0 0 24 24" fill="currentColor">{ICON[n]}</svg>'

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def photo(fx, fy, extra=''):
    return (f"background:url('foto.jpg') no-repeat;background-size:cover;"
            f"background-position:{fx}% {fy}%;{extra}")

def wa(size=52, num=52, color=GREEN, numcolor='#fff'):
    return (f'<div class="row" style="gap:14px;color:{color};"><svg class="i" style="width:{size}px;height:{size}px" viewBox="0 0 24 24" fill="currentColor">{ICON["WA"]}</svg>'
            f'<span style="color:{numcolor};font-weight:800;font-size:{num}px;letter-spacing:-.5px;line-height:1;white-space:nowrap;">{WANUM}</span></div>')

def soc(n, text, color, gap=10):
    return f'<span class="row" style="gap:{gap}px;white-space:nowrap;"><span style="color:{color};display:flex;">{icon(n)}</span>{text}</span>'

def burst(cx, cy, R, r, n, fill, rot, text_html):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n
        rad = R if i % 2 == 0 else r
        pts.append(f'{R + rad*math.cos(a):.1f},{R + rad*math.sin(a):.1f}')
    d = 2 * R
    return (f'<div class="abs" style="left:{cx-R}px;top:{cy-R}px;width:{d}px;height:{d}px;transform:rotate({rot}deg);">'
            f'<svg width="{d}" height="{d}" viewBox="0 0 {d} {d}"><polygon points="{" ".join(pts)}" fill="{fill}" stroke="#111" stroke-width="5" stroke-linejoin="round"/></svg>'
            f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;">{text_html}</div></div>')

def confetti(w, h, n, seed, avoid):
    colors = [RED, GREEN, '#fff', ORANGE, BLUE, '#111']
    rnd = random.Random(seed)
    out, tries = [], 0
    while len(out) < n and tries < 5000:
        tries += 1
        x, y = rnd.uniform(10, w - 30), rnd.uniform(10, h - 30)
        if any(a <= x <= c and b <= y <= d for a, b, c, d in avoid):
            continue
        col, rot, k = rnd.choice(colors), rnd.uniform(0, 360), rnd.choice('rrct')
        if k == 'r':
            out.append(f'<div class="abs" style="left:{x:.0f}px;top:{y:.0f}px;width:{rnd.randint(14,22)}px;height:{rnd.randint(7,10)}px;background:{col};transform:rotate({rot:.0f}deg);"></div>')
        elif k == 'c':
            s = rnd.randint(9, 14)
            out.append(f'<div class="abs" style="left:{x:.0f}px;top:{y:.0f}px;width:{s}px;height:{s}px;border-radius:50%;background:{col};"></div>')
        else:
            out.append(f'<svg class="abs" style="left:{x:.0f}px;top:{y:.0f}px;transform:rotate({rot:.0f}deg);" width="18" height="16" viewBox="0 0 18 16"><polygon points="9,0 18,16 0,16" fill="{col}"/></svg>')
    return ''.join(out)

def bunting(w, sag=40, base=18, n=13, h=88, fw=74):
    colors = [RED, '#fff', GREEN, YEL, '#fff', ORANGE]
    cy = lambda x: base + sag * math.sin(math.pi * x / w)
    path = ' '.join([f'M 0 {cy(0):.1f}'] + [f'L {x} {cy(x):.1f}' for x in range(10, w + 1, 10)])
    flags = []
    for i in range(n):
        x = (i + .5) * w / n
        ang = math.degrees(math.atan2(cy(x + 1) - cy(x - 1), 2))
        flags.append(f'<g transform="translate({x:.1f},{cy(x):.1f}) rotate({ang:.1f})"><polygon points="{-fw/2},0 {fw/2},0 0,{h}" fill="{colors[i % len(colors)]}" stroke="#111" stroke-width="3" stroke-linejoin="round"/></g>')
    H = base + sag + h + 10
    return f'<svg class="abs" style="left:0;top:0;" width="{w}" height="{H}" viewBox="0 0 {w} {H}"><path d="{path}" stroke="#111" stroke-width="3" fill="none"/>{"".join(flags)}</svg>'

def sunburst(cx, cy, step=9):
    return f'background:repeating-conic-gradient(from 0deg at {cx}px {cy}px,{YEL} 0deg {step}deg,{YEL2} {step}deg {step*2}deg);'

def page(title, w, h, body):
    return (f'<!DOCTYPE html>\n<html lang="id"><head><meta charset="UTF-8"><title>{esc(title)}</title>'
            f'<style>{BASE_CSS}</style></head><body><div class="canvas" id="canvas" style="width:{w}px;height:{h}px;">{body}</div></body></html>')

PH_FILTER = 'filter:brightness(1.05) saturate(1.14);'

# ---------------------------------------------------------------------
def d01(CAR, LOC, fx, fy):
    return page('01 Blok merah', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:860px;{photo(fx,fy)}"></div>
<div class="abs row" style="left:0;top:0;width:490px;height:112px;background:#fff;padding-left:44px;border-bottom:6px solid {RED};">{LOGO_H.format(h=62)}</div>
<div class="abs" style="left:0;top:860px;width:1080px;height:270px;background:{RED};color:#fff;padding:40px 52px 0;">
  <div style="font-weight:800;font-size:56px;line-height:1.1;text-transform:uppercase;letter-spacing:-.5px;">Alhamdulillah,<br>akad kredit syariah</div>
  <div class="row" style="margin-top:24px;gap:22px;font-weight:600;font-size:26px;white-space:nowrap;">
    <span>{CAR}</span><span style="opacity:.55;">|</span>
    <span class="row" style="gap:8px;">{icon('PIN')}{LOC}</span>
  </div>
</div>
<div class="abs row" style="left:0;top:1130px;width:1080px;height:130px;background:{INK};color:#fff;padding:0 52px;justify-content:space-between;">
  <div class="row" style="gap:18px;color:{GREEN};"><svg class="i" style="width:58px;height:58px" viewBox="0 0 24 24" fill="currentColor">{ICON['WA']}</svg>
    <span style="color:#fff;font-weight:800;font-size:56px;letter-spacing:-.5px;">{WANUM}</span></div>
  <div style="font-weight:600;font-size:19px;letter-spacing:2px;text-transform:uppercase;color:#aaa;text-align:right;line-height:1.4;">Hubungi<br>Kami</div>
</div>
<div class="abs row" style="left:0;top:1260px;width:1080px;height:90px;background:#fff;padding:0 52px;justify-content:space-between;font-weight:700;font-size:23px;">
  {soc('IG', IGH, RED)}{soc('FB', FBN, RED)}{soc('WEB', WEBS, RED)}
</div>""")

def d17(CAR, LOC, fx, fy):
    return page('17 Sunburst pesta', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;{sunburst(540,560)}"></div>
{confetti(1080,1350,46,21,[(60,170,1020,860),(40,840,1040,1100),(40,1150,1040,1340)])}
{bunting(1080)}
<div class="abs" style="left:84px;top:192px;width:912px;height:660px;background:#fff;padding:14px;transform:rotate(-1.6deg);box-shadow:14px 14px 0 {RED};">
  <div style="width:884px;height:632px;{PH_FILTER}{photo(fx,fy)}"></div>
</div>
{burst(924,236,104,82,14,RED,12,'<div style="color:#fff;font-weight:800;font-size:31px;line-height:1;">SELAMAT!</div>')}
<div class="abs" style="left:0;top:880px;width:1080px;text-align:center;font-weight:800;font-size:86px;line-height:1;letter-spacing:-2px;color:{INK};text-shadow:5px 5px 0 {RED};">ALHAMDULILLAH!</div>
<div class="abs" style="left:0;top:984px;width:1080px;text-align:center;font-weight:800;font-size:46px;line-height:1.1;letter-spacing:-.6px;"><span style="background:#fff;padding:2px 20px 4px;">akad kredit syariah</span></div>
<div class="abs row" style="left:0;top:1070px;width:1080px;justify-content:center;gap:18px;">
  <div style="background:{INK};color:#fff;font-weight:700;font-size:25px;padding:8px 20px 7px;border-radius:6px;white-space:nowrap;">{CAR}</div>
  <div class="row" style="gap:8px;font-weight:700;font-size:24px;white-space:nowrap;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
</div>
<div class="abs" style="left:0;top:1160px;width:1080px;height:190px;background:{GREEN};border-top:5px solid {INK};"></div>
<div class="abs row" style="left:52px;top:1190px;width:976px;justify-content:space-between;">
  <div class="row" style="background:#fff;border:4px solid {INK};border-radius:14px;padding:10px 22px;">{LOGO_H.format(h=52)}</div>
  <div>{wa(52,52,'#fff',INK)}</div>
</div>
<div class="abs row" style="left:52px;top:1296px;width:976px;justify-content:space-between;font-weight:700;font-size:21px;color:{INK};">
  {soc('IG', IGH, INK)}{soc('FB', FBN, INK)}{soc('WEB', WEBS, INK)}
</div>""")

def d19(CAR, LOC, fx, fy):
    return page('19 Story meriah', 1080, 1920, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1920px;{sunburst(540,950)}"></div>
{confetti(1080,1920,64,33,[(40,600,1040,1360),(60,380,1020,600),(40,1380,1040,1700)])}
{bunting(1080,44,18,13,96,80)}
<div class="abs row" style="left:50%;top:292px;transform:translateX(-50%);background:#fff;border:5px solid {INK};border-radius:20px;padding:12px 30px;box-shadow:7px 7px 0 {INK};">{LOGO_H.format(h=62)}</div>
<div class="abs" style="left:0;top:420px;width:1080px;text-align:center;font-weight:800;font-size:96px;line-height:1;letter-spacing:-2.4px;color:{INK};text-shadow:6px 6px 0 {RED};">ALHAMDULILLAH!</div>
<div class="abs" style="left:0;top:538px;width:1080px;text-align:center;font-weight:800;font-size:52px;line-height:1.1;letter-spacing:-.6px;"><span style="background:#fff;padding:2px 24px 5px;">akad kredit syariah</span></div>
<div class="abs" style="left:56px;top:660px;width:968px;height:740px;background:#fff;padding:14px;transform:rotate(1.5deg);box-shadow:14px 14px 0 {RED};">
  <div style="width:940px;height:712px;{PH_FILTER}{photo(fx,fy)}"></div>
</div>
{burst(900,676,112,88,14,RED,-10,'<div style="color:#fff;font-weight:800;font-size:34px;line-height:1;">SELAMAT!</div>')}
<div class="abs row" style="left:0;top:1444px;width:1080px;justify-content:center;gap:18px;">
  <div style="background:{INK};color:#fff;font-weight:700;font-size:28px;padding:9px 22px 8px;border-radius:6px;white-space:nowrap;">{CAR}</div>
  <div class="row" style="gap:8px;font-weight:700;font-size:27px;white-space:nowrap;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
</div>
<div class="abs" style="left:56px;top:1520px;width:968px;height:150px;background:{GREEN};border:5px solid {INK};border-radius:26px;box-shadow:8px 8px 0 {INK};padding:20px 34px 0;">
  {wa(56,60,'#fff',INK)}
  <div class="row" style="justify-content:space-between;margin-top:18px;font-weight:700;font-size:20px;color:{INK};">
    {soc('IG', IGH, INK, 8)}{soc('FB', FBN, INK, 8)}{soc('WEB', WEBS, INK, 8)}
  </div>
</div>""")

LAMA = {'01-blok-merah': (d01, 1080, 1350), '17-sunburst-pesta': (d17, 1080, 1350), '19-story-meriah': (d19, 1080, 1920)}

def semua_model():
    from model_baru import BARU
    m = {}
    m.update(LAMA)
    m.update(BARU)
    return dict(sorted(m.items()))

def pilih_model(spec):
    allm = semua_model()
    if spec in ('default', 'baru'):
        keys = [k for k in allm if k.startswith('17-') or int(k[:2]) >= 20]
    elif spec == 'semua':
        keys = list(allm)
    else:
        want = [x.strip() for x in spec.split(',') if x.strip()]
        keys = [k for k in allm if k[:2] in want]
        if not keys:
            sys.exit(f'Model tidak dikenal: {spec}. Pilihan: ' + ', '.join(allm))
    return [(k, *allm[k]) for k in keys]


RENDER_JS = """
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort()) {
    const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
    await p.goto('file://' + dir + '/' + f);
    await p.waitForLoadState('networkidle');
    await p.evaluate(() => document.fonts.ready);
    await p.locator('#canvas').screenshot({ path: dir + '/' + f.replace('.html', '.png') });
    await p.close();
  }
  await b.close();
})();
"""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--foto', required=True, help='path foto serah terima (jpg/png), tanpa caption bawaan')
    ap.add_argument('--unit', required=True, help='nama unit, mis. "Toyota Rush TRD Sportivo 1.5 AT 2019"')
    ap.add_argument('--lokasi', required=True, help='lokasi serah terima, mis. "Karawang"')
    ap.add_argument('--fokus-x', type=float, default=50, help='titik fokus horizontal foto, 0-100 (default 50)')
    ap.add_argument('--fokus-y', type=float, default=40, help='titik fokus vertikal foto, 0-100 (default 40)')
    ap.add_argument('--model', default='default', help='default = model 17 + 20..37 | semua | daftar nomor, mis. 17,21,35')
    ap.add_argument('--keluar', help='folder hasil (default: desain/unit-baru/<nama-unit>)')
    a = ap.parse_args()

    if not os.path.isfile(a.foto):
        sys.exit(f'Foto tidak ditemukan: {a.foto}')
    slug = re.sub(r'[^a-z0-9]+', '-', a.unit.lower()).strip('-') or 'unit'
    out = os.path.abspath(a.keluar or os.path.join(DESAIN, 'unit-baru', slug))
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(a.foto, os.path.join(out, 'foto.jpg'))

    car, loc = esc(a.unit), esc(a.lokasi)
    chosen = pilih_model(a.model)
    rel = os.path.relpath(os.path.join(DESAIN, 'assets'), out).replace(os.sep, '/')
    for name, fn, w, h in chosen:
        html = fn(car, loc, a.fokus_x, a.fokus_y).replace('../../assets/', rel + '/')
        open(os.path.join(out, name + '.html'), 'w').write(html)
    js = os.path.join(out, '_render.js')
    open(js, 'w').write(RENDER_JS)
    try:
        subprocess.run(['node', js, out], check=True)
    finally:
        os.remove(js)
    print('Selesai ->', out)
    for name, *_ in chosen:
        print('  ', os.path.join(out, name + '.png'))

if __name__ == '__main__':
    main()
