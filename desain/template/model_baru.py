"""Model desain 20-37 (non-pesta): profesional, elegan, sederhana, dan variasi lainnya.
Dipakai oleh buat_desain.py. Semua fungsi: dNN(CAR, LOC, fx, fy) -> html.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buat_desain import (RED, GREEN, INK, WANUM, IGH, FBN, WEBS, ICON, icon, photo, wa, soc,
                         page, LOGO_H, LOGO_V)

GOLD = '#C9B27C'
GOLD2 = '#D9C48A'
CREAM = '#F4EFE4'
HEAD1, HEAD2 = 'Alhamdulillah,', 'akad kredit syariah'


def cap(fy, n):
    """Batasi fokus-Y agar foto tidak bergeser terlalu jauh (editor web mengirim token teks, jadi dilewati)."""
    return fy if isinstance(fy, str) else min(fy, n)


def lbl(label, value, vsize=24, lcolor='#8a8a8a', vcolor=INK, ls=3):
    return (f'<div><div style="font-weight:600;font-size:13px;letter-spacing:{ls}px;text-transform:uppercase;color:{lcolor};">{label}</div>'
            f'<div style="font-weight:700;font-size:{vsize}px;margin-top:4px;line-height:1.2;color:{vcolor};">{value}</div></div>')


def socials_row(color_icon, text_color, size=21, gap=34, just='flex-start'):
    return (f'<div class="row" style="gap:{gap}px;justify-content:{just};font-weight:600;font-size:{size}px;color:{text_color};white-space:nowrap;">'
            f'{soc("IG", IGH, color_icon)}{soc("FB", FBN, color_icon)}{soc("WEB", WEBS, color_icon)}</div>')


# ======================================================================
# 20  PROFESIONAL
# ======================================================================
def d20(CAR, LOC, fx, fy):
    col = lambda lab, ic, val: (f'<div style="flex:1;"><div style="font-weight:600;font-size:13px;letter-spacing:3px;text-transform:uppercase;color:#9a9a9a;">{lab}</div>'
                                f'<div class="row" style="gap:9px;margin-top:8px;font-weight:600;font-size:20px;color:#fff;white-space:nowrap;"><span style="color:{GREEN};display:flex;">{icon(ic)}</span>{val}</div></div>')
    return page('20 Profesional', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#fff;"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:12px;background:linear-gradient(90deg,{RED} 50%,{GREEN} 50%);"></div>
<div class="abs row" style="left:0;top:12px;width:1080px;height:100px;padding:0 52px;justify-content:space-between;">
  {LOGO_H.format(h=58)}
  <div style="font-weight:600;font-size:17px;letter-spacing:4px;text-transform:uppercase;color:#555;">Serah Terima Unit</div>
</div>
<div class="abs" style="left:0;top:112px;width:1080px;height:680px;{photo(fx,fy)}"></div>
<div class="abs" style="left:52px;top:832px;width:560px;font-weight:800;font-size:48px;line-height:1.08;letter-spacing:-.8px;">{HEAD1}<br><span style="color:{RED};">{HEAD2}</span></div>
<div class="abs" style="left:664px;top:836px;width:364px;border-left:4px solid {INK};padding-left:26px;display:flex;flex-direction:column;gap:22px;">
  {lbl('Unit', CAR, 24)}{lbl('Lokasi', LOC, 24)}
</div>
<div class="abs" style="left:0;top:1000px;width:1080px;height:350px;background:{INK};color:#fff;padding:40px 52px 0;">
  <div class="row" style="justify-content:space-between;">
    {wa(56,56)}
    <div style="font-weight:600;font-size:15px;letter-spacing:3px;text-transform:uppercase;color:#aaa;text-align:right;line-height:1.5;">Hubungi kami<br>via WhatsApp</div>
  </div>
  <div style="height:1px;background:rgba(255,255,255,.2);margin:34px 0 28px;"></div>
  <div class="row" style="gap:24px;align-items:flex-start;">
    {col('Instagram','IG',IGH)}{col('Facebook','FB',FBN)}{col('Website','WEB',WEBS)}
  </div>
</div>""")


