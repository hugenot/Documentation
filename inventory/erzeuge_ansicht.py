#!/usr/bin/env python3
# =============================================================================
# erzeuge_ansicht.py – erzeugt aus den Tabellen in daten/ die Markdown-Ansicht
# in ansicht/ (Rack-Ansicht, Raumplan, Systeme, Datenbanken, Data Guard).
#
# Läuft automatisch per GitHub Actions (.github/workflows/ansicht.yml) nach jeder
# Änderung in daten/, kann aber auch lokal gestartet werden:
#     python3 erzeuge_ansicht.py
# Benötigt nur Python 3 (keine Zusatzpakete). Die Dateien in ansicht/ werden
# bei jedem Lauf komplett neu geschrieben – nicht von Hand bearbeiten.
# =============================================================================
import os, re, shutil, sys
from collections import OrderedDict

WURZEL = os.path.dirname(os.path.abspath(__file__))
DATEN = os.path.join(WURZEL, 'daten')
ZIEL = os.path.join(WURZEL, 'ansicht')

SCHLUESSEL = {'racks': 'Rack', 'sys': 'System', 'comps': 'Hostname', 'clus': 'Cluster', 'dbs': 'DB Unique Name'}
ROLLE = {'DB Server': 'c', 'ODA Node': 'c', 'KVM Guest': 'v', 'Storage Cell': 's', 'Storage Shelf': 's',
         'ZFS Controller': 's', 'Disk Shelf': 's', 'RoCE Switch': 'n', 'InfiniBand Switch': 'n', 'Mgmt Switch': 'n',
         'ToR Switch': 'n', 'Switch': 'n', 'PDU': 'p'}
KURZ = {'DB Server': 'DB', 'ODA Node': 'ODA', 'Storage Cell': 'Cell', 'Storage Shelf': 'Shelf', 'ZFS Controller': 'ZFS',
        'Disk Shelf': 'Shelf', 'RoCE Switch': 'RoCE', 'InfiniBand Switch': 'IB', 'Mgmt Switch': 'Mgmt',
        'ToR Switch': 'ToR', 'Switch': 'SW', 'PDU': 'PDU'}

# ------------------------------------------------------------ Namensregel -----
# Der Hostname enthält den Standort: 2 Buchstaben Firma, 1 Ziffer Serverraum, 1 Ziffer Rack.
#   fi12c01  = Firma FI, Serverraum 1, Rack 2  →  Rack „fi12“ in „Serverraum 1“
# Daraus werden Rack, Serverraum, Reihe (= Firma) und Position (= Rack-Nummer) gesetzt,
# außerdem Typ und KVM-Host, soweit sie in den Tabellen fehlen. Einträge in den
# manuellen Dateien haben immer Vorrang (Ausnahmen von der Regel).
NAMENSREGEL = re.compile(r'^([a-z]{2})(\d)(\d)(.*)$', re.I)
SERVERRAUM_NAME = 'Serverraum {raum}'
TYP_REGELN = [                      # auf den Rest des Namens nach den ersten 4 Zeichen; erste Regel gewinnt
    (r'n\d+v\d+', 'KVM Guest'),     # fi11n01v01
    (r'n\d+$', 'DB Server'),         # fi28n01
    (r'c\d+$', 'Storage Cell'),      # fi12c01
    (r'sw-roce', 'RoCE Switch'),      # fi21sw-rocea01
    (r'sw-ib', 'InfiniBand Switch'),  # fi12sw-ibb1
    (r'sw-adm', 'Mgmt Switch'),       # fi12sw-adm01
    (r'sw-tor', 'ToR Switch'),        # fi22sw-tor01
    (r'sw', 'Switch'),
    (r'(zfs-?)?shelf', 'Disk Shelf'),
    (r'zfs', 'ZFS Controller'),
    (r'pdu', 'PDU'),
]
VM_HOST = re.compile(r'^(.+n\d+)v\d+$', re.I)   # fi11n01v01 läuft auf fi11n01

def standort(name):
    m = NAMENSREGEL.match((name or '').strip())
    if not m: return None
    return {'firma': m.group(1).lower(), 'raum': int(m.group(2)), 'rack': int(m.group(3)),
            'rackname': (m.group(1) + m.group(2) + m.group(3)).lower(), 'rest': m.group(4)}

def ergaenzen(D):
    """Fehlende Angaben aus der Namensregel ableiten (manuelle Werte bleiben unverändert)."""
    for c in D['comps']:
        st = standort(c.get('Hostname'))
        if not st: continue
        if leer(c.get('Typ')):
            for rx, typ in TYP_REGELN:
                if re.match(rx, st['rest'], re.I): c['Typ'] = typ; break
        if c.get('Typ') == 'KVM Guest' and leer(c.get('Host')):
            m = VM_HOST.match(c['Hostname'])
            if m: c['Host'] = m.group(1)
        if c.get('Typ') != 'KVM Guest' and leer(c.get('Rack')):
            c['Rack'] = st['rackname']
    # Cluster-Knoten ohne eigene Zeile (z. B. VMs, für die es keine Komponentenliste gibt)
    # als Komponenten anlegen; Typ und Host folgen dann aus dem Namen
    bekannt = {c['Hostname'].upper() for c in D['comps']}
    for cl in D['clus']:
        for k in liste(cl.get('Knoten')):
            if k.upper() in bekannt: continue
            c = {'Hostname': k, 'System': cl.get('System', '')}
            st = standort(k)
            if st:
                for rx, typ in TYP_REGELN:
                    if re.match(rx, st['rest'], re.I): c['Typ'] = typ; break
                m = VM_HOST.match(k)
                if c.get('Typ') == 'KVM Guest' and m: c['Host'] = m.group(1)
            D['comps'].append(c); bekannt.add(k.upper())
    racks = {r['Rack'].lower(): r for r in D['racks']}
    for c in D['comps']:
        r = c.get('Rack') or ''
        if leer(r): continue
        if r.lower() not in racks:
            racks[r.lower()] = {'Rack': r}; D['racks'].append(racks[r.lower()])
        c['Rack'] = racks[r.lower()]['Rack']          # einheitliche Schreibweise
    for r in D['racks']:
        st = standort(r['Rack'])
        if st and not st['rest']:
            if leer(r.get('Serverraum')): r['Serverraum'] = SERVERRAUM_NAME.format(raum=st['raum'])
            if leer(r.get('Reihe')): r['Reihe'] = st['firma'].upper()
            if leer(r.get('Position')): r['Position'] = str(st['rack'])
        if leer(r.get('Höhe (HE)')): r['Höhe (HE)'] = '42'
        if leer(r.get('Beschreibung')):
            s = sorted({c.get('System') for c in D['comps'] if c.get('Rack') == r['Rack'] and not leer(c.get('System'))})
            r['Beschreibung'] = ', '.join(s)
    D['racks'].sort(key=lambda r: (g(r, 'Serverraum'), g(r, 'Reihe'), int(zahl(g(r, 'Position'))), r['Rack']))
