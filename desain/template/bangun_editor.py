#!/usr/bin/env python3
"""Membangun editor desain satu-file (HTML) dari semua model desain.

  python3 desain/template/bangun_editor.py            -> desain/editor/index.html

Cara kerja: tiap fungsi desain (d01, d17, d19, d20..d37) dipanggil dengan token teks
(@@CAR@@, @@LOC@@, @@WA@@ ...) dan warna diganti variabel CSS (var(--red) dst.), lalu
semuanya dibungkus dalam satu halaman yang bisa diedit di browser (foto, teks, warna,
logo) dan diekspor ke PNG. Tidak ada server: foto yang diunggah tidak keluar dari browser.
"""
import base64, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DESAIN = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import buat_desain as bd
import model_baru as mb

TOK = {'WANUM': '@@WA@@', 'IGH': '@@IG@@', 'FBN': '@@FB@@', 'WEBS': '@@WEB@@'}

# --- ganti konstanta teks dengan token (di kedua modul, karena model_baru mengimpor salinan) ---
for mod in (bd, mb):
    for k, v in TOK.items():
        setattr(mod, k, v)
mb.HEAD1, mb.HEAD2 = '@@H1@@', '@@H2@@'

# --- page() mengembalikan (w, h, isi) saja; pembungkus html dibuat editor ---
def _page(title, w, h, body):
    return (w, h, body)
bd.page = _page
mb.page = _page

COLORS = {  # nama variabel -> (hex asli, label)
    'red': ('#E31B23', 'Merah (aksen utama)'),
    'green': ('#8DC63F', 'Hijau'),
    'ink': ('#111111', 'Hitam / teks gelap'),
    'dark': ('#0E0E0E', 'Latar gelap'),
    'yel': ('#FFD23F', 'Kuning'),
    'yel2': ('#FFE680', 'Kuning muda'),
    'orange': ('#FF8A00', 'Oranye'),
    'blue': ('#2D7FF9', 'Biru'),
    'gold': ('#C9B27C', 'Emas'),
    'gold2': ('#D9C48A', 'Emas muda'),
    'cream': ('#F4EFE4', 'Krem'),
}
SWAP = [
    (r'#E31B23', 'var(--red)'), (r'#8DC63F', 'var(--green)'),
    (r'#111111', 'var(--ink)'), (r'#111(?![0-9a-fA-F])', 'var(--ink)'),
    (r'#0E0E0E', 'var(--dark)'), (r'#FFD23F', 'var(--yel)'), (r'#FFE680', 'var(--yel2)'),
    (r'#FF8A00', 'var(--orange)'), (r'#2D7FF9', 'var(--blue)'),
    (r'#C9B27C', 'var(--gold)'), (r'#D9C48A', 'var(--gold2)'), (r'#F4EFE4', 'var(--cream)'),
    (r'#C8161D', 'color-mix(in srgb,var(--red) 88%,#000)'),
]

def _svg_attrs(m):
    """fill=/stroke= berisi var() tidak andal sebagai atribut -> pindahkan ke style (satu per tag)."""
    tag = m.group(0)
    decl = []
    def grab(mm):
        decl.append(f'{mm.group(1)}:{mm.group(2)}')
        return ''
    tag = re.sub(r'\s(fill|stroke)="(var\([^"]*\)|color-mix\([^"]*\))"', grab, tag)
    if decl:
        tag = re.sub(r'\s*(/?>)$', lambda x: f' style="{";".join(decl)}"{x.group(1)}', tag)
    return tag

def tokenise(html, name):
    h = html
    for pat, rep in SWAP:
        h = re.sub(pat, rep, h, flags=re.I)
    h = re.sub(r'<(?:svg|polygon|path|rect|circle|ellipse|line)\b[^>]*>', _svg_attrs, h)
    h = h.replace("background:url('foto.jpg') no-repeat;", 'background-image:var(--photo);background-repeat:no-repeat;')
    h = h.replace('../../assets/logo-horizontal.png', '@@LOGOH@@').replace('../../assets/logo-vertikal.png', '@@LOGOV@@')
    h = h.replace('ALHAMDULILLAH!', '@@H1U@@').replace('SELAMAT!', '@@STIKER@@')
    h = h.replace('Alhamdulillah,', '@@H1@@').replace('akad kredit syariah', '@@H2@@')
    h = h.replace('Serah Terima Unit', '@@LABEL@@').replace('Serah terima unit', '@@LABEL@@')
    assert 'foto.jpg' not in h, name
    return h

def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()

def collect():
    semua = bd.semua_model()
    out = []
    for key, (fn, w, h) in semua.items():
        W, H, body = fn('@@CAR@@', '@@LOC@@', '@@FX@@', '@@FY@@')
        assert (W, H) == (w, h), key
        nama = key.split('-', 1)[1].replace('-', ' ').capitalize()
        rasio = {(1080, 1350): '4:5', (1080, 1920): '9:16', (1920, 1080): '16:9'}.get((W, H), f'{W}×{H}')
        out.append({'id': key[:2], 'nama': nama, 'rasio': rasio, 'w': W, 'h': H, 'html': tokenise(body, key)})
    return out

def font_css():
    ff = os.path.join(DESAIN, 'assets', 'fonts')
    rows = []
    for fam, wt, st, f in [('Poppins', 500, 'normal', 'poppins-latin-500-normal'), ('Poppins', 600, 'normal', 'poppins-latin-600-normal'),
                           ('Poppins', 700, 'normal', 'poppins-latin-700-normal'), ('Poppins', 800, 'normal', 'poppins-latin-800-normal'),
                           ('Playfair', 700, 'normal', 'playfair-display-latin-700-normal'), ('Playfair', 700, 'italic', 'playfair-display-latin-700-italic')]:
        rows.append(f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:{st};src:url(data:font/woff2;base64,{b64(os.path.join(ff, f + '.woff2'))}) format('woff2');}}")
    rows.append(""".canvas{position:relative;overflow:hidden;font-family:'Poppins',Arial,sans-serif;color:var(--ink);}
.canvas *{box-sizing:border-box;margin:0;padding:0;}
.canvas .abs{position:absolute;}
.canvas .i{width:1.15em;height:1.15em;flex:none;}
.canvas .row{display:flex;align-items:center;}""")
    return '\n'.join(rows)

def main():
    data = collect()
    assets = {
        'logoH': b64(os.path.join(DESAIN, 'assets', 'logo-horizontal.png')),
        'logoV': b64(os.path.join(DESAIN, 'assets', 'logo-vertikal.png')),
        'foto': b64(os.path.join(DESAIN, 'assets', 'foto-bersih.jpg')),
        'warna': {k: v[0] for k, v in COLORS.items()},
        'labelWarna': {k: v[1] for k, v in COLORS.items()},
    }
    tpl = open(os.path.join(HERE, 'editor_template.html'), encoding='utf-8').read()
    j = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = (tpl.replace('/*__FONTCSS__*/', font_css())
               .replace('__DESAIN__', j(data)).replace('__ASET__', j(assets)))
    out = os.path.join(DESAIN, 'editor')
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, 'index.html')
    open(p, 'w', encoding='utf-8').write(html)
    print(f'{p}  ({len(html)/1024:.0f} KB, {len(data)} desain)')

if __name__ == '__main__':
    main()