# ======================================================================
# 21  ELEGAN (hitam, lengkung, serif)
# ======================================================================
def d21(CAR, LOC, fx, fy):
    return page('21 Elegan', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#0E0E0E;"></div>
<div class="abs" style="left:26px;top:26px;width:1028px;height:1298px;border:1px solid rgba(201,178,124,.75);"></div>
<div class="abs row" style="left:360px;top:62px;width:360px;height:96px;background:{CREAM};justify-content:center;">{LOGO_H.format(h=60)}</div>
<div class="abs" style="left:0;top:184px;width:1080px;text-align:center;font-weight:500;font-size:15px;letter-spacing:7px;text-transform:uppercase;color:{GOLD};">Serah Terima Unit</div>

<div class="abs" style="left:150px;top:230px;width:780px;height:690px;border:1px solid {GOLD};border-radius:390px 390px 0 0;"></div>
<div class="abs" style="left:166px;top:246px;width:748px;height:660px;border-radius:374px 374px 0 0;{photo(fx,cap(fy,40))}"></div>

<div class="abs" style="left:0;top:946px;width:1080px;text-align:center;font-family:'Playfair',Georgia,serif;font-weight:700;font-size:62px;line-height:1.1;color:#fff;">{HEAD1}<br><span style="font-style:italic;color:{GOLD2};">{HEAD2}</span></div>
<div class="abs" style="left:0;top:1100px;width:1080px;text-align:center;font-weight:500;font-size:19px;letter-spacing:3.6px;text-transform:uppercase;color:#e9e4d8;white-space:nowrap;">{CAR} &nbsp;·&nbsp; {LOC}</div>
<div class="abs" style="left:500px;top:1160px;width:80px;height:1px;background:{GOLD};"></div>
<div class="abs" style="left:0;top:1184px;width:1080px;text-align:center;font-weight:600;font-size:34px;letter-spacing:3px;color:{CREAM};">WhatsApp &nbsp;{WANUM}</div>
<div class="abs" style="left:0;top:1252px;width:1080px;">{socials_row(GOLD, '#b9b3a4', 19, 38, 'center')}</div>
""")


# ======================================================================
# 22  SEDERHANA
# ======================================================================
def d22(CAR, LOC, fx, fy):
    return page('22 Sederhana', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#fff;"></div>
<div class="abs" style="left:70px;top:54px;">{LOGO_H.format(h=56)}</div>
<div class="abs" style="left:70px;top:150px;width:940px;height:690px;{photo(fx,fy)}"></div>
<div class="abs" style="left:70px;top:884px;font-weight:700;font-size:46px;line-height:1.12;letter-spacing:-.8px;">{HEAD1}<br>{HEAD2}</div>
<div class="abs" style="left:70px;top:1008px;width:64px;height:6px;background:{RED};"></div>
<div class="abs" style="left:70px;top:1044px;font-weight:600;font-size:30px;">{CAR}</div>
<div class="abs row" style="left:70px;top:1092px;gap:8px;font-weight:500;font-size:25px;color:#555;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
<div class="abs" style="left:70px;top:1180px;font-weight:800;font-size:44px;letter-spacing:-.5px;">{WANUM}</div>
<div class="abs" style="left:70px;top:1252px;">{socials_row(RED, '#555', 20, 30)}</div>
""")


# ======================================================================
# 23  KARTU MENUMPUK
# ======================================================================
def d23(CAR, LOC, fx, fy):
    return page('23 Kartu menumpuk', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#EFEFEC;"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:960px;{photo(fx,fy)}"></div>
<div class="abs row" style="left:0;top:0;width:480px;height:108px;background:#fff;padding-left:44px;">{LOGO_H.format(h=60)}</div>
<div class="abs" style="left:60px;top:790px;width:960px;height:470px;background:#fff;border-left:14px solid {RED};padding:40px 52px 0 50px;">
  <div style="font-weight:800;font-size:50px;line-height:1.08;letter-spacing:-1px;">{HEAD1}<br>{HEAD2}</div>
  <div class="row" style="margin-top:18px;gap:22px;font-weight:600;font-size:24px;color:#333;white-space:nowrap;">
    <span>{CAR}</span><span style="color:#bbb;">|</span><span class="row" style="gap:7px;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</span></div>
  <div style="height:2px;background:{INK};margin:22px 0 20px;"></div>
  <div class="row" style="justify-content:space-between;">{wa(50,50,GREEN,INK)}
    <div style="font-weight:600;font-size:15px;letter-spacing:3px;text-transform:uppercase;color:#888;text-align:right;line-height:1.5;">Hubungi<br>kami</div></div>
  <div style="margin-top:24px;">{socials_row(RED, '#333', 20, 0, 'space-between')}</div>
</div>
""")


# ======================================================================
# 24  BELAH DUA
# ======================================================================
def d24(CAR, LOC, fx, fy):
    return page('24 Belah dua', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:640px;background:{RED};"></div>
<div class="abs" style="left:0;top:640px;width:1080px;height:710px;background:#fff;"></div>
<div class="abs row" style="left:52px;top:44px;width:1000px;justify-content:space-between;">
  <div class="row" style="background:#fff;border-radius:10px;padding:8px 22px;">{LOGO_H.format(h=52)}</div>
  <div style="color:#fff;font-weight:600;font-size:17px;letter-spacing:4px;text-transform:uppercase;">Serah Terima Unit</div>
</div>
<div class="abs" style="left:52px;top:150px;color:#fff;font-weight:800;font-size:64px;line-height:1.06;letter-spacing:-1.2px;">{HEAD1}<br>{HEAD2}</div>
<div class="abs" style="left:90px;top:330px;width:900px;height:640px;border:12px solid #fff;{photo(fx,fy)}"></div>
<div class="abs row" style="left:90px;top:1000px;gap:20px;">
  <div style="background:{INK};color:#fff;font-weight:600;font-size:25px;padding:8px 20px 7px;white-space:nowrap;">{CAR}</div>
  <div class="row" style="gap:8px;font-weight:600;font-size:24px;white-space:nowrap;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
</div>
<div class="abs" style="left:90px;top:1082px;">{wa(48,50,GREEN,INK)}</div>
<div class="abs" style="left:90px;top:1160px;">{socials_row(RED, '#333', 20, 28)}</div>
<div class="abs" style="left:0;top:1290px;width:1080px;height:60px;background:{GREEN};"></div>
""")