ZURUECK = '[↑ Zurück zur Rack-Ansicht]({pfad}README.md#rack-ansicht)'


# ------------------------------------------------------------------ Einlesen --
def zellen(z):
    """Markdown-Tabellenzeile in Zellen zerlegen (\\| = Pipe im Text)."""
    z = z.strip()
    if z.startswith('|'): z = z[1:]
    if z.endswith('|') and not z.endswith('\\|'): z = z[:-1]
    out, cur, i = [], '', 0
    while i < len(z):
        if z[i] == '\\' and i + 1 < len(z) and z[i + 1] == '|': cur += '|'; i += 2; continue
        if z[i] == '|': out.append(cur.strip()); cur = ''; i += 1; continue
        cur += z[i]; i += 1
    out.append(cur.strip())
    return out

def tabellen(text):
    tabs, cur = [], None
    for zeile in text.splitlines():
        l = zeile.strip()
        if l.startswith('|'):
            z = zellen(l)
            if z and all(re.fullmatch(r':?-{3,}:?', x) for x in z): continue
            if cur is None: cur = {'kopf': z, 'zeilen': []}; tabs.append(cur)
            else: cur['zeilen'].append(z)
        else:
            cur = None
    return tabs

def art(kopf):
    h = set(kopf)
    if 'Hostname' in h: return 'comps'
    if 'DB Unique Name' in h: return 'dbs'
    if {'Cluster', 'Knoten'} <= h: return 'clus'
    if 'Rack' in h: return 'racks'
    if 'System' in h: return 'sys'
    return None

def ist_manuell(rel):
    n = os.path.basename(rel).lower()
    return n.startswith('manuell') or '/manuell/' in rel.replace(os.sep, '/')

def laden():
    """Alle .md-Dateien unter daten/ lesen (auch Unterordner). Tabellen werden an den
    Spaltenüberschriften erkannt und über ihren Schlüssel zusammengeführt; der Dateiname
    spielt keine Rolle. Manuelle Dateien (manuell_*.md) werden zuletzt gelesen, ihre
    Werte haben daher Vorrang."""
    D = {k: OrderedDict() for k in SCHLUESSEL}
    hinweise, dateien = [], []
    for wurzel, _, namen in os.walk(DATEN):
        for n in namen:
            # Beschreibungen (README, LIESMICH) sind keine Daten, auch wenn sie Beispieltabellen enthalten
            if n.lower().endswith('.md') and not re.match(r'(readme|liesmich)', n, re.I):
                dateien.append(os.path.relpath(os.path.join(wurzel, n), WURZEL).replace(os.sep, '/'))
    dateien.sort(key=lambda r: (ist_manuell(r), r.lower()))
    for rel in dateien:
        erkannt = 0
        for t in tabellen(open(os.path.join(WURZEL, rel), encoding='utf-8').read()):
            k = art(t['kopf'])
            if not k: continue
            erkannt += 1
            key = SCHLUESSEL[k]
            for z in t['zeilen']:
                v = {h: (z[i] if i < len(z) else '') for i, h in enumerate(t['kopf'])}
                if leer(v.get(key)): continue
                if not re.fullmatch(r'[\w.\-]+', v[key].strip()):
                    # Schlüssel mit Leer- oder Sonderzeichen (z. B. „`fi12` (2. Rack …)“) sind keine Gerätenamen
                    hinweise.append(f'Zeile „{v[key][:40]}“ in `{rel}` übersprungen (ungültiger {key})'); continue
                o = D[k].setdefault(v[key].upper(), {})
                for h, w in v.items():
                    if w or h not in o: o[h] = w
        if not erkannt: hinweise.append(f'keine erkannte Tabelle in `{rel}`')
    # Reihenfolge der Systeme: optional daten/systeme.txt, sonst alphabetisch
    systeme = []
    pfad = os.path.join(DATEN, 'systeme.txt')
    if os.path.exists(pfad):
        systeme = [z.split('#')[0].strip() for z in open(pfad, encoding='utf-8') if z.split('#')[0].strip()]
    return {k: list(v.values()) for k, v in D.items()}, systeme, hinweise, dateien


# ------------------------------------------------------------------ Helfer ----
def leer(v): return not v or v.strip() in ('', '-', '–', '—')
def g(o, k): return (o or {}).get(k, '') or ''
def rolle(c): return ROLLE.get(g(c, 'Typ'), 'n')
def he(s):
    m = re.fullmatch(r'\s*(\d+)\s*(?:[-–]\s*(\d+))?\s*', s or '')
    if not m: return None
    a, b = int(m.group(1)), int(m.group(2) or m.group(1))
    return (min(a, b), max(a, b))
def he_txt(r): return '' if not r else (str(r[0]) if r[0] == r[1] else f'{r[0]}–{r[1]}')
def zahl(s):
    m = re.search(r'\d+(?:[.,]\d+)?', (s or '').replace(' ', ''))
    return float(m.group(0).replace(',', '.')) if m else 0.0
def gb(s): return zahl(s) * 1024 if 'TB' in (s or '').upper() else zahl(s)
def tb(s): return zahl(s) / 1024 if 'GB' in (s or '').upper() else zahl(s)
def kerne(s):
    m = re.search(r'(\d+)\s*(Kerne|Cores)', s or '', re.I)
    return int(m.group(1)) if m else 0
def de(x, n=1):
    s = f'{x:,.{n}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s[:-2] if n == 1 and s.endswith(',0') else s
def liste(s): return [x.strip() for x in re.split(r'[,;]', s or '') if x.strip()]
def dateiname(s): return re.sub(r'[^\w.-]', '_', s)
def anker(s): return re.sub(r'[^a-z0-9_-]', '-', s.lower())
def zelle(s): return (s or '').replace('|', '\\|').replace('\n', ' ')
def env(d):
    u = g(d, 'Umgebung').upper()
    return 'PROD' if u.startswith('PROD') else ('TEST' if u.startswith('TEST') else ('DEV' if u else ''))
def mm(s):
    """Text für Mermaid-Beschriftungen entschärfen."""
    return re.sub(r'[<>"`]', '', s or '').replace('#', '')

def tabelle(kopf, zeilen, rechts=()):
    if not zeilen: return ''
    o = '| ' + ' | '.join(kopf) + ' |\n|' + ''.join(' ---: |' if k in rechts else ' --- |' for k in kopf) + '\n'
    for z in zeilen: o += '| ' + ' | '.join(zelle(x) for x in z) + ' |\n'
    return o + '\n'

def tabelle_aus(objekte, spalten, erste=None):
    """Tabelle nur mit Spalten, die mindestens einen Wert haben."""
    sp = [s for s in spalten if any(not leer(g(o, s)) for o in objekte)]
    zeilen = []
    for o in objekte:
        z = [g(o, s) for s in sp]
        if erste: z[0] = erste(o)
        zeilen.append(z)
    return tabelle(sp, zeilen)


# ------------------------------------------------------------- Auswertung ---
class Modell:
    def __init__(self, D):
        self.D = D
        self.comp = {c['Hostname']: c for c in D['comps']}
        self.rack = {r['Rack']: r for r in D['racks']}
        self.sys = {s['System']: s for s in D['sys']}
        self.clus = {c['Cluster']: c for c in D['clus']}
    def phys(self, c):
        return self.comp.get(g(c, 'Host'), c) if c and not leer(g(c, 'Host')) else c
    def knoten(self, cl): return [self.comp[h] for h in liste(g(cl, 'Knoten')) if h in self.comp]
    def dbs(self, cl): return [d for d in self.D['dbs'] if g(d, 'Cluster') == g(cl, 'Cluster')]
    def system_von_db(self, d):
        cl = self.clus.get(g(d, 'Cluster'))
        return g(cl, 'System') if cl else ''
    def im_rack(self, r): return [c for c in self.D['comps'] if g(c, 'Rack').lower() == r.lower()]
    def systeme(self, liste_txt):
        namen = [s for s in liste_txt]
        rest = sorted({g(c, 'System') for c in self.D['comps'] + self.D['sys'] + self.D['clus'] if g(c, 'System')} - set(namen))
        return namen + rest
    def sys_link(self, s, pfad=''): return f'[{s}]({pfad}systeme/{dateiname(s)}.md)' if s else ''
    def host_link(self, c, pfad=''):
        h = g(c, 'Hostname'); s = g(c, 'System')
        return f'[{h}]({pfad}systeme/{dateiname(s)}.md#{anker(h)})' if s else h



# ---------------------------------------------------------- Rack als SVG ------
# Farben je Gerätetyp (Füllung, Schrift)
FARBE = OrderedDict([
    ('DB-Server / ODA-Knoten', ('#1f4e79', '#ffffff')),
    ('Storage Cell',           ('#2e7d32', '#ffffff')),
    ('ZFS Controller',         ('#6a1b9a', '#ffffff')),
    ('Disk / Storage Shelf',   ('#b39ddb', '#1b1b1b')),
    ('RoCE / InfiniBand Switch', ('#e65100', '#ffffff')),
    ('Mgmt Switch',            ('#f9a825', '#1b1b1b')),
    ('ToR / sonstige Switches', ('#00838f', '#ffffff')),
    ('PDU',                    ('#9e9e9e', '#1b1b1b')),
    ('Sonstiges',              ('#607d8b', '#ffffff')),
])
def farbe(c):
    t = g(c, 'Typ')
    if t in ('DB Server', 'ODA Node'): return FARBE['DB-Server / ODA-Knoten']
    if t == 'Storage Cell': return FARBE['Storage Cell']
    if t == 'ZFS Controller': return FARBE['ZFS Controller']
    if t in ('Disk Shelf', 'Storage Shelf'): return FARBE['Disk / Storage Shelf']
    if t in ('RoCE Switch', 'InfiniBand Switch'): return FARBE['RoCE / InfiniBand Switch']
    if t == 'Mgmt Switch': return FARBE['Mgmt Switch']
    if t in ('ToR Switch', 'Switch'): return FARBE['ToR / sonstige Switches']
    if t == 'PDU': return FARBE['PDU']
    return FARBE['Sonstiges']

def xml(s): return (s or '').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

SCHRIFT = "font-family='Segoe UI, Helvetica, Arial, sans-serif'"