# ======================================================================
# 25  FOTO BULAT
# ======================================================================
def d25(CAR, LOC, fx, fy):
    return page('25 Foto bulat', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#fff;"></div>
<div class="abs row" style="left:0;top:36px;width:1080px;justify-content:center;">{LOGO_H.format(h=58)}</div>
<div class="abs" style="left:176px;top:132px;width:728px;height:728px;border:10px solid {RED};border-radius:50%;"></div>
<div class="abs" style="left:204px;top:160px;width:672px;height:672px;border-radius:50%;border:12px solid {GREEN};{photo(fx,fy)}"></div>
<div class="abs" style="left:0;top:892px;width:1080px;text-align:center;font-weight:800;font-size:52px;line-height:1.08;letter-spacing:-1px;">{HEAD1}<br><span style="color:{RED};">{HEAD2}</span></div>
<div class="abs row" style="left:0;top:1022px;width:1080px;justify-content:center;gap:20px;">
  <div style="background:{INK};color:#fff;font-weight:600;font-size:24px;padding:8px 20px 7px;white-space:nowrap;">{CAR}</div>
  <div class="row" style="gap:8px;font-weight:600;font-size:23px;white-space:nowrap;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
</div>
<div class="abs" style="left:0;top:1120px;width:1080px;height:230px;background:{INK};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;">
  {wa(52,54)}
  {socials_row(GREEN, '#e6e6e6', 20, 32, 'center')}
</div>
""")


# ======================================================================
# 26  SINEMA (letterbox + subtitle)
# ======================================================================
def d26(CAR, LOC, fx, fy):
    return page('26 Sinema', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#050505;"></div>
<div class="abs row" style="left:50%;top:60px;transform:translateX(-50%);background:#fff;border-radius:8px;padding:10px 28px;">{LOGO_H.format(h=56)}</div>
<div class="abs" style="left:0;top:176px;width:1080px;text-align:center;font-weight:500;font-size:15px;letter-spacing:8px;text-transform:uppercase;color:#8d8d8d;">Serah Terima Unit</div>
<div class="abs" style="left:0;top:262px;width:1080px;height:600px;{photo(fx,cap(fy,34))}"></div>
<div class="abs" style="left:0;top:262px;width:1080px;height:3px;background:{RED};"></div>
<div class="abs" style="left:0;top:859px;width:1080px;height:3px;background:{RED};"></div>
<div class="abs" style="left:0;top:910px;width:1080px;text-align:center;font-weight:600;font-size:44px;line-height:1.2;color:#fff;text-shadow:0 2px 0 #000;">{HEAD1} {HEAD2}</div>
<div class="abs" style="left:0;top:988px;width:1080px;text-align:center;font-weight:500;font-size:21px;letter-spacing:3px;text-transform:uppercase;color:#a8a8a8;white-space:nowrap;">{CAR} &nbsp;·&nbsp; {LOC}</div>
<div class="abs" style="left:0;top:1090px;width:1080px;display:flex;flex-direction:column;align-items:center;gap:26px;color:#fff;">
  {wa(50,52)}
  {socials_row(GREEN, '#cfcfcf', 20, 32, 'center')}
</div>
""")