def rack_svg(M, r, uh=11, breite=150):
    """Frontansicht eines Racks als eigenständiges SVG (eigener Hintergrund, auch im Dark Mode lesbar)."""
    hoehe = int(zahl(g(r, 'Höhe (HE)')) or 42)
    kopf, x0, rand = 40, 22, 6
    rw = breite - x0 - rand
    H = kopf + hoehe * uh + 14
    teile = M.im_rack(r['Rack'])
    pdus = [c for c in teile if rolle(c) == 'p' or (he(g(c, 'HE')) or (1,))[0] == 0]
    pw = 5 if pdus else 0
    xi, wi = x0 + (pw + 3 if pdus else 2), rw - 2 * ((pw + 3) if pdus else 2)
    belegt = sum(x[1] - x[0] + 1 for x in (he(g(c, 'HE')) for c in teile) if x and x[0] >= 1)
    o = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{breite}' height='{H}' viewBox='0 0 {breite} {H}' {SCHRIFT}>",
         f"<rect width='{breite}' height='{H}' rx='6' fill='#ffffff'/>",
         f"<text x='{x0}' y='15' font-size='12' font-weight='700' fill='#1b1b1b'>{xml(r['Rack'])}</text>",
         f"<text x='{x0}' y='27' font-size='8.5' fill='#555'>{xml(g(r, 'Beschreibung'))[:28]}</text>",
         f"<text x='{x0}' y='36' font-size='8' fill='#888'>{belegt}/{hoehe} HE belegt</text>",
         f"<rect x='{x0}' y='{kopf}' width='{rw}' height='{hoehe * uh}' rx='2' fill='#f3f4f6' stroke='#4a4a4a' stroke-width='1.2'/>"]
    for u in range(1, hoehe + 1):
        y = kopf + (hoehe - u) * uh
        o.append(f"<line x1='{x0 + 1}' x2='{x0 + rw - 1}' y1='{y + uh}' y2='{y + uh}' stroke='#e1e3e6' stroke-width='0.6'/>")
        if u == 1 or u % 5 == 0:
            o.append(f"<text x='{x0 - 4}' y='{y + uh - 2.5}' font-size='7.5' text-anchor='end' fill='#888'>{u}</text>")
    for i, c in enumerate(pdus[:2]):
        x = x0 + rw - pw - 1.5 if i % 2 else x0 + 1.5
        o.append(f"<rect x='{x}' y='{kopf + 2}' width='{pw}' height='{hoehe * uh - 4}' rx='1' fill='{FARBE['PDU'][0]}'><title>{xml(g(c, 'Hostname'))}</title></rect>")
    for c in teile:
        x = he(g(c, 'HE'))
        if not x or x[0] < 1: continue
        y = kopf + (hoehe - x[1]) * uh; hh = (x[1] - x[0] + 1) * uh
        f, t = farbe(c)
        o.append(f"<rect x='{xi}' y='{y + 0.8}' width='{wi}' height='{hh - 1.6}' rx='1.5' fill='{f}'><title>{xml(g(c, 'Hostname'))} – {xml(g(c, 'Typ'))}, HE {he_txt(x)}</title></rect>")
        o.append(f"<text x='{xi + 4}' y='{y + hh / 2 + 3}' font-size='8.5' fill='{t}'>{xml(g(c, 'Hostname'))[:22]}</text>")
    ohne = [c for c in teile if rolle(c) != 'p' and not he(g(c, 'HE'))]
    fuss = ([f"ohne HE: {len(ohne)}"] if ohne else []) + ([f"PDU: {', '.join(g(c, 'Hostname') for c in pdus)}"] if pdus else [])
    if fuss:
        o.append(f"<text x='{x0}' y='{H - 4}' font-size='7.5' fill='{'#c62828' if ohne else '#888'}'>{xml(' · '.join(fuss))[:44]}</text>")
    o.append('</svg>')
    return '\n'.join(o) + '\n'

def legende_svg():
    w, o, x = 860, [], 8
    for name, (f, _) in FARBE.items():
        if name == 'Sonstiges': continue
        o.append(f"<rect x='{x}' y='6' width='12' height='12' rx='2' fill='{f}'/><text x='{x + 17}' y='16' font-size='11' fill='#1b1b1b'>{xml(name)}</text>")
        x += 20 + int(len(name) * 6.2) + 14
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{x}' height='24' viewBox='0 0 {x} 24' {SCHRIFT}>"
            f"<rect width='{x}' height='24' rx='4' fill='#ffffff'/>" + ''.join(o) + '</svg>\n')

def rack_bilder(racks, pfad=''):
    """Racks eines Raums nebeneinander; jede Zelle ist ein eigenes Rack mit Abstand, Klick öffnet die Rack-Seite."""
    # Bilder in Originalgröße nebeneinander (bei Platzmangel Umbruch in die nächste Zeile)
    bilder = '&nbsp;&nbsp;&nbsp;'.join(f"<a href='{pfad}racks/{dateiname(r['Rack'])}.md'><img src='{pfad}bilder/{dateiname(r['Rack'])}.svg' width='150' alt='Rack {xml(r['Rack'])}'></a>" for r in racks)
    return f'<p>{bilder}</p>\n\n'

# ------------------------------------------------------------ Übersicht -------
def rack_spalte(M, r):
    belegt = {}
    for c in M.im_rack(r['Rack']):
        x = he(g(c, 'HE'))
        if not x or x[0] < 1: continue
        for u in range(x[0], x[1] + 1): belegt[u] = (c, u == x[1])
    return belegt

def rack_ansicht(M, racks, pfad=''):
    """Racks eines Raums nebeneinander, eine Zeile je Höheneinheit; leere Bereiche zusammengefasst."""
    hoehe = max([int(zahl(g(r, 'Höhe (HE)')) or 42) for r in racks] + [42])
    spalten = [rack_spalte(M, r) for r in racks]
    kopf = ['HE'] + [f"[{r['Rack']}]({pfad}racks/{dateiname(r['Rack'])}.md)<br>{zelle(g(r, 'Beschreibung'))}" for r in racks]
    zeilen, frei_von = [], None
    def frei_ende(bis):
        nonlocal frei_von
        if frei_von is None: return
        zeilen.append([f'{bis}–{frei_von}' if frei_von != bis else str(bis)] + ['·'] * len(racks))
        frei_von = None
    for u in range(hoehe, 0, -1):
        if all(u not in s for s in spalten):
            if frei_von is None: frei_von = u
            continue
        frei_ende(u + 1)
        z = [f'**{u}**']
        for s in spalten:
            if u not in s: z.append(''); continue
            c, oben = s[u]
            z.append(f"{M.host_link(c, pfad)}<sub> {KURZ.get(g(c, 'Typ'), g(c, 'Typ'))}</sub>" if oben else '┃')
        zeilen.append(z)
    frei_ende(1)
    pdus = [', '.join(g(c, 'Hostname') for c in M.im_rack(r['Rack']) if rolle(c) == 'p') for r in racks]
    if any(pdus): zeilen.append(['0'] + [p + ('<sub> PDU</sub>' if p else '') for p in pdus])
    o = '| ' + ' | '.join(kopf) + ' |\n| ---: |' + ' :---: |' * len(racks) + '\n'
    for z in zeilen: o += '| ' + ' | '.join(z) + ' |\n'
    return o + '\n'