# ======================================================================
# 27  UNIT SEBAGAI JUDUL
# ======================================================================
def d27(CAR, LOC, fx, fy):
    n = len(CAR)
    size = 96 if n <= 14 else 84 if n <= 22 else 70
    return page('27 Unit judul', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#fff;"></div>
<div class="abs row" style="left:52px;top:46px;width:976px;justify-content:space-between;">
  {LOGO_H.format(h=56)}
  <div style="font-weight:600;font-size:17px;letter-spacing:4px;text-transform:uppercase;color:#555;">Serah Terima Unit</div>
</div>
<div class="abs" style="left:0;top:136px;width:1080px;height:894px;display:flex;flex-direction:column;">
  <div style="flex:none;padding:0 52px;font-weight:800;font-size:{size}px;line-height:1;letter-spacing:-2.5px;text-transform:uppercase;text-wrap:balance;">{CAR}</div>
  <div class="row" style="flex:none;padding:0 52px;margin:18px 0 28px;gap:8px;font-weight:600;font-size:28px;color:#444;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
  <div style="flex:1;{photo(fx,cap(fy,38))}"></div>
</div>
<div class="abs row" style="left:0;top:1030px;width:1080px;height:96px;background:{RED};padding:0 52px;color:#fff;font-weight:700;font-size:38px;letter-spacing:-.5px;">{HEAD1} {HEAD2}</div>
<div class="abs" style="left:0;top:1126px;width:1080px;height:224px;background:{INK};color:#fff;padding:34px 52px 0;">
  {wa(54,56)}
  <div style="margin-top:26px;">{socials_row(GREEN, '#dcdcdc', 20, 0, 'space-between')}</div>
</div>
""")


# ======================================================================
# 28  DUOTONE
# ======================================================================
def d28(CAR, LOC, fx, fy):
    return page('28 Duotone', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;filter:grayscale(1) contrast(1.15) brightness(.9);{photo(fx,fy)}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{RED};mix-blend-mode:multiply;opacity:.93;"></div>
<div class="abs row" style="left:50%;top:44px;transform:translateX(-50%);background:#fff;border-radius:10px;padding:9px 28px;">{LOGO_H.format(h=54)}</div>
<div class="abs" style="left:0;top:148px;width:1080px;text-align:center;color:#fff;font-weight:800;font-size:62px;line-height:1.06;letter-spacing:-1.2px;">{HEAD1}<br>{HEAD2}</div>
<div class="abs" style="left:0;top:930px;width:1080px;height:150px;background:#C8161D;"></div>
<div class="abs" style="left:100px;top:340px;width:880px;height:600px;border:12px solid #fff;{photo(fx,fy)}"></div>
<div class="abs row" style="left:0;top:974px;width:1080px;justify-content:center;gap:20px;color:#fff;">
  <div style="background:#fff;color:{INK};font-weight:700;font-size:24px;padding:8px 20px 7px;white-space:nowrap;">{CAR}</div>
  <div class="row" style="gap:8px;font-weight:600;font-size:24px;white-space:nowrap;">{icon('PIN')}{LOC}</div>
</div>
<div class="abs" style="left:0;top:1080px;width:1080px;height:270px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;">
  {wa(54,56,GREEN,INK)}
  {socials_row(RED, '#333', 20, 32, 'center')}
</div>
""")


# ======================================================================
# 29  PETA LOKASI
# ======================================================================
def d29(CAR, LOC, fx, fy):
    roads = ('<g fill="none" stroke-linecap="round">'
             '<path d="M -40 330 L 1120 440" stroke="#D2CEC1" stroke-width="40"/><path d="M 210 -40 L 360 1390" stroke="#D2CEC1" stroke-width="40"/>'
             '<path d="M -40 800 C 400 720 700 860 1120 760" stroke="#D2CEC1" stroke-width="40"/><path d="M 780 -40 L 700 1390" stroke="#D2CEC1" stroke-width="40"/>'
             '<path d="M -40 330 L 1120 440" stroke="#fff" stroke-width="30"/><path d="M 210 -40 L 360 1390" stroke="#fff" stroke-width="30"/>'
             '<path d="M -40 800 C 400 720 700 860 1120 760" stroke="#fff" stroke-width="30"/><path d="M 780 -40 L 700 1390" stroke="#fff" stroke-width="30"/>'
             '<path d="M -40 600 L 1120 560 M 500 -40 L 560 1390 M -40 1000 L 1120 1060 M 960 -40 L 1000 1390 M 80 -40 L 40 1390" stroke="#DDD9CD" stroke-width="9"/></g>')
    return page('29 Peta lokasi', 1080, 1350, f"""
<svg class="abs" style="left:0;top:0;" width="1080" height="1350" viewBox="0 0 1080 1350">
  <rect width="1080" height="1350" fill="#EDEBE4"/>
  <path d="M -20 880 C 120 800 270 850 340 980 L 320 1400 L -20 1400Z" fill="#D3E4B8"/>
  <path d="M 1100 180 C 900 250 820 420 900 560 S 1010 790 1100 850Z" fill="#C3DCEB"/>
  {roads}
</svg>
<div class="abs row" style="left:0;top:0;width:1080px;height:104px;background:#fff;padding:0 52px;justify-content:space-between;border-bottom:4px solid {INK};">
  {LOGO_H.format(h=56)}
  <div style="font-weight:600;font-size:16px;letter-spacing:4px;text-transform:uppercase;color:#555;">Serah Terima Unit</div>
</div>
<div class="abs row" style="left:52px;top:150px;gap:20px;">
  <svg width="86" height="104" viewBox="0 0 24 29"><path d="M12 1a9 9 0 0 0-9 9c0 6.7 9 17 9 17s9-10.3 9-17a9 9 0 0 0-9-9z" fill="{RED}" stroke="#111" stroke-width="1.4"/><circle cx="12" cy="10" r="3.6" fill="#fff"/></svg>
  <div style="background:#fff;border:4px solid {INK};padding:10px 28px 12px;"><div style="font-weight:600;font-size:14px;letter-spacing:3px;text-transform:uppercase;color:#777;">Lokasi serah terima</div><div style="font-weight:800;font-size:42px;letter-spacing:-.8px;line-height:1.15;white-space:nowrap;">{LOC}</div></div>
</div>
<div class="abs" style="left:100px;top:310px;width:880px;height:600px;background:#fff;padding:12px;border:4px solid {INK};"><div style="width:848px;height:568px;{photo(fx,fy)}"></div></div>
<div class="abs" style="left:100px;top:944px;width:880px;background:#fff;border:4px solid {INK};padding:16px 30px 18px;">
  <div style="font-weight:800;font-size:40px;line-height:1.1;letter-spacing:-.8px;">{HEAD1} <span style="color:{RED};">{HEAD2}</span></div>
  <div style="margin-top:8px;font-weight:600;font-size:24px;color:#333;">{CAR}</div>
</div>
<div class="abs" style="left:0;top:1146px;width:1080px;height:204px;background:{INK};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;">
  {wa(52,54)}
  {socials_row(GREEN, '#e0e0e0', 20, 32, 'center')}
</div>
""")