def raumplan(M, raum, racks):
    reihen = sorted({g(r, 'Reihe').upper() for r in racks if g(r, 'Reihe')})
    if reihen and all(len(x) == 1 and x.isalpha() for x in reihen):
        reihen = [chr(c) for c in range(ord('A'), ord(max(reihen + ['C'])) + 1)]
    n = max([int(zahl(g(r, 'Position'))) for r in racks] + [8])
    kopf = ['Reihe'] + [str(p) for p in range(1, n + 1)]
    zeilen = []
    for i, re_ in enumerate(reihen):
        z = [f'**{re_}**']
        for p in range(1, n + 1):
            r = next((r for r in racks if g(r, 'Reihe').upper() == re_ and int(zahl(g(r, 'Position'))) == p), None)
            z.append(f"[**{r['Rack']}**](racks/{dateiname(r['Rack'])}.md)<br>{zelle(g(r, 'Beschreibung'))}" if r else '·')
        zeilen.append(z)
        if i < len(reihen) - 1:
            zeilen.append([''] + [('<sub>' + ('Warmgang' if i % 2 else 'Kaltgang') + '</sub>') if p == 1 else '' for p in range(1, n + 1)])
    o = '| ' + ' | '.join(kopf) + ' |\n|' + ' :---: |' * len(kopf) + '\n'
    for z in zeilen: o += '| ' + ' | '.join(z) + ' |\n'
    return o + '\n'

def data_guard(M):
    gruppen = OrderedDict()
    for d in M.D['dbs']:
        gruppen.setdefault(g(d, 'DB Name') or g(d, 'DB Unique Name'), []).append(d)
    paare = []
    for name, ds in gruppen.items():
        prim = [d for d in ds if 'standby' not in (g(d, 'Rolle') + g(d, 'Data Guard')).lower()]
        stb = [d for d in ds if 'standby' in (g(d, 'Rolle') + g(d, 'Data Guard')).lower()]
        for p in prim:
            for s in stb: paare.append((p, s))
    if not paare: return ''
    o = '```mermaid\nflowchart LR\n'
    ids = {}
    def node(d):
        u = g(d, 'DB Unique Name')
        if u not in ids:
            ids[u] = f'D{len(ids) + 1}'
            o_ = f'  {ids[u]}[("{mm(u)}<br/>{mm(M.system_von_db(d))} · {mm(g(d, "Cluster"))}")]\n'
            return o_
        return ''
    for p, s in paare:
        o += node(p) + node(s)
        o += f'  {ids[g(p, "DB Unique Name")]} == Redo ==> {ids[g(s, "DB Unique Name")]}\n'
    return o + '```\n\n'

def kennzahlen(M):
    c = [x for x in M.D['comps'] if rolle(x) == 'c']
    v = [x for x in M.D['comps'] if rolle(x) == 'v']
    prod = sum(1 for d in M.D['dbs'] if env(d) == 'PROD')
    kopf = ['Systeme', 'DB-Server', 'CPU-Kerne', 'RAM', 'VMs', 'Datenbanken', 'davon PROD', 'Daten']
    werte = [len(M.D['sys']), len(c), de(sum(kerne(g(x, 'CPU')) for x in c), 0), de(sum(gb(g(x, 'RAM')) for x in c) / 1024) + ' TB',
             len(v), len(M.D['dbs']), prod, de(sum(tb(g(d, 'Größe')) for d in M.D['dbs'])) + ' TB']
    return tabelle(kopf, [[str(w) for w in werte]], rechts=kopf)