# ======================================================================
# 30  SAMPUL MAJALAH
# ======================================================================
def d30(CAR, LOC, fx, fy):
    line = lambda text, bg, fg, size, extra='': (f'<div style="display:inline-block;background:{bg};color:{fg};font-weight:800;font-size:{size}px;line-height:1;'
                                                  f'padding:10px 20px 12px;letter-spacing:-.8px;{extra}">{text}</div>')
    return page('30 Sampul majalah', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#fff;"></div>
<div class="abs row" style="left:0;top:0;width:1080px;height:172px;justify-content:center;border-bottom:6px solid {INK};">{LOGO_H.format(h=100)}</div>
<div class="abs" style="left:0;top:178px;width:1080px;height:1030px;{photo(fx,fy)}"></div>
<div class="abs row" style="left:0;top:178px;width:1080px;height:44px;background:{INK};padding:0 52px;justify-content:space-between;color:#fff;font-weight:600;font-size:14px;letter-spacing:4px;text-transform:uppercase;">
  <span>Serah Terima Unit</span><span>Akad Syariah</span><span>{WEBS}</span></div>
<div class="abs" style="left:52px;top:928px;display:flex;flex-direction:column;align-items:flex-start;gap:7px;">
  {line(HEAD1, '#fff', INK, 50)}
  {line(HEAD2, RED, '#fff', 50)}
  <div class="row" style="gap:8px;margin-top:4px;">{line(CAR, INK, '#fff', 23, 'padding:8px 16px 9px;white-space:nowrap;')}{line(LOC, GREEN, INK, 23, 'padding:8px 16px 9px;white-space:nowrap;')}</div>
</div>
<div class="abs" style="left:0;top:1208px;width:1080px;height:142px;background:{INK};color:#fff;padding:26px 52px 0;">
  {wa(46,48)}
  <div style="margin-top:20px;">{socials_row(GREEN, '#dcdcdc', 19, 0, 'space-between')}</div>
</div>
""")


# ======================================================================
# 31  REL VERTIKAL
# ======================================================================
def d31(CAR, LOC, fx, fy):
    return page('31 Rel vertikal', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#fff;"></div>
<div class="abs" style="left:0;top:0;width:140px;height:1350px;background:{RED};"></div>
<div class="abs" style="left:0;top:0;width:140px;height:1350px;display:flex;align-items:center;justify-content:center;">
  <div style="writing-mode:vertical-rl;transform:rotate(180deg);color:#fff;font-weight:800;font-size:60px;letter-spacing:-.5px;white-space:nowrap;text-transform:uppercase;">{HEAD1} {HEAD2}</div>
</div>
<div class="abs row" style="left:190px;top:34px;width:850px;justify-content:space-between;">
  {LOGO_H.format(h=56)}
  <div style="font-weight:600;font-size:15px;letter-spacing:4px;text-transform:uppercase;color:#666;">Serah Terima Unit</div>
</div>
<div class="abs" style="left:140px;top:120px;width:940px;height:650px;{photo(fx,fy)}"></div>
<div class="abs" style="left:190px;top:812px;width:830px;">
  <div style="font-weight:800;font-size:44px;line-height:1.1;letter-spacing:-.8px;">{CAR}</div>
  <div class="row" style="gap:8px;margin-top:10px;font-weight:600;font-size:26px;color:#444;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
</div>
<div class="abs" style="left:140px;top:1000px;width:940px;height:350px;background:{GREEN};padding:44px 50px 0;">
  <div style="font-weight:700;font-size:16px;letter-spacing:3px;text-transform:uppercase;color:{INK};">Hubungi kami · WhatsApp</div>
  <div style="margin-top:12px;">{wa(52,58,'#fff',INK)}</div>
  <div style="margin-top:30px;display:flex;flex-direction:column;gap:12px;font-weight:600;font-size:21px;color:{INK};">
    {soc('IG', IGH, INK)}{soc('FB', FBN, INK)}{soc('WEB', WEBS, INK)}</div>
</div>
""")


# ======================================================================
# 32  MAP BERKAS
# ======================================================================
def d32(CAR, LOC, fx, fy):
    return page('32 Map berkas', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#CBC5B6;"></div>
<div class="abs" style="left:50px;top:52px;width:380px;height:84px;background:#E6D0A0;border-radius:14px 14px 0 0;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:20px;letter-spacing:3px;text-transform:uppercase;color:#4a3f26;">Serah Terima Unit</div>
<div class="abs" style="left:50px;top:122px;width:980px;height:1180px;background:#E6D0A0;border-radius:0 14px 14px 14px;box-shadow:0 2px 0 #c9b27c inset;"></div>
<div class="abs row" style="left:700px;top:150px;background:#fff;padding:8px 20px;transform:rotate(2deg);border:2px solid #d8cfb8;">{LOGO_H.format(h=48)}</div>

<div class="abs" style="left:112px;top:236px;width:860px;height:620px;background:#fff;padding:14px;transform:rotate(-1.4deg);box-shadow:0 3px 8px rgba(60,40,10,.3);"><div style="width:832px;height:592px;{photo(fx,fy)}"></div></div>
<svg class="abs" style="left:138px;top:198px;transform:rotate(-8deg);" width="44" height="110" viewBox="0 0 44 110"><path d="M10 40 V 90 a 12 12 0 0 0 24 0 V 18 a 9 9 0 0 0 -18 0 V 80" fill="none" stroke="#8a8a8a" stroke-width="4" stroke-linecap="round"/></svg>

<div class="abs" style="left:112px;top:906px;width:860px;background:#fff;padding:18px 30px 20px;border:2px solid #d8cfb8;">
  <div style="font-weight:800;font-size:38px;line-height:1.1;letter-spacing:-.8px;white-space:nowrap;">{HEAD1} <span style="color:{RED};">{HEAD2}</span></div>
</div>
<div class="abs row" style="left:112px;top:1042px;gap:14px;">
  <div style="background:{INK};color:#fff;font-weight:600;font-size:24px;padding:8px 18px 7px;white-space:nowrap;transform:rotate(-1deg);">{CAR}</div>
  <div class="row" style="gap:7px;background:{INK};color:#fff;font-weight:600;font-size:23px;padding:8px 18px 7px;white-space:nowrap;transform:rotate(1deg);"><span style="color:{GREEN};display:flex;">{icon('PIN')}</span>{LOC}</div>
</div>
<div class="abs" style="left:112px;top:1126px;width:860px;height:150px;background:#fff;border:2px solid #d8cfb8;padding:20px 30px 0;">
  {wa(46,48,GREEN,INK)}
  <div style="margin-top:20px;">{socials_row(RED, '#333', 19, 0, 'space-between')}</div>
</div>
""")


# ======================================================================
# 33  KUTIPAN
# ======================================================================
def d33(CAR, LOC, fx, fy):
    return page('33 Kutipan', 1080, 1350, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:#fff;"></div>
<div class="abs row" style="left:70px;top:48px;width:940px;justify-content:space-between;">
  {LOGO_H.format(h=54)}
  <div style="font-weight:600;font-size:15px;letter-spacing:4px;text-transform:uppercase;color:#666;">Serah Terima Unit</div>
</div>
<div class="abs" style="left:56px;top:118px;font-family:'Playfair',Georgia,serif;font-weight:700;font-size:260px;line-height:1;color:{RED};">&ldquo;</div>
<div class="abs" style="left:70px;top:290px;width:940px;font-family:'Playfair',Georgia,serif;font-weight:700;font-size:78px;line-height:1.06;letter-spacing:-1px;">{HEAD1}<br><span style="font-style:italic;color:{RED};">{HEAD2}.</span></div>
<div class="abs" style="left:70px;top:520px;width:940px;height:520px;border:5px solid {INK};padding:10px;"><div style="width:920px;height:490px;{photo(fx,cap(fy,38))}"></div></div>
<div class="abs row" style="left:70px;top:1070px;gap:22px;font-weight:600;font-size:23px;color:#333;white-space:nowrap;">
  <span style="background:{INK};color:#fff;padding:7px 18px 6px;">{CAR}</span>
  <span class="row" style="gap:7px;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</span></div>
<div class="abs" style="left:70px;top:1160px;width:940px;height:2px;background:{INK};"></div>
<div class="abs row" style="left:70px;top:1190px;width:940px;justify-content:space-between;">{wa(48,48,GREEN,INK)}
  <div style="font-weight:600;font-size:15px;letter-spacing:3px;text-transform:uppercase;color:#777;text-align:right;line-height:1.5;">Hubungi<br>kami</div></div>
<div class="abs" style="left:70px;top:1268px;width:940px;">{socials_row(RED, '#333', 20, 0, 'space-between')}</div>
""")