def uebersicht(M, namen, fehlt):
    o = '# Infrastrukturkarte EXA und ODA\n\n'
    o += '> Automatisch erzeugt aus `daten/` (GitHub Actions). Nicht von Hand bearbeiten: Änderungen gehören in die Dateien unter `daten/`.\n\n'
    if fehlt: o += '> **Hinweise:** ' + '; '.join(fehlt) + '\n\n'
    o += kennzahlen(M)
    o += '[Rack-Ansicht](#rack-ansicht) · [Raumplan](#raumplan) · [Systeme](#systeme) · [Datenbanken](#datenbanken) · [Data Guard](#data-guard)\n\n'
    o += '## Rack-Ansicht\n\nFrontansicht aller Racks je Serverraum. Klick auf ein Rack öffnet seine Seite mit allen Geräten und Links.\n\n![Legende](bilder/legende.svg)\n\n'
    raeume = OrderedDict()
    for r in M.D['racks']: raeume.setdefault(g(r, 'Serverraum') or 'Ohne Serverraum', []).append(r)
    for raum, rs in raeume.items():
        o += f'### {raum}\n\n' + rack_bilder(rs)
        o += '<details><summary>Als Tabelle (eine Zeile je HE, mit Links zu den Geräten)</summary>\n\n' + rack_ansicht(M, rs) + '</details>\n\n'
    o += '## Raumplan\n\n'
    for raum, rs in raeume.items():
        o += f'### Grundriss {raum}\n\n' + raumplan(M, raum, rs)
    o += ZURUECK.format(pfad='') + '\n\n## Systeme\n\n'
    z = []
    for s in namen:
        cs = [c for c in M.D['comps'] if g(c, 'System') == s]
        racks = sorted({g(c, 'Rack') for c in cs if not leer(g(c, 'Rack'))})
        cl = [c for c in M.D['clus'] if g(c, 'System') == s]
        dbs = [d for c in cl for d in M.dbs(c)]
        z.append([M.sys_link(s), g(M.sys.get(s), 'Modell'), g(M.sys.get(s), 'Rolle'),
                  ', '.join(f'[{r}](racks/{dateiname(r)}.md)' for r in racks),
                  str(sum(1 for c in cs if rolle(c) == 'c')), str(sum(1 for c in cs if g(c, 'Typ') == 'Storage Cell')),
                  str(sum(1 for c in cs if rolle(c) == 'v')), str(len(cl)), str(len(dbs))])
    o += tabelle(['System', 'Modell', 'Rolle', 'Racks', 'DB-Server', 'Cells', 'VMs', 'Cluster', 'Datenbanken'], z, rechts=('DB-Server', 'Cells', 'VMs', 'Cluster', 'Datenbanken'))
    o += ZURUECK.format(pfad='') + '\n\n## Datenbanken\n\n'
    z = []
    for d in sorted(M.D['dbs'], key=lambda d: (env(d) != 'PROD', g(d, 'DB Name'), g(d, 'DB Unique Name'))):
        s = M.system_von_db(d)
        z.append([f"[{g(d, 'DB Unique Name')}](systeme/{dateiname(s)}.md#db-{anker(g(d, 'DB Unique Name'))})" if s else g(d, 'DB Unique Name'),
                  g(d, 'Typ'), g(d, 'Version'), g(d, 'Rolle'), g(d, 'Umgebung'), M.sys_link(s), g(d, 'Cluster'), g(d, 'Größe'), g(d, 'Data Guard')])
    o += tabelle(['DB Unique Name', 'Typ', 'Version', 'Rolle', 'Umgebung', 'System', 'Cluster', 'Größe', 'Data Guard'], z, rechts=('Größe',))
    o += ZURUECK.format(pfad='') + '\n\n## Data Guard\n\n' + (data_guard(M) or 'Keine Primary/Standby-Paare gefunden.\n\n')
    return o


# ----------------------------------------------------------- Systemseite ------
def topologie(M, s):
    cs = [c for c in M.D['comps'] if g(c, 'System') == s]
    cl = [c for c in M.D['clus'] if g(c, 'System') == s]
    if not cs and not cl: return ''
    o = '```mermaid\nflowchart TB\n'
    roce = any(g(c, 'Typ') in ('RoCE Switch', 'InfiniBand Switch') for c in cs)
    netz = 'RoCE 100 Gb/s' if any(g(c, 'Typ') == 'RoCE Switch' for c in cs) else 'InfiniBand'
    in_cl = {h for c in cl for h in liste(g(c, 'Knoten'))}
    vms = [c for c in cs if rolle(c) == 'v']
    host_id = {}
    for i, c in enumerate(cl, 1):
        o += f'  subgraph C{i}["{mm(g(c, "Cluster"))} · GI {mm(g(c, "Grid Infrastructure"))}"]\n    direction LR\n'
        for j, n in enumerate(M.knoten(c), 1):
            zus = f"auf {g(n, 'Host')}" if not leer(g(n, 'Host')) else (g(n, 'Client IP') or g(n, 'Typ'))
            o += f'    C{i}N{j}["{mm(g(n, "Hostname"))}<br/>{mm(zus)}"]\n'
            host_id[g(n, 'Hostname')] = f'C{i}N{j}'
        o += '  end\n'
        for k, d in enumerate(M.dbs(c), 1):
            o += f'  C{i} --> C{i}D{k}[("{mm(g(d, "DB Unique Name"))}<br/>{mm(g(d, "Version"))} · {mm(g(d, "Typ"))}<br/>{mm(g(d, "Rolle"))}")]\n'
    hosts = [c for c in cs if rolle(c) == 'c' and g(c, 'Hostname') not in in_cl]
    if hosts:
        o += f'  subgraph H["{"KVM-Hosts" if vms else "Weitere Server"}"]\n    direction LR\n'
        for j, c in enumerate(hosts, 1):
            o += f'    H{j}["{mm(g(c, "Hostname"))}<br/>{mm(g(c, "Typ"))}"]\n'
            host_id['phys:' + g(c, 'Hostname')] = f'H{j}'
        o += '  end\n'
        for v in vms:
            a, b = host_id.get(g(v, 'Hostname')), host_id.get('phys:' + g(v, 'Host'))
            if a and b: o += f'  {a} -.- {b}\n'
    # Storage nach Modell gruppiert
    sto = OrderedDict()
    for c in cs:
        if rolle(c) == 's': sto.setdefault((g(c, 'Typ'), g(c, 'Modell')), []).append(c)
    # virtualisiert: nur die KVM-Hosts hängen am RoCE-Netz, die VMs am jeweiligen Host
    oben = ['H'] if (vms and hosts) else ['C%d' % i for i in range(1, len(cl) + 1)] + (['H'] if hosts else [])
    if roce: o += '  NET{{"' + netz + '"}}\n' + ''.join(f'  {x} --- NET\n' for x in oben)
    for k, ((typ, mod), lst) in enumerate(sto.items(), 1):
        o += f'  S{k}["{len(lst)}× {mm(typ)}<br/>{mm(mod)}"]\n'
        if typ in ('ZFS Controller', 'Disk Shelf'):
            if typ == 'ZFS Controller': o += ''.join(f'  {x} -. Backup .-> S{k}\n' for x in oben[:1])
        elif roce: o += f'  NET --- S{k}\n'
        else: o += ''.join(f'  {x} -- SAS --- S{k}\n' for x in oben[:1])
    zfs = [k for k, ((t, _), _) in enumerate(sto.items(), 1) if t == 'ZFS Controller']
    for k, ((t, _), _) in enumerate(sto.items(), 1):
        if t == 'Disk Shelf' and zfs: o += f'  S{zfs[0]} --- S{k}\n'
    return o + '```\n\n'

def systemseite(M, s):
    p = '../'
    sy = M.sys.get(s, {})
    cs = [c for c in M.D['comps'] if g(c, 'System') == s]
    cl = [c for c in M.D['clus'] if g(c, 'System') == s]
    racks = sorted({g(M.phys(c), 'Rack') for c in cs if not leer(g(M.phys(c), 'Rack'))})
    # Navigation oben: Rack-Ansicht › Rack(s) dieses Systems › System
    rlinks = ', '.join(f'[{r}]({p}racks/{dateiname(r)}.md)' for r in racks)
    o = f"[Rack-Ansicht]({p}README.md#rack-ansicht) › {rlinks or 'ohne Rack'} › **{s}**\n\n# {s}\n\n"
    zur = f"[↑ Seitenanfang](#{anker(s)}) · [Rack-Ansicht]({p}README.md#rack-ansicht)" + (f" · Rack {rlinks}" if rlinks else '')
    info = [['Modell', g(sy, 'Modell')], ['Software', g(sy, 'Software')], ['Rolle', g(sy, 'Rolle')],
            ['Racks', ', '.join(f'[{r}]({p}racks/{dateiname(r)}.md)' for r in racks)], ['Dokumentation', g(sy, 'Dokumentation')]]
    o += tabelle(['Eigenschaft', 'Wert'], [z for z in info if not leer(z[1])])
    o += '## Topologie\n\n' + topologie(M, s)
    hl = lambda c: f'<a id="{anker(g(c, "Hostname"))}"></a>**{g(c, "Hostname")}**'
    # Rack-Link führt direkt zum Eintrag des Geräts (bzw. seines KVM-Hosts) auf der Rack-Seite
    ort = lambda c: (f"[{g(M.phys(c), 'Rack')}]({p}racks/{dateiname(g(M.phys(c), 'Rack'))}.md#{anker(g(M.phys(c), 'Hostname'))})" if not leer(g(M.phys(c), 'Rack')) else '')
    if cl:
        o += '## Cluster\n\n'
        for c in cl:
            o += f"### {g(c, 'Cluster')}\n\n"
            o += tabelle(['SCAN', 'SCAN IP', 'VIP', 'Grid Infrastructure', 'OS / Image'], [[g(c, 'SCAN'), g(c, 'SCAN IP'), g(c, 'VIP'), g(c, 'Grid Infrastructure'), g(c, 'OS / Image')]])
            ks = M.knoten(c)
            o += tabelle(['Knoten', 'Host', 'Rack', 'HE', 'Client IP', 'CPU', 'RAM'],
                         [[f'[{g(n, "Hostname")}](#{anker(g(n, "Hostname"))})', g(n, 'Host'), ort(n), he_txt(he(g(M.phys(n), 'HE'))), g(n, 'Client IP'), g(n, 'CPU'), g(n, 'RAM')] for n in ks])
            ds = M.dbs(c)
            if ds: o += 'Datenbanken: ' + ', '.join(f"[{g(d, 'DB Unique Name')}](#db-{anker(g(d, 'DB Unique Name'))})" for d in ds) + '\n\n'
        o += zur + '\n\n'
    dbs = [d for c in cl for d in M.dbs(c)]
    if dbs:
        o += '## Datenbanken\n\n'
        o += tabelle_aus(dbs, ['DB Unique Name', 'DB Name', 'Typ', 'Version', 'Rolle', 'Cluster', 'PDB', 'Größe', 'SGA', 'Umgebung', 'Data Guard', 'Backup', 'Verantwortlich', 'Dokumentation'],
                         erste=lambda d: f'<a id="db-{anker(g(d, "DB Unique Name"))}"></a>**{g(d, "DB Unique Name")}**')
        o += zur + '\n\n'
    gruppen = [('Server', lambda c: rolle(c) == 'c', ['Hostname', 'Typ', 'Modell', 'Rack', 'HE', 'ILOM IP', 'Mgmt IP', 'Client IP', 'Backup IP', 'CPU', 'RAM', 'Festplatten', 'Seriennummer', 'Bemerkungen', 'Dokumentation']),
               ('Virtuelle Maschinen (KVM)', lambda c: rolle(c) == 'v', ['Hostname', 'Host', 'Mgmt IP', 'Client IP', 'Backup IP', 'CPU', 'RAM', 'Bemerkungen', 'Dokumentation']),
               ('Storage', lambda c: rolle(c) == 's', ['Hostname', 'Typ', 'Modell', 'Rack', 'HE', 'ILOM IP', 'Mgmt IP', 'CPU', 'RAM', 'Festplatten', 'Seriennummer', 'Bemerkungen', 'Dokumentation']),
               ('Netzwerk und Stromversorgung', lambda c: rolle(c) in 'np', ['Hostname', 'Typ', 'Modell', 'Rack', 'HE', 'Mgmt IP', 'Seriennummer', 'Bemerkungen', 'Dokumentation'])]
    for titel, f, sp in gruppen:
        lst = [c for c in cs if f(c)]
        if not lst: continue
        anz = [dict(c, Rack=ort(c)) if rolle(c) != 'v' else dict(c, Host=(f"[{g(c, 'Host')}](#{anker(g(c, 'Host'))}) ({ort(c)})" if not leer(g(c, 'Host')) else '')) for c in lst]
        o += f'## {titel}\n\n' + tabelle_aus(anz, sp, erste=hl)
        if titel == 'Server' and any(rolle(c) == 'v' for c in cs):
            vm = {g(c, 'Hostname'): [g(v, 'Hostname') for v in cs if g(v, 'Host') == g(c, 'Hostname')] for c in lst}
            o += ''.join(f"- **{h}**: " + ', '.join(f'[{v}](#{anker(v)})' for v in vs) + '\n' for h, vs in vm.items() if vs) + '\n'
        o += zur + '\n\n'
    return o