# ======================================================================
# 34  STORY ELEGAN
# ======================================================================
def d34(CAR, LOC, fx, fy):
    return page('34 Story elegan', 1080, 1920, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:#0E0E0E;"></div>
<div class="abs" style="left:30px;top:30px;width:1020px;height:1860px;border:1px solid rgba(201,178,124,.75);"></div>
<div class="abs row" style="left:360px;top:280px;width:360px;height:96px;background:{CREAM};justify-content:center;">{LOGO_H.format(h=60)}</div>
<div class="abs" style="left:0;top:402px;width:1080px;text-align:center;font-weight:500;font-size:15px;letter-spacing:7px;text-transform:uppercase;color:{GOLD};">Serah Terima Unit</div>
<div class="abs" style="left:150px;top:466px;width:780px;height:740px;border:1px solid {GOLD};border-radius:390px 390px 0 0;"></div>
<div class="abs" style="left:166px;top:482px;width:748px;height:710px;border-radius:374px 374px 0 0;{photo(fx,cap(fy,36))}"></div>
<div class="abs" style="left:0;top:1236px;width:1080px;text-align:center;font-family:'Playfair',Georgia,serif;font-weight:700;font-size:66px;line-height:1.1;color:#fff;">{HEAD1}<br><span style="font-style:italic;color:{GOLD2};">{HEAD2}</span></div>
<div class="abs" style="left:0;top:1394px;width:1080px;text-align:center;font-weight:500;font-size:20px;letter-spacing:3.6px;text-transform:uppercase;color:#e9e4d8;white-space:nowrap;">{CAR}</div>
<div class="abs" style="left:0;top:1432px;width:1080px;text-align:center;font-weight:500;font-size:20px;letter-spacing:3.6px;text-transform:uppercase;color:#b9b3a4;">{LOC}</div>
<div class="abs" style="left:500px;top:1494px;width:80px;height:1px;background:{GOLD};"></div>
<div class="abs" style="left:0;top:1520px;width:1080px;text-align:center;font-weight:600;font-size:36px;letter-spacing:3px;color:{CREAM};">{WANUM}</div>
<div class="abs" style="left:0;top:1584px;width:1080px;">{socials_row(GOLD, '#b9b3a4', 18, 30, 'center')}</div>
""")


# ======================================================================
# 35  STORY SEDERHANA
# ======================================================================
def d35(CAR, LOC, fx, fy):
    return page('35 Story sederhana', 1080, 1920, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:#fff;"></div>
<div class="abs" style="left:70px;top:290px;">{LOGO_H.format(h=62)}</div>
<div class="abs" style="left:70px;top:410px;width:940px;height:780px;{photo(fx,fy)}"></div>
<div class="abs" style="left:70px;top:1236px;font-weight:700;font-size:56px;line-height:1.1;letter-spacing:-1px;">{HEAD1}<br>{HEAD2}</div>
<div class="abs" style="left:70px;top:1376px;width:70px;height:7px;background:{RED};"></div>
<div class="abs" style="left:70px;top:1412px;font-weight:600;font-size:32px;">{CAR}</div>
<div class="abs row" style="left:70px;top:1462px;gap:8px;font-weight:500;font-size:27px;color:#555;"><span style="color:{RED};display:flex;">{icon('PIN')}</span>{LOC}</div>
<div class="abs" style="left:70px;top:1540px;font-weight:800;font-size:50px;letter-spacing:-.5px;">{WANUM}</div>
<div class="abs" style="left:70px;top:1612px;">{socials_row(RED, '#555', 20, 26)}</div>
""")


# ======================================================================
# 36  STORY PROFESIONAL
# ======================================================================
def d36(CAR, LOC, fx, fy):
    return page('36 Story profesional', 1080, 1920, f"""
<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{INK};"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:12px;background:linear-gradient(90deg,{RED} 50%,{GREEN} 50%);"></div>
<div class="abs row" style="left:0;top:12px;width:1080px;height:400px;background:#fff;padding-top:200px;justify-content:center;">{LOGO_H.format(h=84)}</div>
<div class="abs" style="left:0;top:412px;width:1080px;height:800px;{photo(fx,fy)}"></div>
<div class="abs" style="left:0;top:1212px;width:1080px;height:260px;background:{RED};color:#fff;padding:44px 56px 0;">
  <div style="font-weight:600;font-size:18px;letter-spacing:5px;text-transform:uppercase;opacity:.85;">Serah terima unit</div>
  <div style="margin-top:12px;font-weight:800;font-size:60px;line-height:1.06;letter-spacing:-1px;">{HEAD1}<br>{HEAD2}</div>
</div>
<div class="abs" style="left:56px;top:1508px;color:#fff;">
  <div class="row" style="gap:20px;"><span style="background:#fff;color:{INK};font-weight:700;font-size:28px;padding:8px 20px 7px;white-space:nowrap;">{CAR}</span>
    <span class="row" style="gap:8px;font-weight:600;font-size:27px;white-space:nowrap;"><span style="color:{GREEN};display:flex;">{icon('PIN')}</span>{LOC}</span></div>
  <div style="margin-top:34px;">{wa(54,58)}</div>
  <div style="margin-top:28px;">{socials_row(GREEN, '#dcdcdc', 20, 28)}</div>
</div>
""")


# ======================================================================
# 37  LANSKAP PROFESIONAL (16:9)
# ======================================================================
def d37(CAR, LOC, fx, fy):
    return page('37 Lanskap profesional', 1920, 1080, f"""
<div class="abs" style="left:0;top:0;width:1920px;height:1080px;background:#fff;"></div>
<div class="abs" style="left:0;top:0;width:1100px;height:1080px;{photo(fx,fy)}"></div>
<div class="abs" style="left:1100px;top:0;width:12px;height:1080px;background:linear-gradient(180deg,{RED} 50%,{GREEN} 50%);"></div>
<div class="abs" style="left:1190px;top:70px;">{LOGO_H.format(h=80)}</div>
<div class="abs" style="left:1190px;top:220px;font-weight:600;font-size:19px;letter-spacing:5px;text-transform:uppercase;color:#777;">Serah Terima Unit</div>
<div class="abs" style="left:1190px;top:264px;width:680px;font-weight:800;font-size:60px;line-height:1.06;letter-spacing:-1.2px;">{HEAD1}<br><span style="color:{RED};">{HEAD2}</span></div>
<div class="abs" style="left:1190px;top:440px;width:640px;display:flex;flex-direction:column;gap:20px;">
  {lbl('Unit', CAR, 32)}{lbl('Lokasi', LOC, 32)}
</div>
<div class="abs" style="left:1112px;top:720px;width:808px;height:360px;background:{INK};color:#fff;padding:52px 0 0 78px;">
  <div style="font-weight:600;font-size:16px;letter-spacing:4px;text-transform:uppercase;color:#aaa;">Hubungi kami · WhatsApp</div>
  <div style="margin-top:16px;">{wa(58,64)}</div>
  <div style="margin-top:32px;display:flex;flex-direction:column;gap:12px;font-weight:500;font-size:22px;color:#e0e0e0;">
    {soc('IG', IGH, GREEN)}{soc('FB', FBN, GREEN)}{soc('WEB', WEBS, GREEN)}</div>
</div>
""")


BARU = {
    '20-profesional': (d20, 1080, 1350),
    '21-elegan': (d21, 1080, 1350),
    '22-sederhana': (d22, 1080, 1350),
    '23-kartu-menumpuk': (d23, 1080, 1350),
    '24-belah-dua': (d24, 1080, 1350),
    '25-foto-bulat': (d25, 1080, 1350),
    '26-sinema': (d26, 1080, 1350),
    '27-unit-judul': (d27, 1080, 1350),
    '28-duotone': (d28, 1080, 1350),
    '29-peta-lokasi': (d29, 1080, 1350),
    '30-sampul-majalah': (d30, 1080, 1350),
    '31-rel-vertikal': (d31, 1080, 1350),
    '32-map-berkas': (d32, 1080, 1350),
    '33-kutipan': (d33, 1080, 1350),
    '34-story-elegan': (d34, 1080, 1920),
    '35-story-sederhana': (d35, 1080, 1920),
    '36-story-profesional': (d36, 1080, 1920),
    '37-lanskap-profesional': (d37, 1920, 1080),
}