# ------------------------------------------------------------- Rackseite ------
def rackseite(M, r):
    p = '../'
    raum = g(r, 'Serverraum')
    systeme = sorted({g(c, 'System') for c in M.im_rack(r['Rack']) if g(c, 'System')})
    o = f"[Rack-Ansicht]({p}README.md#rack-ansicht) › {raum} › **Rack {r['Rack']}**\n\n# Rack {r['Rack']}\n\n"
    if systeme: o += 'Systeme in diesem Rack: ' + ', '.join(M.sys_link(s, p) for s in systeme) + '\n\n'
    zur = f"[↑ Seitenanfang](#rack-{anker(r['Rack'])}) · [Rack-Ansicht]({p}README.md#rack-ansicht)"
    o += tabelle(['Eigenschaft', 'Wert'], [z for z in [['Serverraum', g(r, 'Serverraum')], ['Reihe / Position', f"{g(r, 'Reihe')} / {g(r, 'Position')}"],
                 ['Höhe', g(r, 'Höhe (HE)') + ' HE'], ['Stromversorgung', g(r, 'Stromversorgung')], ['Beschreibung', g(r, 'Beschreibung')],
                 ['Dokumentation', g(r, 'Dokumentation')]] if not leer(z[1])])
    hoehe = int(zahl(g(r, 'Höhe (HE)')) or 42)
    geraete = sorted([(he(g(c, 'HE')), c) for c in M.im_rack(r['Rack']) if he(g(c, 'HE')) and he(g(c, 'HE'))[0] >= 1], key=lambda x: -x[0][1])
    belegt = sum(x[1] - x[0] + 1 for x, _ in geraete)
    o += f'## Frontansicht\n\nBelegt: {belegt} von {hoehe} HE.\n\n'
    o += f"<img src='{p}bilder/{dateiname(r['Rack'])}.svg' width='200' alt='Rack {xml(r['Rack'])}'>\n\n![Legende]({p}bilder/legende.svg)\n\n"
    zeilen, oben = [], hoehe
    for x, c in geraete:
        if x[1] < oben: zeilen.append([f'{x[1] + 1}–{oben}' if x[1] + 1 != oben else str(oben), f'*frei ({oben - x[1]} HE)*', '', '', '', ''])
        vms = [v for v in M.D['comps'] if g(v, 'Host') == g(c, 'Hostname')]
        zus = (' – VMs: ' + ', '.join(g(v, 'Hostname') for v in vms)) if vms else ''
        zeilen.append([he_txt(x), f"<a id=\"{anker(g(c, 'Hostname'))}\"></a>{M.host_link(c, p)}{zus}", g(c, 'Typ'), M.sys_link(g(c, 'System'), p), g(c, 'Modell'), g(c, 'Mgmt IP')])
        oben = x[0] - 1
    if oben >= 1: zeilen.append([f'1–{oben}' if oben > 1 else '1', f'*frei ({oben} HE)*', '', '', '', ''])
    o += tabelle(['HE', 'Gerät', 'Typ', 'System', 'Modell', 'Mgmt IP'], zeilen)
    pdus = [c for c in M.im_rack(r['Rack']) if rolle(c) == 'p' or (he(g(c, 'HE')) or (1,))[0] == 0]
    ohne = [c for c in M.im_rack(r['Rack']) if rolle(c) != 'p' and not he(g(c, 'HE'))]
    if ohne:
        o += '## Im Rack, aber ohne HE-Angabe\n\nLaut Hostname in diesem Rack; die Höheneinheit fehlt noch in `daten/manuell_komponenten.md` (Spalte HE).\n\n'
        o += tabelle(['Gerät', 'Typ', 'System', 'Modell'], [[f"<a id=\"{anker(g(c, 'Hostname'))}\"></a>{M.host_link(c, p)}", g(c, 'Typ'), M.sys_link(g(c, 'System'), p), g(c, 'Modell')] for c in ohne])
    if pdus:
        o += '## Ohne Höheneinheit (PDUs)\n\n' + tabelle(['Gerät', 'Typ', 'Modell', 'Mgmt IP', 'Bemerkungen'],
                                                      [[f"<a id=\"{anker(g(c, 'Hostname'))}\"></a>{M.host_link(c, p)}", g(c, 'Typ'), g(c, 'Modell'), g(c, 'Mgmt IP'), g(c, 'Bemerkungen')] for c in pdus])
    return o + zur + '\n'


# ------------------------------------------------------------------ Start -----
def main():
    D, systeme, fehlt, dateien = laden()
    ergaenzen(D)
    if not D['racks']: fehlt.append('keine Racks gefunden (weder aus Hostnamen nach der Namensregel noch aus `manuell_racks.md`)')
    M = Modell(D)
    namen = M.systeme(systeme)
    if os.path.isdir(ZIEL): shutil.rmtree(ZIEL)
    for d in ('systeme', 'racks', 'bilder'): os.makedirs(os.path.join(ZIEL, d))
    def schreiben(rel, text):
        with open(os.path.join(ZIEL, rel), 'w', encoding='utf-8') as f: f.write(text)
    schreiben('README.md', uebersicht(M, namen, fehlt))
    for s in namen: schreiben(f'systeme/{dateiname(s)}.md', systemseite(M, s))
    for r in D['racks']:
        schreiben(f'racks/{dateiname(r["Rack"])}.md', rackseite(M, r))
        schreiben(f'bilder/{dateiname(r["Rack"])}.svg', rack_svg(M, r))
    schreiben('bilder/legende.svg', legende_svg())
    # Dateiliste für die interaktive Ansicht (index.html kann auf GitHub keine Ordner auflisten)
    schreiben('dateien.txt', ''.join(d + '\n' for d in dateien))
    print(f'Ansicht erzeugt: {len(namen)} Systeme, {len(D["racks"])} Racks, {len(D["dbs"])} Datenbanken.')
    if fehlt:
        print('Hinweise: ' + '; '.join(fehlt), file=sys.stderr)

if __name__ == '__main__':
    main()
