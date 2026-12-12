#!/usr/bin/env python3
"""Genera la web estática multipágina (EN/ES) en ../docs.

Uso: python3 build.py
Datos editables: ROOMS, FLATS, OWNERS, CONTACT, SITE.
"""
import json, os, shutil, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import servicios  # sección Servicios para estudiantes (Cigarrán Abogados)
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'docs')

SITE = {
    'domain': 'https://tinbye.online',      # provisional
    'name': 'Erasmus Leganés',               # provisional
    'updated': '2026-12-08',
    # Mientras las habitaciones sean de muestra y falten los datos legales, no indexar.
    'prelaunch': False,
    # Medición sin cookies (GoatCounter). '' = sin medición. Código del sitio, p. ej. 'tinbye'.
    'goatcounter': 'tinbye',
}
CONTACT = {
    'whatsapp': '34666512389',     # móvil de Rocío (Google Contacts); None = sin botón de WhatsApp
    'whatsapp_label': '+34 666 512 389',
    'phone': '+34913558515',
    'phone_label': '+34 913 558 515',
    'email': 'info@cigarran.com',
    'sample': False,
}
TITULAR = {  # aviso legal y privacidad (LSSI art. 10; RGPD art. 13)
    'name': 'Juan José Cigarrán Magán',
    'nif': '52122431S',
    'address': 'C/ Vallehermoso, 15, principal, 28015 Madrid',
    'email': 'info@cigarran.com',
    'phone': '+34 913 558 515',
}
OWNERS = {'fam': {'en': 'Family-run, let directly by the owners', 'es': 'Gestión familiar, alquiler directo de los propietarios', 'it': 'Gestione familiare, affitto diretto dai proprietari'}}
FLATS = {  # pisos reales (material de Rocío, 07/12/2026). walk/stMin: estimaciones (supuesto, 08/12/2026)
    'RIO': {'en': 'Calle Rioja · Zarzaquemada', 'es': 'Calle Rioja · Zarzaquemada', 'it': 'Calle Rioja · Zarzaquemada', 'walk': 18, 'st': 'Julián Besteiro (MetroSur L12)', 'stMin': 5, 'hue': '#e9b44c',
            'rooms': 5, 'inc': ('Internet included', 'Internet incluido', 'Internet incluso'),
            'extra': ('electricity (about €35) and water (about €5) per person a month', 'luz (unos 35 €) y agua (unos 5 €) por persona y mes', 'luce (circa 35 €) e acqua (circa 5 €) a persona al mese'),
            'common': ('Kitchen-dining room of 22.8 m² with breakfast bar, double kitchen (2 fridges, 2 hobs, 2 microwaves), washing machine and dryer, 2 bathrooms',
                       'Cocina-comedor de 22,8 m² con barra, cocina doble (2 frigoríficos, 2 vitrocerámicas, 2 microondas), lavadora y secadora, 2 baños',
                       'Cucina-sala da pranzo di 22,8 m² con bancone, cucina doppia (2 frigoriferi, 2 piani cottura, 2 microonde), lavatrice e asciugatrice, 2 bagni'),
            'photos': ['r88-comedor', 'r88-cocina', 'r88-bano-1', 'r88-bano-2']},
    'SAG': {'en': 'Calle Sagra · Zarzaquemada', 'es': 'Calle Sagra · Zarzaquemada', 'it': 'Calle Sagra · Zarzaquemada', 'walk': 18, 'st': 'Julián Besteiro (MetroSur L12)', 'stMin': 5, 'hue': '#7fb3d5',
            'rooms': 4, 'inc': ('Water and internet included', 'Agua e internet incluidos', 'Acqua e internet inclusi'),
            'extra': ('electricity (about €35 per person a month)', 'luz (unos 35 € por persona y mes)', 'luce (circa 35 € a persona al mese)'),
            'common': ('Newly renovated flat: kitchen of 18.2 m² with breakfast bar, 11.5 m² courtyard, washing machine, 2 bathrooms',
                       'Piso recién reformado: cocina de 18,2 m² con barra, patio de 11,5 m², lavadora, 2 baños',
                       'Appartamento appena ristrutturato: cucina di 18,2 m² con bancone, cortile di 11,5 m², lavatrice, 2 bagni'),
            'photos': ['s37-bano-1', 's37-bano-2']},
    'ALC': {'en': 'Calle Alcudia · Zarzaquemada', 'es': 'Calle Alcudia · Zarzaquemada', 'it': 'Calle Alcudia · Zarzaquemada', 'walk': 18, 'st': 'Julián Besteiro (MetroSur L12)', 'stMin': 5, 'hue': '#c39bd3',
            'rooms': 3, 'inc': ('Internet included', 'Internet incluido', 'Internet incluso'),
            'extra': ('electricity and water', 'luz y agua', 'luce e acqua'),
            'common': ('Living room with sofa, armchairs and TV, kitchen with oven and dishwasher, 2 bathrooms, courtyard of about 20 m² (room for bikes), air conditioning',
                       'Salón con sofá, butacas y TV, cocina con horno y lavavajillas, 2 baños, patio de unos 20 m² (sitio para bicis), aire acondicionado',
                       'Soggiorno con divano, poltrone e TV, cucina con forno e lavastoviglie, 2 bagni, cortile di circa 20 m² (posto per le bici), aria condizionata'),
            'photos': ['al2-salon', 'al2-salon-2', 'al2-cocina', 'al2-cocina-2', 'al2-bano', 'al2-patio']},
    'RTJ': {'en': 'Calle Río Tajo · San Nicasio', 'es': 'Calle Río Tajo · San Nicasio', 'it': 'Calle Río Tajo · San Nicasio', 'walk': 7, 'st': 'Leganés Central (C-5, L12)', 'stMin': 10, 'hue': '#9bc59d',
            'rooms': 3, 'inc': ('Water and internet included', 'Agua e internet incluidos', 'Acqua e internet inclusi'),
            'extra': ('electricity', 'luz', 'luce'),
            'common': ('Living room with open kitchen and dishwasher, terrace along the front of the flat, 2 bathrooms',
                       'Salón con cocina abierta y lavavajillas, terraza a lo largo de la fachada, 2 baños',
                       'Soggiorno con cucina a vista e lavastoviglie, terrazza lungo la facciata, 2 bagni'),
            'photos': ['rt22-salon', 'rt22-cocina', 'rt22-hab-a', 'rt22-hab-b', 'rt22-hab-c', 'rt22-bano']},
}
from datetime import timedelta
AVAIL = {k: v for k, v in json.load(open(os.path.join(HERE, 'disponibilidad.json'), encoding='utf-8')).items() if not k.startswith('_')}
TODAY = date.fromisoformat(SITE['updated'])
import panel as _panel  # hoja privada «Tinbye · Panel de habitaciones» → build/panel.json
PANEL = _panel.load()
if PANEL:
    _cods = {c.lower() for c in PANEL.get('habitaciones', {})}  # solo las habitaciones del panel; el resto sigue en disponibilidad.json
    AVAIL = {k: v for k, v in AVAIL.items() if k not in _cods}
    AVAIL.update(_panel.availability(PANEL))
    TODAY = max(TODAY, _panel.generated(PANEL), date.today())  # la disponibilidad avanza con cada reconstrucción
def _busy(rid):
    return sorted((date.fromisoformat(p['desde']), date.fromisoformat(p['hasta'])) for p in AVAIL.get(rid, []))
def free_from(rid):
    d = TODAY
    for a, b in _busy(rid):
        if a <= d <= b: d = b + timedelta(days=1)
    return d
def busy_until(rid):
    f = free_from(rid)
    return None if f <= TODAY else f - timedelta(days=1)
def next_busy(rid):
    f = free_from(rid)
    nx = [a for a, b in _busy(rid) if a > f]
    return min(nx) if nx else None
W = {'street': ('Exterior, street window', 'Exterior, ventana a la calle', 'Esterna, finestra su strada'), 'terrace': ('Exterior, onto the terrace', 'Exterior, a la terraza', 'Esterna, sulla terrazza'), 'court': ('Window onto a courtyard', 'Ventana a patio', 'Finestra su cortile'), 'balcony': ('Balcony', 'Balcón', 'Balcone')}
CLIMA = {'ac': ('Air conditioning, hot and cold', 'Aire acondicionado frío y calor', 'Aria condizionata caldo e freddo'),
         'rad_fan': ('Radiator and ceiling fan light', 'Radiador y lámpara-ventilador', 'Radiatore e lampada con ventilatore'),
         'rad': ('Radiator', 'Radiador', 'Radiatore')}
# Habitaciones reales (Rocío, 07/12/2026). id = código del panel en minúsculas. m2 con approx=True: aproximado.
# Precio, m² del panel y disponibilidad salen de build/panel.json; aquí, valores de respaldo.
def _R(id, flat, price, m2, win, clima, photos=(), approx=False):
    return dict(id=id, flat=flat, owner='fam', price=price, bills=1, m2=m2, approx=approx, bed=90, bath=False,
                mates=FLATS[flat]['rooms'] - 1, win=win, clima=clima, min=6, photos=list(photos))
ROOMS = [
    _R('rio-1', 'RIO', 400, 12.1, 'street', 'ac', ['r88-room-1']),
    _R('rio-2', 'RIO', 400, 10.1, 'street', 'ac', ['r88-room-2']),
    _R('rio-3', 'RIO', 400, 10, 'street', 'ac', ['r88-room-3']),
    _R('rio-4', 'RIO', 400, 9.8, 'street', 'ac', ['r88-room-4']),
    _R('rio-5', 'RIO', 400, 9.5, 'street', 'ac', ['r88-room-5', 'r88-room-5b']),
    _R('sag-1', 'SAG', 440, 9.2, 'street', 'rad_fan'),
    _R('sag-2', 'SAG', 440, 8.9, 'street', 'rad_fan'),
    _R('sag-3', 'SAG', 440, 7.6, 'court', 'rad_fan'),
    _R('sag-4', 'SAG', 440, 8.4, 'court', 'rad_fan'),
    _R('alc-1', 'ALC', 380, 7.5, 'street', 'ac', ['al2-room-1a', 'al2-room-1b', 'al2-room-1c'], approx=True),
    _R('alc-2', 'ALC', 380, 8, 'street', 'ac', ['al2-room-2a', 'al2-room-2b'], approx=True),
    _R('alc-3', 'ALC', 380, 8, 'court', 'ac', ['al2-room-3a', 'al2-room-3b'], approx=True),
    _R('rtj-1', 'RTJ', 400, 7.5, 'terrace', 'rad', approx=True),
    _R('rtj-2', 'RTJ', 400, 8, 'terrace', 'rad', approx=True),
    _R('rtj-3', 'RTJ', 400, 7.5, 'court', 'rad', approx=True),
]
SAMPLE_ROOMS = False
if PANEL:  # precios y m² del panel para las habitaciones que existan en él
    for _r in ROOMS:
        _h = PANEL.get('habitaciones', {}).get(_r['id'].upper())
        if not _h: continue
        if _h.get('m2'): _r['m2'] = _h['m2']; _r['approx'] = False
        _r['price'] = _panel.price_on(PANEL, _r['id'], _h.get('piso'), _h['precio'], TODAY)
        _r['seasons'] = _panel.seasons(PANEL, _r['id'], _h.get('piso'))
    # fuera de la web: «Publicada = No» y ocupadas sin fecha de fin (larga estancia)
    ROOMS = [_r for _r in ROOMS if PANEL.get('habitaciones', {}).get(_r['id'].upper(), {}).get('publicada', True) and free_from(_r['id']).year < 2099]
for _r in ROOMS: _r['frm'] = free_from(_r['id']).isoformat()

# Rutas por clave de página
SLUGS = {
    'home': ('', '', ''),
    'rooms': ('rooms/', 'habitaciones/', 'stanze/'),
    'choose': ('leganes-or-madrid/', 'leganes-o-madrid/', 'leganes-o-madrid/'),
    'safe': ('is-leganes-safe/', 'es-seguro-leganes/', 'leganes-e-sicura/'),
    'campus': ('uc3m-leganes-campus/', 'campus-uc3m-leganes/', 'campus-uc3m-leganes/'),
    'paperwork': ('paperwork/', 'tramites/', 'pratiche/'),
    'transport': ('transport/', 'transporte/', 'trasporti/'),
    'city': ('living-in-leganes/', 'vivir-en-leganes/', 'vivere-a-leganes/'),
    'contact': ('contact/', 'contacto/', 'contatti/'),
    'legal': ('legal-notice/', 'aviso-legal/', 'note-legali/'),
    'privacy': ('privacy/', 'privacidad/', 'privacy/'),
    'cookies': ('cookies/', 'cookies/', 'cookie/'),
}
SLUGS.update(servicios.SLUGS)
LANGS = ('en', 'es', 'it')
def url(key, lang, room=None):
    i = LANGS.index(lang)
    p = f'/{lang}/' + SLUGS[key][i]
    if room: p += room + '/'
    return p
def absu(p): return SITE['domain'] + p
def e(s): return html.escape(str(s), quote=True)
def fmt_date(s, lang):
    y, m, d = map(int, s.split('-'))
    M = {'en': ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'], 'es': ['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'], 'it': ['gen','feb','mar','apr','mag','giu','lug','ago','set','ott','nov','dic']}
    return f'{d} {M[lang][m-1]} {y}'
IT = json.load(open(os.path.join(HERE, 'it.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'it.json')) else {}
MISSING = []
MIN_STAY_IT = 4  # meses; solo versión italiana (semestre Erasmus). ES/EN siguen con r['min'] (6)
def T(lang, en, es, it=None):
    if lang == 'en': return en
    if lang == 'es': return es
    if it is not None: return it
    if en in IT: return IT[en]
    MISSING.append(en); return en
def eur(v, lang): return f'€{v}' if lang == 'en' else f'{v} €'
def L(tpl, lang): return tpl[LANGS.index(lang)]

NAV = ['rooms', 'campus', 'paperwork', 'services', 'transport', 'choose', 'contact']
NAVL = {'rooms': ('Rooms', 'Habitaciones', 'Stanze'), 'campus': ('UC3M', 'UC3M', 'UC3M'), 'paperwork': ('Paperwork', 'Trámites', 'Pratiche'),
        'transport': ('Transport', 'Transporte', 'Trasporti'), 'choose': ('Leganés or Madrid', 'Leganés o Madrid', 'Leganés o Madrid'), 'contact': ('Contact', 'Contacto', 'Contatti'),
        'safe': ('Is Leganés safe?', '¿Es seguro Leganés?', 'Leganés è sicura?'), 'city': ('Living in Leganés', 'Vivir en Leganés', 'Vivere a Leganés'), 'home': ('Home', 'Inicio', 'Home'),
        'legal': ('Legal notice', 'Aviso legal', 'Note legali'), 'privacy': ('Privacy', 'Privacidad', 'Privacy'), 'cookies': ('Cookies', 'Cookies', 'Cookie')}

NAVL.update(servicios.NAVL)

ORG = {"@type": "Organization", "@id": SITE['domain'] + '/#org', "name": SITE['name'], "url": SITE['domain'] + '/',
       "areaServed": {"@type": "City", "name": "Leganés"}}

def faq_html(lang, faqs):
    if not faqs: return ''
    h = f'<section class="band soft faq"><div class="wrap"><h2>{T(lang,"Frequently asked questions","Preguntas frecuentes")}</h2>'
    for q, a in faqs: h += f'<h3>{q}</h3><p>{a}</p>'
    return h + '</div></section>'

GC_TAG = (f'<script data-goatcounter="https://{SITE["goatcounter"]}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>\n'
          if SITE.get('goatcounter') else '')


def page(key, lang, title, desc, body, room=None, crumbs=None, faqs=None, schema=None, h1band=None):
    path = url(key, lang, room)
    alts = {l: url(key, l, (room if room else None)) for l in LANGS}
    head_alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{absu(p)}">' for l, p in alts.items())
    head_alt += f'<link rel="alternate" hreflang="x-default" href="{absu(alts["en"])}">'
    graph = [ORG]
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": absu(u)} for i, (n, u) in enumerate(crumbs)]})
    if faqs:
        import re
        strip = lambda s: re.sub('<[^>]+>', '', s)
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q),
                      "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]})
    if schema: graph += schema
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace('</', '<\\/')
    robots = '<meta name="robots" content="noindex, follow">' if (SITE['prelaunch'] or (room and SAMPLE_ROOMS)) else ''
    nav = ''.join(f'<a href="{url(k,lang)}"{" class=on" if k==key else ""}>{L(NAVL[k],lang)}</a>' for k in NAV)
    sw = ''.join(f'<a href="{alts[l]}" hreflang="{l}" lang="{l}"{" aria-current=page" if l==lang else ""}>{l.upper()}</a>' for l in LANGS)
    bc = ''
    if crumbs and len(crumbs) > 1:
        bc = '<p class="crumbs">' + ' › '.join(f'<a href="{u}">{e(n)}</a>' for n, u in crumbs[:-1]) + f' › {e(crumbs[-1][0])}</p>'
    if h1band:
        h1, lead = h1band
        body = f'<div class="band ph"><div class="wrap">{bc}<h1>{h1}</h1><p class="answer">{lead}</p><p class="updated">{T(lang,"Last checked","Revisado")}: {fmt_date(SITE["updated"],lang)}</p></div></div>' + body
    foot = f'''<footer class="band"><div class="wrap grid">
<div><p class="logo" style="margin:0 0 8px"><i>C5</i>{e(SITE["name"])}</p><p>{T(lang,"Practical guide for international students at UC3M Leganés, and rooms let directly by their owners. Not affiliated with UC3M.","Guía práctica para estudiantes internacionales de la UC3M Leganés y habitaciones alquiladas directamente por sus propietarios. Sin vinculación con la UC3M.")}</p></div>
<div>{''.join(f'<a href="{url(k,lang)}">{L(NAVL[k],lang)}</a>' for k in ['rooms','choose','safe','city','campus','paperwork','services','transport'])}</div>
<div>{''.join(f'<a href="{url(k,lang)}">{L(NAVL[k],lang)}</a>' for k in ['contact','legal','privacy','cookies'])}<p class="src" style="color:inherit;opacity:.8">{T(lang,"Information checked","Información revisada")}: {fmt_date(SITE["updated"],lang)}</p></div>
</div></footer>'''
    doc = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{absu(path)}">
{head_alt}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{absu(path)}"><meta property="og:type" content="website"><meta property="og:locale" content="{L(('en_GB','es_ES','it_IT'),lang)}">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{ld}</script>
{GC_TAG}</head>
<body>
<header class="top"><div class="bar"><a class="logo" href="{url('home',lang)}"><i>C5</i>{e(SITE["name"])}</a><nav class="main" aria-label="{T(lang,'Main','Principal')}">{nav}</nav><div class="langsw">{sw}</div></div></header>
<main>{body}</main>
{faq_html(lang, faqs)}
{foot}
</body></html>'''
    out = os.path.join(OUT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)
    PAGES.append((key, room))

PAGES = []

def src(lang, links):
    return f'<p class="src">{T(lang,"Sources","Fuentes")}: ' + ' · '.join(f'<a href="{u}">{n}</a>' for n, u in links) + '</p>'

def room_svg(r):
    f = FLATS[r['flat']]; bw = 120 if r['bed'] >= 135 else 100 if r['bed'] >= 105 else 80
    wx, ww = (110, 100) if r['win'] == 'balcony' else (120, 80)
    bath = '<rect x="140" y="130" width="70" height="40" fill="#cfe6f5" stroke="var(--ink)" stroke-width="2"/><circle cx="160" cy="150" r="8" fill="#fff" stroke="var(--ink)" stroke-width="2"/>' if r['bath'] else ''
    return (f'<svg viewBox="0 0 320 200" role="img" aria-label="Plan {m2_txt(r, "en")}"><rect width="320" height="200" fill="{f["hue"]}" opacity=".35"/>'
            f'<rect x="20" y="18" width="280" height="164" rx="6" fill="var(--card)" stroke="var(--ink)" stroke-width="3"/>'
            f'<rect x="{wx}" y="12" width="{ww}" height="10" fill="{f["hue"]}" stroke="var(--ink)" stroke-width="2"/>'
            f'<rect x="36" y="{170-bw}" width="80" height="{bw}" rx="6" fill="{f["hue"]}" stroke="var(--ink)" stroke-width="2"/>'
            f'<rect x="44" y="{178-bw}" width="64" height="20" rx="5" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>'
            f'<rect x="200" y="36" width="84" height="40" rx="3" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/>'
            f'<circle cx="242" cy="96" r="13" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/>'
            f'<rect x="236" y="130" width="48" height="40" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/>{bath}'
            f'<text x="130" y="62" font-family="Archivo,sans-serif" font-weight="800" font-size="18" fill="var(--ink)">{m2_txt(r, "en")}</text></svg>')

def room_title(r, lang):
    f = FLATS[r['flat']]
    return T(lang, f"Room {r['id'].upper()}, {f['en'].split(' · ')[1]}, {f['walk']} min walk to UC3M Leganés",
             f"Habitación {r['id'].upper()}, {f['es'].split(' · ')[1]}, a {f['walk']} min a pie de la UC3M Leganés",
             f"Stanza {r['id'].upper()}, {f['it'].split(' · ')[1]}, a {f['walk']} min a piedi dalla UC3M Leganés")

def m2_txt(r, lang):
    v = f"{r['m2']:g}"
    if lang != 'en': v = v.replace('.', ',')
    return ('~' if r.get('approx') else '') + v + ' m²'

def bills_txt(r, lang):
    f = FLATS[r['flat']]
    return L(f['inc'], lang) + T(lang, '; ', '; ', '; ') + T(lang, 'not included: ', 'aparte: ', 'a parte: ') + L(f['extra'], lang)

def specs(r, lang):
    f = FLATS[r['flat']]
    rows = [(T(lang,'Campus','Campus'), f"{f['walk']} min {T(lang,'walk','a pie')}"), (T(lang,'Station','Estación'), f"{f['stMin']} min · {f['st']}"),
            (T(lang,'Size','Tamaño'), m2_txt(r, lang)), (T(lang,'Bed','Cama'), f"{r['bed']} × 200 cm"),
            (T(lang,'Bathroom','Baño'), T(lang,'private','privado') if r['bath'] else T(lang,'shared','compartido')),
            (T(lang,'Flatmates','Compañeros'), str(r['mates'])), (T(lang,'Window','Ventana'), L(W[r['win']],lang)),
            (T(lang,'Heating and cooling','Climatización','Climatizzazione'), L(CLIMA[r['clima']], lang)),
            (T(lang,'Available','Disponible'), fmt_date(r['frm'], lang)), (T(lang,'Minimum stay','Estancia mínima'), f"{MIN_STAY_IT if lang == 'it' else r['min']} {T(lang,'months','meses')}"),
            (T(lang,'Weekly cleaning','Limpieza semanal','Pulizia settimanale'), cleaning_txt(r, lang))]
    return rows

def cleaning_txt(r, lang):
    # r['cleaning']: 'optional' (precio a consultar, por defecto) o 'included'
    if r.get('cleaning', 'optional') == 'included':
        return T(lang, 'Weekly room cleaning included', 'Limpieza semanal de la habitación incluida', 'Pulizia settimanale della stanza inclusa')
    return T(lang, 'Optional weekly room cleaning, price on request', 'Limpieza semanal de la habitación opcional, precio a consultar', 'Pulizia settimanale della stanza facoltativa, prezzo su richiesta')

def card(r, lang):
    f = FLATS[r['flat']]
    sp = specs(r, lang)
    tag = '<span class="tag sample">SAMPLE</span>' if SAMPLE_ROOMS else ''
    pic = photo(r['photos'][0], lang) if r['photos'] else room_svg(r)
    return (f'<article class="room" data-price="{r["price"]}" data-flat="{r["flat"]}" data-bills="{r["bills"]}" data-bath="{int(r["bath"])}">'
            f'<div class="pic">{pic}{tag}</div><div class="body">'
            f'<div class="price">{eur(r["price"],lang)}<small> / {T(lang,"month","mes")}</small></div><div><b>{bills_txt(r,lang)}</b></div><div class="avail">{avail_text(r,lang)}</div><div class="avail">{cleaning_txt(r,lang)}</div>'
            f'<h3 style="margin:0"><a href="{url("rooms",lang,r["id"])}">{e(f[lang])} · {r["id"].upper()}</a></h3>'
            '<div class="specs">' + ''.join(f'<div><span>{k}</span> {v}</div>' for k, v in (sp[i] for i in (0, 2, 5, 6, 7)) if k) + '</div>'
            f'<a class="btn ink" href="{url("rooms",lang,r["id"])}">{T(lang,"See room","Ver habitación")}</a></div></article>')

def sample_note(lang):
    if not SAMPLE_ROOMS: return ''
    return f'<p class="note"><span class="tag sample">SAMPLE</span> {T(lang,"These listings are provisional examples. Real flats, photos and prices will replace them.","Estas fichas son ejemplos provisionales. Se sustituirán por los pisos, fotos y precios reales.")}</p>'

def wa_link(lang, room=None):
    msg = T(lang, 'Hi! I am interested in a room in Leganés', 'Hola, me interesa una habitación en Leganés') + (f' ({room.upper()})' if room else '')
    from urllib.parse import quote
    return f'https://wa.me/{CONTACT["whatsapp"]}?text={quote(msg)}'

def contact_box(lang, room=None):
    s = ' <span class="tag sample">SAMPLE</span>' if CONTACT['sample'] else ''
    subj = T(lang, 'Room enquiry', 'Consulta habitación', 'Richiesta stanza') + (f' {room.upper()}' if room else '')
    from urllib.parse import quote
    wa = f'<a class="btn wa" href="{wa_link(lang,room)}">WhatsApp</a>' if CONTACT['whatsapp'] else ''
    info = ' · '.join(x for x in [f'WhatsApp {CONTACT["whatsapp_label"]}' if CONTACT['whatsapp'] else '', f'<a href="tel:{CONTACT["phone"]}">{CONTACT["phone_label"]}</a>', f'<a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a>'] if x)
    return (f'<div class="acts">{wa}<a class="btn ink" href="mailto:{CONTACT["email"]}?subject={quote(subj)}">{T(lang,"Email us","Escríbenos")}</a>'
            f'<a class="btn line" href="tel:{CONTACT["phone"]}">{T(lang,"Call","Llamar","Chiama")}</a></div>'
            f'<p class="src">{info}{s}</p>')

MON = {'en': 'JFMAMJJASOND', 'es': 'EFMAMJJASOND', 'it': 'GFMAMGLASOND'}
def avail_text(r, lang):
    bu, ff, nb = busy_until(r['id']), free_from(r['id']), next_busy(r['id'])
    if bu and bu.year >= 2099:  # ocupación sin fecha de fin (panel)
        return T(lang, 'Occupied, long stay. Ask us about future availability.', 'Ocupada, larga estancia. Pregúntanos por la disponibilidad futura.', 'Occupata, lunga permanenza. Chiedici la disponibilità futura.')
    t = (T(lang, f'Occupied until {fmt_date(bu.isoformat(),"en")}. Free from {fmt_date(ff.isoformat(),"en")}', f'Ocupada hasta el {fmt_date(bu.isoformat(),"es")}. Libre desde el {fmt_date(ff.isoformat(),"es")}',
           f'Occupata fino al {fmt_date(bu.isoformat(),"it")}. Libera dal {fmt_date(ff.isoformat(),"it")}') if bu else
         T(lang, 'Free now', 'Libre ya', 'Libera da subito'))
    if nb:
        u = (nb - timedelta(days=1)).isoformat()
        t += T(lang, f' until {fmt_date(u,"en")}', f' hasta el {fmt_date(u,"es")}', f' fino al {fmt_date(u,"it")}')
    return t + '.'

def avail_cal(r, lang, months=18):
    busy = _busy(r['id']); y, m = TODAY.year, TODAY.month; cells = []; yr = None
    for k in range(months):
        mm, yy = (m - 1 + k) % 12 + 1, y + (m - 1 + k) // 12
        first = date(yy, mm, 1); last = (date(yy + (mm == 12), mm % 12 + 1, 1) - timedelta(days=1))
        if yy == TODAY.year and mm == TODAY.month: first = TODAY
        days = (last - first).days + 1
        occ = sum(1 for d in range(days) if any(a <= first + timedelta(days=d) <= b for a, b in busy))
        st = 'busy' if occ == days else 'free' if occ == 0 else 'part'
        lab = L(('Occupied', 'Ocupada', 'Occupata'), lang) if st == 'busy' else L(('Free', 'Libre', 'Libera'), lang) if st == 'free' else L(('Partly free', 'Libre parte del mes', 'Libera in parte'), lang)
        yl = f'<b class="yr">{yy}</b>' if yy != yr else ''; yr = yy
        cells.append(f'<li class="{st}" title="{lab}">{yl}<span>{MON[lang][mm-1]}</span><i class="vh">{mm}/{yy}: {lab}</i></li>')
    leg = (f'<p class="leg"><span class="k free"></span>{L(("Free","Libre","Libera"),lang)} <span class="k part"></span>{L(("Partly","Parcial","In parte"),lang)} '
           f'<span class="k busy"></span>{L(("Occupied","Ocupada","Occupata"),lang)}</p>')
    return (f'<div class="cal"><h3>{T(lang,"Availability","Disponibilidad","Disponibilità")}</h3><p class="answer" style="font-size:1rem">{avail_text(r, lang)}</p>'
            f'<ol class="months">{"".join(cells)}</ol>{leg}</div>')

PRICE_BARS = [('Room in Leganés', 'Habitación en Leganés', 350, 550, 1), ('Room in Madrid (median)', 'Habitación en Madrid (mediana)', 550, 600, 0),
              ('UC3M hall, Leganés, full board', 'Colegio Mayor UC3M Leganés, pensión completa', 872, 1075, 0)]
def bars(lang):
    M = 1200
    return '<div class="bars">' + ''.join(
        f'<div class="brow"><div>{T(lang,a,b)}</div><div class="btrack"><div class="bfill{" hl" if hl else ""}" style="left:{lo/M*100:.1f}%;width:{max(1.2,(hi-lo)/M*100):.1f}%"></div></div><div class="bval">{T(lang,f"€{lo}–{hi}",f"{lo}–{hi} €")}</div></div>'
        for a, b, lo, hi, hl in PRICE_BARS) + '</div>'
PRICE_SRC = [('Idealista Q2 2026', 'https://madridinforma.es/alquiler-habitacion-madrid-550-euros-segundo-trimestre/'),
             ('HousingAnywhere Q2 2026', 'https://madridinforma.es/alquiler-estudiantes-madrid-habitaciones-600-euros/'),
             ('Colegios Mayores UC3M 2026/27', 'https://colegiosmayores.fund.uc3m.es/en/fernando-abril-martorell/')]


# ---------- PHOTOS (real, exterior; Dec 2026) ----------
# (file stem, alt en, alt es, alt it). Files in build/img/<stem>-1200.webp and -600.webp
PHOTOS = [
    ('metro-julian-besteiro', 'Entrance to Julián Besteiro MetroSur station (line 12) in Leganés, with trees and a wide pavement',
     'Entrada de la estación Julián Besteiro de MetroSur (línea 12) en Leganés, con árboles y acera amplia',
     'Ingresso della stazione Julián Besteiro della MetroSur (linea 12) a Leganés, con alberi e un ampio marciapiede'),
    ('jardines-barrio', 'Fenced garden with lawn and trees between residential blocks in Leganés',
     'Jardín vallado con césped y árboles entre bloques de viviendas en Leganés',
     'Giardino recintato con prato e alberi tra i palazzi residenziali di Leganés'),
    ('supermercado-barrio', 'Dia supermarket on a Leganés street, open Monday to Saturday 9:00–21:30 and Sunday 10:00–15:00',
     'Supermercado Dia en una calle de Leganés, abierto de lunes a sábado de 9:00 a 21:30 y domingos de 10:00 a 15:00',
     'Supermercato Dia in una via di Leganés, aperto dal lunedì al sabato 9:00–21:30 e la domenica 10:00–15:00'),
    ('farmacia-barrio', 'Neighbourhood pharmacy with its green cross on the ground floor of a residential building in Leganés',
     'Farmacia de barrio con su cruz verde en el bajo de un edificio de viviendas en Leganés',
     'Farmacia di quartiere con la croce verde al piano terra di un palazzo residenziale di Leganés'),
    ('pista-hielo-leganes', 'Pabellón de Hielo de Leganés, the municipal ice rink with public skating sessions',
     'Pabellón de Hielo de Leganés, la pista de hielo municipal con sesiones públicas de patinaje',
     'Pabellón de Hielo de Leganés, la pista di pattinaggio comunale con sessioni aperte al pubblico'),
    ('parque-biosaludable', 'Small park with outdoor fitness machines and benches next to residential blocks in Leganés',
     'Parque pequeño con aparatos de gimnasia al aire libre y bancos junto a bloques de viviendas en Leganés',
     'Piccolo parco con attrezzi per il fitness all’aperto e panchine accanto ai palazzi di Leganés'),
    ('fuente-ranas', 'Fountain with bronze frog sculptures in a tree-lined square in Leganés',
     'Fuente con esculturas de ranas de bronce en una plaza arbolada de Leganés',
     'Fontana con sculture di rane in bronzo in una piazza alberata di Leganés'),
    ('plaza-juegos', 'Square with outdoor exercise equipment and benches surrounded by brick buildings in Leganés',
     'Plaza con aparatos de ejercicio al aire libre y bancos rodeada de edificios de ladrillo en Leganés',
     'Piazza con attrezzi per l’esercizio all’aperto e panchine circondata da palazzi in mattoni a Leganés'),
    ('fuente-mosaico', 'Fountain decorated with colourful ceramic mosaic and sculptures on a Leganés roundabout',
     'Fuente decorada con mosaico cerámico de colores y esculturas en una glorieta de Leganés',
     'Fontana decorata con mosaico in ceramica colorata e sculture in una rotonda di Leganés'),
]
from PIL import Image as _Img
def _dims(stem, w):
    with _Img.open(os.path.join(HERE, 'img', f'{stem}-{w}.webp')) as im: return im.size

# Fotos de los pisos (Rocío): <stem> → (alt en, es, it). Sin Street View ni renders.
_FN = {'r88': ('Calle Rioja flat', 'piso de la calle Rioja', 'appartamento di Calle Rioja'), 's37': ('Calle Sagra flat', 'piso de la calle Sagra', 'appartamento di Calle Sagra'),
       'al2': ('Calle Alcudia flat', 'piso de la calle Alcudia', 'appartamento di Calle Alcudia'), 'rt22': ('Calle Río Tajo flat', 'piso de la calle Río Tajo', 'appartamento di Calle Río Tajo')}
_KIND = {'room': ('Room {n} with bed, desk, chair and wardrobe', 'Habitación {n} con cama, escritorio, silla y armario', 'Stanza {n} con letto, scrivania, sedia e armadio'),
         'hab': ('Bedroom with single bed, desk and chair', 'Dormitorio con cama individual, escritorio y silla', 'Camera con letto singolo, scrivania e sedia'),
         'bano': ('Shared bathroom with shower', 'Baño compartido con ducha', 'Bagno condiviso con doccia'),
         'cocina': ('Fitted kitchen', 'Cocina equipada', 'Cucina attrezzata'),
         'comedor': ('Dining area with breakfast bar and stools', 'Comedor con barra y taburetes', 'Zona pranzo con bancone e sgabelli'),
         'salon': ('Living room with sofa and TV', 'Salón con sofá y televisión', 'Soggiorno con divano e TV'),
         'patio': ('Private courtyard of the flat', 'Patio del piso', 'Cortile dell’appartamento')}
def flat_alt(stem):
    p = stem.split('-'); fl = _FN[p[0]]; kind = _KIND[p[1]]
    n = ''.join(ch for ch in (p[2] if len(p) > 2 else '') if ch.isdigit())
    return tuple(f"{k.format(n=n)}, {f}" for k, f in zip(kind, fl))

def photo(stem, lang, eager=False):
    en, es, it = next(((a, b, c) for s_, a, b, c in PHOTOS if s_ == stem), None) or flat_alt(stem)
    alt = {'en': en, 'es': es, 'it': it}[lang]
    w1, h1 = _dims(stem, 1200); w2, _ = _dims(stem, 600)
    return (f'<figure class="ph"><img src="/assets/img/{stem}-600.webp" srcset="/assets/img/{stem}-600.webp {w2}w, /assets/img/{stem}-1200.webp {w1}w" '
            f'sizes="(max-width: 700px) 100vw, 33vw" width="{w1}" height="{h1}" alt="{e(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async"></figure>')

def area_gallery(lang, n=None, heading=True):
    items = PHOTOS if n is None else PHOTOS[:n]
    h = (f'<h2>{T(lang,"The area in real photos","La zona, en fotos reales","La zona in foto reali")}</h2>'
         f'<p>{T(lang,"Photos taken in Leganés in December 2026: transport, shops and green spaces you will use every day.","Fotos hechas en Leganés en diciembre de 2026: transporte, tiendas y zonas verdes que usarás a diario.","Foto scattate a Leganés a dicembre 2026: trasporti, negozi e aree verdi che userai ogni giorno.")}</p>') if heading else ''
    return h + '<div class="gallery photos">' + ''.join(photo(s_, lang) for s_, *_ in items) + '</div>'

def interiors_soon(lang):
    return (f'<div class="soon"><b>{T(lang,"Interior photos coming soon","Fotos del interior, próximamente","Foto degli interni in arrivo")}</b>'
            f'<span>{T(lang,"Until then we show you the room and the flat on a live video call.","Mientras tanto, te enseñamos la habitación y el piso por videollamada en directo.","Nel frattempo ti mostriamo la stanza e l’appartamento in videochiamata dal vivo.")}</span></div>')

HERO_SVG = open(os.path.join(HERE, 'hero.svg'), encoding='utf-8').read()

def build_lang(lang):
    home = url('home', lang)
    C = lambda *ks: [(NAVL['home'][LANGS.index(lang)], home)] + [(L(NAVL[k],lang), url(k, lang)) for k in ks]

    # ---------- HOME ----------
    feat = ''.join(card(r, lang) for r in ROOMS[:3])
    body = f'''<div class="hero">{HERO_SVG}<div class="copy"><div>
<h1>{T(lang,"Student rooms and practical guide for UC3M Leganés","Habitaciones para estudiantes y guía práctica de la UC3M Leganés")}</h1>
<p class="lead">{T(lang,"Rooms in family-run flats a short walk from the Leganés campus, plus everything exchange students need: paperwork, transport to Madrid and life in Leganés.","Habitaciones en pisos de propietarios particulares a pocos minutos del campus de Leganés y todo lo que necesita un estudiante de intercambio: trámites, transporte a Madrid y vida en Leganés.")}</p>
<div class="acts"><a class="btn red" href="{url('rooms',lang)}">{T(lang,"See rooms","Ver habitaciones")}</a><a class="btn ink" href="{url('choose',lang)}">{T(lang,"Leganés or Madrid?","¿Leganés o Madrid?")}</a></div></div></div></div>
<div class="facts">
<div><b>5 min</b>{T(lang,"walk from Leganés Central station to campus","a pie de la estación Leganés Central al campus")}</div>
<div><b>C-5</b>{T(lang,"Cercanías line to Atocha, central Madrid","línea de Cercanías hasta Atocha, centro de Madrid")}</div>
<div><b>{T(lang,"€10","10 €")}</b>{T(lang,"monthly Abono Joven (under 26), all zones, 2026 price","Abono Joven mensual (menores de 26), todas las zonas, precio 2026")}</div>
<div><b>{T(lang,"€350–550","350–550 €")}</b>{T(lang,"typical room in a shared flat in Leganés","habitación típica en piso compartido en Leganés")}</div></div>
<div class="band"><div class="wrap"><h2>{T(lang,"Rooms near UC3M Leganés","Habitaciones cerca de la UC3M Leganés")}</h2>{sample_note(lang)}<div class="rooms">{feat}</div>
<p style="margin-top:18px"><a class="btn red" href="{url('rooms',lang)}">{T(lang,"All rooms","Todas las habitaciones")}</a></p></div></div>
<div class="band soft"><div class="wrap cols"><div><h2>{T(lang,"A room near campus costs far less than a hall or central Madrid","Una habitación cerca del campus cuesta mucho menos que una residencia o el centro de Madrid")}</h2>
<p>{T(lang,"Monthly price ranges for one person. Halls include full board; shared flats usually do not include food.","Rangos de precio mensual por persona. Las residencias incluyen pensión completa; los pisos compartidos, normalmente no.")}</p>{src(lang,PRICE_SRC)}</div>{bars(lang)}</div></div>
<div class="band"><div class="wrap"><h2>{T(lang,"Guides for your first weeks","Guías para tus primeras semanas")}</h2><div class="grid">
{''.join(f'<a class="tile" href="{url(k,lang)}"><h3>{t}</h3><p>{d}</p></a>' for k,t,d in [
 ('choose',T(lang,"Leganés or central Madrid?","¿Leganés o el centro de Madrid?"),T(lang,"Rent, commute and nightlife compared.","Alquiler, trayectos y ocio, comparados.")),
 ('paperwork',T(lang,"Paperwork step by step","Trámites paso a paso"),T(lang,"Visa or EU registration, padrón, transport card.","Visado o registro UE, padrón, tarjeta de transporte.")),
 ('transport',T(lang,"Transport to Madrid","Transporte a Madrid"),T(lang,"C-5, MetroSur, buses, airport and night buses.","C-5, MetroSur, autobuses, aeropuerto y búhos.")),
 ('campus',T(lang,"UC3M Leganés campus","Campus UC3M Leganés"),T(lang,"Key dates 2026-27, offices, Welcome Day.","Fechas 2026-27, oficinas, Welcome Day.")),
 ('safe',T(lang,"Is Leganés safe?","¿Es seguro Leganés?"),T(lang,"Official crime figures compared with Madrid.","Datos oficiales de criminalidad frente a Madrid.")),
 ('city',T(lang,"Living in Leganés","Vivir en Leganés"),T(lang,"Neighbourhoods, health, shopping, parks.","Barrios, salud, compras, parques.")),
 ('services',T(lang,"Legal and admin help","Ayuda legal y trámites","Assistenza legale e pratiche"),T(lang,"TIE, NIE, extensions, degree apostille, staying after graduation.","TIE, NIE, prórrogas, apostilla del título, quedarse al terminar.","TIE, NIE, proroghe, apostille del titolo, restare dopo la laurea."))])}
</div></div></div>'''
    page('home', lang, T(lang, 'Student rooms near UC3M Leganés | Erasmus Leganés guide', 'Habitaciones para estudiantes en Leganés cerca de la UC3M'),
         T(lang, 'Rooms in shared flats a short walk from UC3M Leganés, let by the owners, plus a practical guide for Erasmus students: paperwork, transport and life in Leganés.',
           'Habitaciones en pisos compartidos a pocos minutos de la UC3M Leganés, alquiladas por sus propietarios, y guía práctica para Erasmus: trámites, transporte y vida en Leganés.'),
         body, crumbs=C())

    # ---------- ROOMS ----------
    opts = ''.join(f'<option value="{k}">{e(f[lang])}</option>' for k, f in FLATS.items())
    body = f'''<div class="band"><div class="wrap">{sample_note(lang)}
<div class="filters" id="filters" hidden>
<label for="fMax">{T(lang,"Max price","Precio máx.")}<select id="fMax"><option value="9999">—</option><option value="400">€400</option><option value="450">€450</option><option value="500">€500</option></select></label>
<label for="fFlat">{T(lang,"Area","Zona")}<select id="fFlat"><option value="">{T(lang,"All","Todas")}</option>{opts}</select></label>
</div>
<div class="rooms" id="list">{''.join(card(r, lang) for r in ROOMS)}</div>
<div class="cols" style="margin-top:40px"><div class="panel"><h2 style="font-size:26px">{T(lang,"How booking works","Cómo se reserva")}</h2><div class="tl">
<div><b>{T(lang,"1. Message us","1. Escríbenos")}</b>{T(lang,"Send your dates and the room you like by email or phone.","Envía tus fechas y la habitación que te interesa por correo o teléfono.","Inviaci le tue date e la stanza che ti interessa per email o telefono.")}</div>
<div><b>{T(lang,"2. Live video call","2. Videollamada")}</b>{T(lang,"We show you the room and flat in real time.","Te enseñamos la habitación y el piso en directo.")}</div>
<div><b>{T(lang,"3. Contract","3. Contrato")}</b>{T(lang,"A seasonal contract for your study period, with your UC3M admission letter.","Contrato de temporada por tu periodo de estudios, con tu carta de admisión de la UC3M.")}</div>
<div><b>{T(lang,"4. Move in","4. Entrada")}</b>{T(lang,"Deposit as set by law and an inventory with photos.","Fianza según la ley e inventario con fotos.")}</div></div></div>
<div class="panel"><h2 style="font-size:26px">{T(lang,"Price context","Contexto de precios")}</h2>{bars(lang)}{src(lang,PRICE_SRC)}</div></div>
<div style="margin-top:32px">{area_gallery(lang)}</div>
<h2 style="margin-top:32px">{T(lang,"Ask about a room","Pregunta por una habitación")}</h2>{contact_box(lang)}</div></div>
<script>{{const f=document.getElementById('filters');f.hidden=false;const g=i=>document.getElementById(i);const run=()=>{{const m=+g('fMax').value,fl=g('fFlat').value;document.querySelectorAll('#list .room').forEach(c=>{{const ok=+c.dataset.price<=m&&(!fl||c.dataset.flat===fl);c.classList.toggle('hide',!ok)}})}};f.addEventListener('change',run)}}</script>'''
    faqs_rooms = [
        (T(lang,'How much does a student room cost in Leganés?','¿Cuánto cuesta una habitación de estudiante en Leganés?'),
         T(lang,'Rooms in shared flats in Leganés are usually advertised at about €350–550 a month, against a median of about €550–600 in Madrid city (Idealista and HousingAnywhere, Q2 2026). The UC3M hall in Leganés costs €872–1,075 with full board.',
           'Las habitaciones en pisos compartidos de Leganés se anuncian normalmente entre 350 y 550 € al mes, frente a una mediana de 550–600 € en Madrid capital (Idealista y HousingAnywhere, 2.º trimestre de 2026). El colegio mayor de la UC3M en Leganés cuesta 872–1.075 € con pensión completa.')),
        (T(lang,'Is room cleaning available?','¿Hay servicio de limpieza de la habitación?','C’è un servizio di pulizia della stanza?'),
         T(lang,'Yes. You can add a weekly cleaning of your room; ask us for the price.','Sí. Puedes añadir una limpieza semanal de tu habitación; consúltanos el precio.','Sì. Puoi aggiungere una pulizia settimanale della tua stanza; chiedici il prezzo.')),
        (T(lang,'Can I rent for one semester only?','¿Puedo alquilar solo un cuatrimestre?'),
         T(lang,'The minimum stay is 6 months. For a single semester of about 5 months, ask us: we can sometimes agree it.','La estancia mínima es de 6 meses. Para un solo cuatrimestre, de unos 5 meses, pregúntanos: a veces se puede acordar.',f'La permanenza minima è di {MIN_STAY_IT} mesi, quanto basta per un semestre Erasmus. Se il tuo soggiorno è più breve, chiedici: a volte si può concordare.')),
        (T(lang,'Can I register (empadronarme) at the flat?','¿Puedo empadronarme en el piso?'),
         T(lang,'Ask us when you enquire about a room. You need the padrón certificate to get the personal transport card and the €10 Abono Joven.','Pregúntanoslo al consultar por la habitación. Necesitas el certificado de padrón para sacar la tarjeta de transporte personal y el Abono Joven de 10 €.','Chiedicelo quando ci contatti per la stanza. Ti serve il certificato di padrón per ottenere la tessera dei trasporti personale e l’Abono Joven da 10 €.')),
        (T(lang,'Do I have to pay before seeing the room?','¿Tengo que pagar antes de ver la habitación?'),
         T(lang,'No. We always do a live video call before any reservation payment.','No. Siempre hacemos una videollamada en directo antes de cualquier pago de reserva.')),
    ]
    page('rooms', lang, T(lang, 'Student rooms near UC3M Leganés campus', 'Habitaciones para estudiantes en Leganés cerca de la UC3M'),
         T(lang, 'Furnished rooms in shared flats minutes from UC3M Leganés, for a semester or full year. Prices, walking minutes to campus and availability.',
           'Habitaciones amuebladas en pisos compartidos a minutos de la UC3M Leganés, por cuatrimestre o curso. Precios, minutos a pie al campus y disponibilidad.'),
         body, crumbs=C('rooms'), faqs=faqs_rooms,
         h1band=(T(lang,'Student rooms near UC3M Leganés campus','Habitaciones para estudiantes cerca del campus de la UC3M Leganés'),
                 T(lang,'Furnished rooms in shared flats, let directly by the owners, from a 7-minute walk to campus. Minimum stay 6 months; video call before you reserve.',
                   'Habitaciones amuebladas en pisos compartidos, alquiladas directamente por sus propietarios, desde 7 minutos a pie del campus. Estancia mínima de 6 meses; videollamada antes de reservar.',
                   f'Stanze arredate in appartamenti condivisi, affittate direttamente dai proprietari, a partire da 7 minuti a piedi dal campus. Soggiorno minimo {MIN_STAY_IT} mesi (un semestre Erasmus); videochiamata prima di prenotare.')))

    # ---------- ROOM PAGES ----------
    for r in ROOMS:
        f = FLATS[r['flat']]
        sp = specs(r, lang)
        tbl = '<div class="scroll"><table><tbody>' + ''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in sp) + \
              f'<tr><th>{T(lang,"Rent","Renta")}</th><td>{eur(r["price"],lang)} / {T(lang,"month","mes")} · {bills_txt(r,lang)}</td></tr>' + \
              f'<tr><th>{T(lang,"Owner","Propietario")}</th><td>{OWNERS[r["owner"]][lang]}</td></tr></tbody></table></div>'
        rph = ''.join(photo(p, lang, eager=(i == 0)) for i, p in enumerate(r['photos']))
        top = f'<div class="gallery photos">{rph}</div>' if rph else f'<div class="gallery"><div class="pic">{room_svg(r)}</div></div>{interiors_soon(lang)}'
        fph = ''.join(photo(p, lang) for p in f['photos'])
        flat_h = (f'<h2 style="font-size:24px;margin-top:24px">{T(lang,"The flat","El piso","L’appartamento")}</h2><p>{L(f["common"], lang)}.</p>'
                  + (f'<div class="gallery photos">{fph}</div>' if fph else '')
                  + (f'<p class="note">{T(lang,"Photos of the shared rooms; we will tell you on the video call which bedroom is which.","Fotos de las habitaciones y zonas del piso; en la videollamada te decimos cuál es cada dormitorio.","Foto delle camere e delle zone comuni; in videochiamata ti diciamo qual è ogni camera.")}</p>' if r['flat'] == 'RTJ' else ''))
        body = f'''<div class="band"><div class="wrap cols"><div>{top}{flat_h}<h2 style="font-size:24px;margin-top:24px">{T(lang,"The area","La zona","La zona")}</h2><div class="mini">{area_gallery(lang, 3, heading=False)}</div></div>
<div><div class="price">{eur(r["price"],lang)}<small> / {T(lang,"month","mes")}</small></div><p><b>{bills_txt(r,lang)}</b></p>{tbl}{avail_cal(r, lang)}
<h2 style="font-size:24px;margin-top:20px">{T(lang,"Ask about this room","Pregunta por esta habitación")}</h2>{contact_box(lang, r["id"])}</div></div></div>'''
        title = room_title(r, lang)
        offer = {"@type": "Offer", "price": r['price'], "priceCurrency": "EUR", "availabilityStarts": r['frm'],
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": r['price'], "priceCurrency": "EUR", "unitText": "MON"}}
        acc = {"@type": "Accommodation", "name": title, "floorSize": {"@type": "QuantitativeValue", "value": r['m2'], "unitCode": "MTK"},
               "numberOfBathroomsTotal": 1 if r['bath'] else 0, "address": {"@type": "PostalAddress", "addressLocality": "Leganés", "addressRegion": "Madrid", "addressCountry": "ES"},
               "offers": offer}
        page('rooms', lang, title + ' · ' + eur(r['price'],lang), T(lang,
             f"{r['m2']} m² room in {f['en'].split(' · ')[1]}, {f['walk']} min walk to UC3M Leganés, €{r['price']}/month, {bills_txt(r,lang).lower()}. Available from {fmt_date(r['frm'],lang)}.",
             f"Habitación de {r['m2']} m² en {f['es'].split(' · ')[1]}, a {f['walk']} min a pie de la UC3M Leganés, {r['price']} €/mes, {bills_txt(r,lang).lower()}. Disponible desde {fmt_date(r['frm'],lang)}.",
             f"Stanza di {r['m2']} m² a {f['it'].split(' · ')[1]}, a {f['walk']} min a piedi dalla UC3M Leganés, {r['price']} €/mese, {bills_txt(r,lang).lower()}. Disponibile dal {fmt_date(r['frm'],lang)}."),
             body, room=r['id'], crumbs=C('rooms') + [(r['id'].upper(), url('rooms', lang, r['id']))], schema=[acc],
             h1band=(e(title), T(lang, f"{f['walk']} minutes on foot to campus and {f['stMin']} to {f['st']}. {r['mates']} flatmates.",
                                   f"{f['walk']} minutos a pie al campus y {f['stMin']} a {f['st']}. {r['mates']} compañeros de piso.",
                                   f"{f['walk']} minuti a piedi dal campus e {f['stMin']} da {f['st']}. {r['mates']} coinquilini.")))

    # ---------- LEGANÉS OR MADRID ----------
    body = f'''<div class="band"><div class="wrap">
<div class="scroll"><table class="stack"><thead><tr><th></th><th>Leganés</th><th>{T(lang,"Central Madrid","Centro de Madrid")}</th></tr></thead><tbody>
<tr><td>{T(lang,"Room in a shared flat","Habitación en piso compartido")}</td><td>{T(lang,"€350–550","350–550 €")}</td><td>{T(lang,"€550–600","550–600 €")} {T(lang,"(city median)","(mediana ciudad)")}</td></tr>
<tr><td>{T(lang,"Whole-flat rent per m² (Jul 2026)","Alquiler de vivienda por m² (jul. 2026)")}</td><td>{T(lang,"€15.4","15,4 €")}</td><td>{T(lang,"€23.2","23,2 €")}</td></tr>
<tr><td>{T(lang,"Commute to EPS classes","Trayecto a clase (EPS)")}</td><td>{T(lang,"Walk, 5–20 min","A pie, 5–20 min")}</td><td>{T(lang,"C-5 from Atocha about 20 min, plus getting to Atocha and the 5-min walk","C-5 desde Atocha unos 20 min, más llegar a Atocha y 5 min a pie")}</td></tr>
<tr><td>{T(lang,"Transport cost","Coste de transporte")}</td><td colspan="2">{T(lang,"Same €10 Abono Joven (all zones, under 26, 2026 price)","Mismo Abono Joven de 10 € (todas las zonas, menores de 26, precio 2026)")}</td></tr>
<tr><td>{T(lang,"Offences per 1,000 people (Q1 2026)","Infracciones penales por 1.000 hab. (1T 2026)")}</td><td>{T(lang,"9.9","9,9")}</td><td>{T(lang,"14.2","14,2")}</td></tr>
<tr><td>{T(lang,"Nightlife and culture","Ocio y cultura")}</td><td>{T(lang,"Local bars, Parquesur, fiestas; Madrid 20 min by train","Bares de barrio, Parquesur, fiestas; Madrid a 20 min en tren")}</td><td>{T(lang,"On your doorstep","En la puerta de casa")}</td></tr>
<tr><td>{T(lang,"Night return","Vuelta de noche")}</td><td>{T(lang,"Night buses N802–N804 from Atocha","Búhos N802–N804 desde Atocha")}</td><td>{T(lang,"Walk or metro","A pie o metro")}</td></tr>
</tbody></table></div>
{src(lang,PRICE_SRC[:2]+[('Idealista m² (madridinforma)','https://madridinforma.es/alquiler-habitacion-madrid-550-euros-segundo-trimestre/'),('Balance de criminalidad 1T 2026','https://www.elespanol.com/madrid/comunidad/20260619/ranking-municipios-seguros-comunidad-madrid-boadilla-ciudad-delitos-registrados/1003744290113_0.html')])}
<div class="cols" style="margin-top:24px"><div class="panel"><h2 style="font-size:26px">{T(lang,"Leganés suits you if…","Leganés te encaja si…")}</h2><ul class="clean">
<li>{T(lang,"most of your classes are at the Leganés campus","casi todas tus clases son en el campus de Leganés")}</li><li>{T(lang,"you want to spend less on rent and more on travel","quieres gastar menos en alquiler y más en viajar")}</li><li>{T(lang,"you prefer sleeping late to commuting","prefieres dormir más a hacer trayecto")}</li></ul></div>
<div class="panel"><h2 style="font-size:26px">{T(lang,"Central Madrid suits you if…","El centro de Madrid te encaja si…")}</h2><ul class="clean">
<li>{T(lang,"you go out most nights","sales casi todas las noches")}</li><li>{T(lang,"you also have classes at Puerta de Toledo or Getafe","también tienes clases en Puerta de Toledo o Getafe")}</li><li>{T(lang,"budget is not your first concern","el presupuesto no es tu primera preocupación")}</li></ul></div></div>
<p style="margin-top:20px"><a class="btn red" href="{url('rooms',lang)}">{T(lang,"See rooms in Leganés","Ver habitaciones en Leganés")}</a></p></div></div>'''
    faqs = [
        (T(lang,'Is Leganés part of Madrid?','¿Leganés es parte de Madrid?'),
         T(lang,'Leganés is a separate city of about 196,000 people in the Community of Madrid, 11–14 km south of central Madrid and 20 minutes from Atocha by Cercanías C-5.',
           'Leganés es un municipio propio de unos 196.000 habitantes en la Comunidad de Madrid, a 11–14 km al sur del centro y a unos 20 minutos de Atocha en Cercanías C-5.')),
        (T(lang,'How long does it take from Leganés to Sol?','¿Cuánto se tarda de Leganés a Sol?'),
         T(lang,'Take the C-5 from Leganés Central to Atocha (about 20 minutes) and change there to another Cercanías line or Metro to reach Sol.',
           'Toma el C-5 de Leganés Central a Atocha (unos 20 minutos) y allí cambia a otra línea de Cercanías o a metro para llegar a Sol.')),
        (T(lang,'Where do most UC3M exchange students live?','¿Dónde viven la mayoría de estudiantes de intercambio de la UC3M?'),
         T(lang,'Many choose central Madrid for nightlife and commute by Cercanías; those who prioritise budget and short commutes choose Leganés.',
           'Muchos eligen el centro de Madrid por el ocio y van en Cercanías; quienes priorizan presupuesto y trayectos cortos eligen Leganés.')),
    ]
    page('choose', lang, T(lang, 'Leganés or central Madrid? Where to live as a UC3M student', '¿Vivir en Leganés o en el centro de Madrid? Guía para estudiantes de la UC3M'),
         T(lang, 'Rent, commute, safety and nightlife compared for UC3M Leganés students: Leganés rooms €350–550 vs €550–600 in Madrid, 20 min from Atocha.',
           'Alquiler, trayecto, seguridad y ocio comparados para estudiantes de la UC3M Leganés: habitaciones de 350–550 € frente a 550–600 € en Madrid, a 20 min de Atocha.'),
         body, crumbs=C('choose'), faqs=faqs,
         h1band=(T(lang,'Leganés or central Madrid: where to live as a UC3M Leganés student','Leganés o el centro de Madrid: dónde vivir si estudias en la UC3M Leganés'),
                 T(lang,'If most of your classes are at the Leganés campus, living in Leganés saves roughly €100–200 a month in rent and an hour of commuting a day; central Madrid wins on nightlife.',
                   'Si casi todas tus clases son en el campus de Leganés, vivir en Leganés ahorra unos 100–200 € al mes de alquiler y una hora diaria de trayecto; el centro de Madrid gana en ocio.')))

    # ---------- IS LEGANÉS SAFE ----------
    body = f'''<div class="band"><div class="wrap cols"><div>
<h2>{T(lang,"What the official figures say","Qué dicen las cifras oficiales")}</h2>
<p>{T(lang,"In the first quarter of 2026 Leganés recorded 9.86 criminal offences per 1,000 inhabitants (Interior Ministry crime report). The city of Madrid recorded 14.17, the highest rate among the region's 24 towns of more than 50,000 people.","En el primer trimestre de 2026 Leganés registró 9,86 infracciones penales por cada 1.000 habitantes (Balance de Criminalidad del Ministerio del Interior). Madrid capital registró 14,17, la tasa más alta de los 24 municipios de la región con más de 50.000 habitantes.")}</p>
{src(lang,[('El Español, Balance de criminalidad 1T 2026','https://www.elespanol.com/madrid/comunidad/20260619/ranking-municipios-seguros-comunidad-madrid-boadilla-ciudad-delitos-registrados/1003744290113_0.html')])}
<h2>{T(lang,"Useful numbers and places","Teléfonos y lugares útiles")}</h2><ul class="clean">
<li>{T(lang,"Emergencies: 112, answered in more than 80 languages.","Emergencias: 112, atiende en más de 80 idiomas.")}</li>
<li>{T(lang,"Policía Nacional: Av. de la Universidad 27, next to campus, tel. 91 322 16 20.","Policía Nacional: Av. de la Universidad 27, junto al campus, tel. 91 322 16 20.")}</li>
<li>{T(lang,"Policía Local: C/ Chile 1, tel. 91 248 93 90.","Policía Local: C/ Chile 1, tel. 91 248 93 90.")}</li>
<li>{T(lang,"Hospital Universitario Severo Ochoa: Av. de Orellana s/n, tel. 91 481 80 00.","Hospital Universitario Severo Ochoa: Av. de Orellana s/n, tel. 91 481 80 00.")}</li></ul>
{src(lang,[('Comunidad de Madrid, 112','https://www.comunidad.madrid/servicios/112/telefono-cualquier-emergencia'),('CRTM, equipamientos de Leganés','https://crtm.es/media/ohkdb22m/serie_6_leganes_equipamientos.pdf')])}
</div><div class="panel"><h2 style="font-size:26px">{T(lang,"Avoid housing scams","Evita estafas de alojamiento")}</h2>
<p>{T(lang,"A quarter of exchange students surveyed by ESN had experienced a housing scam. Never pay before a live video call, distrust prices far below €350 and ask for a contract in a language you understand.","Una cuarta parte de los estudiantes de intercambio encuestados por ESN había sufrido una estafa de alojamiento. No pagues nunca antes de una videollamada en directo, desconfía de precios muy por debajo de 350 € y pide el contrato en un idioma que entiendas.")}</p>
{src(lang,[('ESN/ESU housing report','https://esn.org/sites/default/files/news/international_student_housing_report.pdf')])}</div></div></div>'''
    faqs = [(T(lang,'Is Leganés safe for international students?','¿Es seguro Leganés para estudiantes internacionales?'),
             T(lang,'Yes by official figures: 9.86 offences per 1,000 people in Q1 2026, against 14.17 in Madrid city. Normal city precautions apply.',
               'Sí según las cifras oficiales: 9,86 infracciones por 1.000 habitantes en el primer trimestre de 2026, frente a 14,17 en Madrid capital. Basta con las precauciones normales de cualquier ciudad.'))]
    page('safe', lang, T(lang, 'Is Leganés safe? Crime figures for students (2026)', '¿Es seguro vivir en Leganés? Datos de criminalidad (2026)'),
         T(lang, 'Leganés recorded 9.86 offences per 1,000 people in Q1 2026, against 14.17 in Madrid city. Emergency numbers, police near UC3M and how to avoid housing scams.',
           'Leganés registró 9,86 infracciones por 1.000 habitantes en el primer trimestre de 2026, frente a 14,17 en Madrid capital. Teléfonos, policía junto a la UC3M y cómo evitar estafas.'),
         body, crumbs=C('safe'), faqs=faqs,
         h1band=(T(lang,'Is Leganés safe for students?','¿Es seguro Leganés para estudiantes?'),
                 T(lang,'Yes: Leganés has a lower recorded crime rate than Madrid city, 9.86 against 14.17 offences per 1,000 people in Q1 2026.',
                   'Sí: Leganés tiene una tasa de criminalidad registrada menor que Madrid capital, 9,86 frente a 14,17 infracciones por 1.000 habitantes en el primer trimestre de 2026.')))

    # ---------- CAMPUS ----------
    dates = [('4 Sep 2026','Fall Welcome Event (9:00, Auditorium, Leganés)','Welcome Event de otoño (9:00, Auditorio, Leganés)'),
             ('7 Sep – 11 Dec 2026','Fall classes','Clases del primer cuatrimestre'),('16 – 22 Dec 2026','Early exams, fall-only students','Exámenes anticipados, solo otoño'),
             ('11 – 25 Jan 2027','Fall exams','Exámenes del primer cuatrimestre'),('22 Jan 2027','Spring Welcome Event','Welcome Event de primavera'),
             ('26 Jan – 7 May 2027','Spring classes','Clases del segundo cuatrimestre'),('11 – 28 May 2027','Spring exams','Exámenes del segundo cuatrimestre'),
             ('14 – 30 Jun 2027','Resits, on site only','Convocatoria extraordinaria, presencial')]
    body = f'''<div class="band"><div class="wrap cols"><div><h2>{T(lang,"Key dates 2026-27 for exchange students","Fechas clave 2026-27 para estudiantes de intercambio")}</h2><div class="tl">
{''.join(f'<div><b>{d}</b>{T(lang,a,b)}</div>' for d,a,b in dates)}</div>
{src(lang,[('UC3M, Key dates incoming 2026-27','https://www.uc3m.es/uc3m/media/uc3m/doc/archivo/key-dates-incoming-26_27/key-dates-incoming-26_27.pdf')])}</div>
<div><h2>{T(lang,"Buildings","Edificios")}</h2><p><b>Avda. de la Universidad 30, 28911 Leganés</b></p><div class="scroll"><table><tbody>
<tr><th>2 Sabatini</th><td>{T(lang,"EPS International Office, room 2.0.D15","Oficina Internacional de la EPS, despacho 2.0.D15")}</td></tr>
<tr><th>3 Rey Pastor</th><td>{T(lang,"Library","Biblioteca")}</td></tr>
<tr><th>4 Torres Quevedo</th><td>{T(lang,"ESN UC3M and infopoint on Welcome Day","ESN UC3M e infopoint el Welcome Day")}</td></tr>
<tr><th>6</th><td>{T(lang,"Sports centre: 25 m pool, gym, sports hall, bouldering wall, sauna","Centro deportivo: piscina de 25 m, gimnasio, pabellón, rocódromo, sauna")}</td></tr>
<tr><th>8</th><td>{T(lang,"Fernando Abril Martorell hall of residence","Colegio Mayor Fernando Abril Martorell")}</td></tr></tbody></table></div>
{src(lang,[('UC3M campus map','https://uc3m.es/life-on-campus/campuses-plans/leganes'),('UC3M Sport','https://uc3m.es/sport/sport_centers/Leganes')])}</div></div></div>
<div class="band soft"><div class="wrap grid">
<div class="panel"><h3>{T(lang,"International office (EPS)","Oficina internacional (EPS)")}</h3><p>{T(lang,"Sabatini 2.0.D15 · +34 91 624 86 85 · appointment on aplicaciones.uc3m.es. Usually Mon–Fri 11:00–14:00, Mon and Thu also 16:00–17:00; closed in August. Central office: incoming@uc3m.es · +34 91 624 84 22.","Sabatini 2.0.D15 · +34 91 624 86 85 · cita en aplicaciones.uc3m.es. Habitualmente L–V 11:00–14:00 y lunes y jueves 16:00–17:00; cerrado en agosto. Oficina central: incoming@uc3m.es · +34 91 624 84 22.")}</p></div>
<div class="panel"><h3>{T(lang,"Welcome Day and buddies","Welcome Day y buddies")}</h3><p>{T(lang,"Request your Certificate of Arrival at the Welcome Event while on eduroam. EPS students join the Buddy Programme via internationaleps@uc3m.es; ESN UC3M runs trips and social events.","Pide tu Certificate of Arrival en el Welcome Event conectado a eduroam. Los estudiantes de la EPS se apuntan al Buddy Programme en internationaleps@uc3m.es; ESN UC3M organiza viajes y actividades.")}</p></div>
<div class="panel"><h3>{T(lang,"Spanish courses","Cursos de español")}</h3><p>{T(lang,"Intensive pre-semester course 24 Aug – 2 Sep 2026: 40 hours, 4 ECTS, €290, Getafe campus. Contact idiomasuc3m@fund.uc3m.es.","Curso intensivo 24 ago – 2 sep 2026: 40 horas, 4 ECTS, 290 €, campus de Getafe. Contacto: idiomasuc3m@fund.uc3m.es.")}</p></div>
<div class="panel"><h3>{T(lang,"Digital essentials","Lo digital")}</h3><p>{T(lang,"Wi-Fi eduroam with NIA@alumnos.uc3m.es; virtual student card in the UC3M app; course material on Aula Global; 6–30 ECTS per semester.","Wi-Fi eduroam con NIA@alumnos.uc3m.es; tarjeta virtual en la app UC3M; materiales en Aula Global; 6–30 ECTS por cuatrimestre.")}</p></div></div>
<div class="wrap">{src(lang,[('EPS International Office','https://uc3m.es/ss/Satellite/UC3MInstitucional/en/TextoMixta/1371223560505/'),('Welcome Day','https://www.uc3m.es/international/welcome-day'),('Centro de Idiomas','https://www.uc3m.es/languages/languages/spanish-courses/intensive'),('eduroam','https://uc3m.es/sdic/services/wifi-eduroam')])}</div></div>'''
    faqs = [(T(lang,'Does UC3M provide accommodation for exchange students?','¿La UC3M ofrece alojamiento a los estudiantes de intercambio?'),
             T(lang,'UC3M has residence halls (Fernando Abril Martorell in Leganés, €872–1,075 a month full board in 2026/27) but does not guarantee housing; most exchange students rent a room in a shared flat.',
               'La UC3M tiene colegios mayores (Fernando Abril Martorell en Leganés, 872–1.075 € al mes con pensión completa en 2026/27), pero no garantiza alojamiento; la mayoría alquila una habitación en piso compartido.')),
            (T(lang,'When is the UC3M Welcome Day?','¿Cuándo es el Welcome Day de la UC3M?'),
             T(lang,'4 September 2026 for the fall semester and 22 January 2027 for spring, at the Leganés campus.','El 4 de septiembre de 2026 para el primer cuatrimestre y el 22 de enero de 2027 para el segundo, en el campus de Leganés.'))]
    page('campus', lang, T(lang, 'UC3M Leganés campus guide for exchange students (2026-27)', 'Campus UC3M Leganés: guía para estudiantes de intercambio (2026-27)'),
         T(lang, 'Key dates 2026-27, EPS international office, Welcome Day, buildings, Spanish courses and digital services at UC3M Leganés campus.',
           'Fechas clave 2026-27, oficina internacional de la EPS, Welcome Day, edificios, cursos de español y servicios digitales del campus de Leganés.'),
         body, crumbs=C('campus'), faqs=faqs,
         h1band=(T(lang,'UC3M Leganés campus: guide for exchange students','Campus de la UC3M en Leganés: guía para estudiantes de intercambio'),
                 T(lang,'The Escuela Politécnica Superior (School of Engineering) is at Avda. de la Universidad 30, a 5-minute walk from Leganés Central station. Fall classes run 7 Sep – 11 Dec 2026.',
                   'La Escuela Politécnica Superior está en la Avda. de la Universidad 30, a 5 minutos a pie de la estación Leganés Central. Las clases de otoño van del 7 sep al 11 dic 2026.')))

    # ---------- PAPERWORK ----------
    steps = [(T(lang,'Before leaving · non-EU','Antes de salir · no UE'),T(lang,'Student visa at the Spanish consulate at least 2 months ahead: admission letter, means of 100% IPREM a month, health insurance from an insurer authorised in Spain, passport valid 1 year, medical certificate; criminal record if over 6 months.','Visado de estudios en el consulado al menos 2 meses antes: admisión, medios del 100% del IPREM al mes, seguro de una aseguradora autorizada en España, pasaporte con 1 año de validez, certificado médico; antecedentes penales si supera 6 meses.')),
             (T(lang,'Before leaving · everyone','Antes de salir · todos'),T(lang,'Health and repatriation insurance: UC3M does not provide it. EU students bring the EHIC, which covers public care only.','Seguro médico y de repatriación: la UC3M no lo ofrece. Los estudiantes UE llevan la TSE, que solo cubre la sanidad pública.')),
             (T(lang,'Week 1 · room contract','Semana 1 · contrato','') if False else T(lang,'Week 1 · room contract','Semana 1 · contrato'),T(lang,'Sign the contract and inventory and keep a copy: you need it for the padrón.','Firma contrato e inventario y guarda copia: la necesitas para el padrón.')),
             (T(lang,'Week 1–2 · empadronamiento','Semana 1–2 · empadronamiento'),T(lang,'Register at Leganés town hall (SAC 010, Av. Gibraltar 2, by appointment: 010 or 912 489 010) with passport/NIE and the contract.','Empadrónate en el Ayuntamiento de Leganés (SAC 010, Av. Gibraltar 2, con cita: 010 o 912 489 010) con pasaporte/NIE y el contrato.')),
             (T(lang,'Week 2 · transport card','Semana 2 · tarjeta de transporte'),T(lang,'Personal TTP card, €4, online or at the CRTM office in Leganés Central station, with a padrón certificate under 3 months old. Then load the Abono Joven.','Tarjeta TTP personal, 4 €, por internet o en la oficina del CRTM de Leganés Central, con certificado de padrón de menos de 3 meses. Después carga el Abono Joven.')),
             (T(lang,'Within 3 months · EU','En 3 meses · UE'),T(lang,'EU registration certificate, which gives your NIE: form EX-18, passport/ID, fee 790-012, appointment at icpplus.','Certificado de registro de ciudadano UE, que da el NIE: EX-18, pasaporte/DNI, tasa 790-012, cita en icpplus.')),
             (T(lang,'Within 1 month · non-EU over 6 months','En 1 mes · no UE más de 6 meses'),T(lang,'Apply in person for the TIE (foreigner identity card) at the police.','Solicita en persona la TIE en la policía.'))]
    body = f'''<div class="band"><div class="wrap cols"><div class="tl">{''.join(f'<div><b>{a}</b>{b}</div>' for a,b in steps)}</div>
<div class="panel"><h2 style="font-size:26px">{T(lang,"Good to know","Conviene saber")}</h2><ul class="clean">
<li>{T(lang,"EU students only declare sufficient resources; no fixed amount can be demanded.","Los estudiantes UE solo declaran recursos suficientes; no se puede exigir una cifra fija.")}</li>
<li>{T(lang,"Anyone legally resident in the EU has the right to a basic bank account.","Cualquier residente legal en la UE tiene derecho a una cuenta de pago básica.")}</li>
<li>{T(lang,"UC3M estimates living costs at about €700–800 a month.","La UC3M estima el coste de vida en unos 700–800 € al mes.")}</li>
<li><a href="{url('services',lang)}">{T(lang,"Legal help with your visa, TIE, extensions or degree legalisation","Ayuda legal con el visado, la TIE, las prórrogas o la legalización del título","Assistenza legale per visto, TIE, proroghe o legalizzazione del titolo")}</a></li></ul>
{src(lang,[('Ministerio de Inclusión','https://www.inclusion.gob.es/en/web/migraciones/w/estancia-por-estudios'),('Policía Nacional','https://sede.policia.gob.es/portalCiudadano/_es/tramites_extranjeria_tramite_certificadoregistro_ciudadanoue.php'),('Ayuntamiento de Leganés','https://www.leganes.org/w/servicio-de-atencion-al-ciudadano-010'),('CRTM','https://crtm.es/tarjeta-transporte-publico-personal'),('Your Europe','https://europa.eu/youreurope/citizens/health/unplanned-healthcare/temporary-stays/index_en.htm')])}</div></div></div>'''
    faqs = [(T(lang,'Do Erasmus students from the EU need a NIE?','¿Los Erasmus de la UE necesitan NIE?'),
             T(lang,'For stays over 3 months, EU citizens must get the EU registration certificate, which carries the NIE number.','Para estancias de más de 3 meses, los ciudadanos UE deben obtener el certificado de registro, que incluye el número NIE.')),
            (T(lang,'How do I get the €10 Abono Joven as a foreign student?','¿Cómo saco el Abono Joven de 10 € siendo extranjero?'),
             T(lang,'Register on the padrón first, then apply for the personal TTP card (€4) with a padrón certificate under 3 months old, and load the Abono Joven. €10 is the 2026 price for under-26s, confirmed until 31 December 2026.',
               'Empadrónate primero, solicita la tarjeta TTP personal (4 €) con un certificado de padrón de menos de 3 meses y carga el Abono Joven. 10 € es el precio de 2026 para menores de 26, confirmado hasta el 31 de diciembre de 2026.')),
            (T(lang,'How do I register on the padrón in Leganés?','¿Cómo me empadrono en Leganés?'),
             T(lang,'Book an appointment with the town hall citizen service (010 or 912 489 010) and bring your passport or NIE and your rental contract.','Pide cita en el Servicio de Atención al Ciudadano (010 o 912 489 010) y lleva pasaporte o NIE y el contrato de alquiler.'))]
    page('paperwork', lang, T(lang, 'Erasmus paperwork in Leganés, step by step (2026)', 'Trámites para Erasmus en Leganés, paso a paso (2026)'),
         T(lang, 'Visa or EU registration, empadronamiento in Leganés, TTP transport card and €10 Abono Joven, in the order that works.',
           'Visado o registro UE, empadronamiento en Leganés, tarjeta TTP y Abono Joven de 10 €, en el orden que funciona.'),
         body, crumbs=C('paperwork'), faqs=faqs,
         h1band=(T(lang,'Erasmus paperwork in Leganés, in the right order','Trámites de Erasmus en Leganés, en el orden correcto'),
                 T(lang,'Your rental contract unlocks the padrón, and the padrón unlocks the €10 youth transport pass. EU students register within 3 months; non-EU students staying over 6 months apply for the TIE within 1 month.',
                   'El contrato permite empadronarte, y el padrón permite sacar el abono joven de 10 €. Los estudiantes UE se registran en 3 meses; los de fuera de la UE con estancias de más de 6 meses piden la TIE en 1 mes.')))

    # ---------- TRANSPORT ----------
    body = f'''<div class="band"><div class="wrap">
<div class="route"><span class="stop"><i></i>Campus</span><span class="seg" style="background:var(--ink);width:30px"></span><span class="stop"><i></i>Leganés Central</span><span class="seg"></span><span class="stop"><i></i>Zarzaquemada</span><span class="seg"></span><span class="stop"><i></i>Villaverde Alto</span><span class="seg"></span><span class="stop"><i></i>Méndez Álvaro</span><span class="seg"></span><span class="stop"><i></i>Atocha</span></div>
<div class="scroll"><table class="stack"><thead><tr><th>{T(lang,"Option","Opción")}</th><th>{T(lang,"Route","Recorrido")}</th><th>{T(lang,"Notes","Notas")}</th></tr></thead><tbody>
<tr><td>Cercanías C-5</td><td>Leganés Central / Zarzaquemada → Atocha</td><td>{T(lang,"5 min walk to campus. Change at Atocha for Sol.","5 min a pie al campus. Transbordo en Atocha para Sol.")}</td></tr>
<tr><td>MetroSur L12</td><td>{T(lang,"6 stations in Leganés → Puerta del Sur → L10","6 estaciones en Leganés → Puerta del Sur → L10")}</td><td>{T(lang,"Good for Getafe, Alcorcón and Móstoles; slower to the centre.","Útil para Getafe, Alcorcón y Móstoles; más lenta al centro.")}</td></tr>
<tr><td>{T(lang,"Interurban bus","Autobús interurbano")}</td><td>480 Plaza Elíptica · 482 Aluche · 485 Oporto · 432 Villaverde</td><td>{T(lang,"Stop at campus. Line 488 links the Leganés and Getafe campuses.","Paran en el campus. La 488 une los campus de Leganés y Getafe.")}</td></tr>
<tr><td>{T(lang,"Night bus","Búho")}</td><td>N802 · N803 · N804 {T(lang,"from","desde")} Atocha</td><td>{T(lang,"About every 15–20 min on Friday and Saturday nights.","Cada 15–20 min aprox. las noches de viernes y sábado.")}</td></tr>
<tr><td>{T(lang,"Bike","Bici")}</td><td>enBici Leganés</td><td>{T(lang,"Free municipal bike loan; BiciMAD does not reach Leganés.","Préstamo municipal gratuito; BiciMAD no llega a Leganés.")}</td></tr></tbody></table></div></div></div>
<div class="band soft"><div class="wrap cols">
<div class="panel"><h2 style="font-size:26px">{T(lang,"Abono Joven: €10 a month","Abono Joven: 10 € al mes")}</h2><p>{T(lang,"Unlimited travel in all zones for ages 15–25: Cercanías, metro and interurban buses. €10 is the 2026 price with the 50% discount, confirmed until 31 Dec 2026; 2027 prices were not yet published when checked. You need the personal TTP card (€4) and a padrón certificate.","Viajes ilimitados en todas las zonas de 15 a 25 años: Cercanías, metro y autobuses interurbanos. 10 € es el precio de 2026 con el 50% de descuento, confirmado hasta el 31 dic. 2026; los de 2027 no estaban publicados al revisarlo. Necesitas la tarjeta TTP personal (4 €) y el certificado de padrón.")}</p>{src(lang,[('BOCM 31/12/2025','https://crtm.es/media/s1qi0nmo/bocm-20251231-precios_transporte.pdf'),('CRTM TTP','https://crtm.es/tarjeta-transporte-publico-personal')])}</div>
<div class="panel"><h2 style="font-size:26px">{T(lang,"From Barajas airport","Desde el aeropuerto de Barajas")}</h2><p>{T(lang,"From T4 take Cercanías C-1 to Atocha, then C-5 to Leganés Central. From other terminals, Metro L8 to Nuevos Ministerios, Cercanías to Atocha and C-5. Allow roughly 60–75 minutes. Metro single tickets carry a €3 airport supplement. Taxis to Leganés run on the meter: the flat fare only covers trips inside the M-30.","Desde la T4, Cercanías C-1 hasta Atocha y luego C-5 a Leganés Central. Desde otras terminales, Metro L8 a Nuevos Ministerios, Cercanías a Atocha y C-5. Calcula unos 60–75 minutos. El billete sencillo de metro paga 3 € de suplemento. El taxi a Leganés va con taxímetro: la tarifa fija solo cubre el interior de la M-30.")}</p>{src(lang,[('CRTM aeropuerto','https://crtm.es/billetes-transporte-publico-aeropuerto-madrid'),('UC3M how to get here','https://uc3m.es/about-uc3m/how-to-get-here/leganes-campus')])}</div>
<div class="panel"><h2 style="font-size:26px">{T(lang,"Weekend trips","Escapadas")}</h2><p>{T(lang,"Toledo: Avant train from Atocha, about 33 min. Segovia: high-speed train from Chamartín. Estación Sur bus station (Méndez Álvaro) is a stop on the C-5.","Toledo: tren Avant desde Atocha, unos 33 min. Segovia: alta velocidad desde Chamartín. La estación de autobuses Estación Sur (Méndez Álvaro) es parada del C-5.")}</p></div></div></div>'''
    faqs = [(T(lang,'How do I get from Madrid airport to Leganés?','¿Cómo llego del aeropuerto de Madrid a Leganés?'),
             T(lang,'From T4, Cercanías C-1 to Atocha and C-5 to Leganés Central, roughly 60–75 minutes in total. From T1–T3, Metro L8 to Nuevos Ministerios, then Cercanías to Atocha and C-5.',
               'Desde la T4, Cercanías C-1 a Atocha y C-5 a Leganés Central, unos 60–75 minutos en total. Desde T1–T3, Metro L8 a Nuevos Ministerios, Cercanías a Atocha y C-5.')),
            (T(lang,'How far is Leganés from Madrid?','¿A qué distancia está Leganés de Madrid?'),
             T(lang,'11–14 km south of central Madrid; about 20 minutes from Atocha on the Cercanías C-5.','A 11–14 km al sur del centro de Madrid; unos 20 minutos desde Atocha en Cercanías C-5.'))]
    page('transport', lang, T(lang, 'Leganés to Madrid: train, metro, night bus and airport', 'De Leganés a Madrid: tren, metro, búho y aeropuerto'),
         T(lang, 'Cercanías C-5 from Leganés Central to Atocha in about 20 min, MetroSur, buses to campus, night buses, €10 Abono Joven and how to get from Barajas airport.',
           'Cercanías C-5 de Leganés Central a Atocha en unos 20 min, MetroSur, autobuses al campus, búhos, Abono Joven de 10 € y cómo llegar desde Barajas.'),
         body, crumbs=C('transport'), faqs=faqs,
         h1band=(T(lang,'Getting from Leganés to Madrid and the airport','Cómo ir de Leganés a Madrid y al aeropuerto'),
                 T(lang,'The Cercanías C-5 links Leganés Central, 5 minutes from campus, with Atocha in about 20 minutes; UC3M recommends it over the metro for the city centre.',
                   'El Cercanías C-5 une Leganés Central, a 5 minutos del campus, con Atocha en unos 20 minutos; la UC3M lo recomienda frente al metro para ir al centro.')))

    # ---------- CITY ----------
    body = f'''<div class="band"><div class="wrap grid">
<div class="panel"><h2 style="font-size:24px">{T(lang,"Neighbourhoods","Barrios")}</h2><p>{T(lang,"Centro is the closest to campus and Leganés Central station. Zarzaquemada has its own C-5 station; San Nicasio, El Carrascal and Leganés Norte are on MetroSur. UC3M itself suggests San Nicasio, the old town and Zarzaquemada.","Centro es el más cercano al campus y a Leganés Central. Zarzaquemada tiene estación propia del C-5; San Nicasio, El Carrascal y Leganés Norte, de MetroSur. La propia UC3M sugiere San Nicasio, el casco antiguo y Zarzaquemada.")}</p></div>
<div class="panel"><h2 style="font-size:24px">{T(lang,"Health","Salud")}</h2><p>{T(lang,"Hospital Universitario Severo Ochoa (MetroSur stop of the same name) and 9 public health centres. Emergencies: 112.","Hospital Universitario Severo Ochoa (parada de MetroSur con su nombre) y 9 centros de salud públicos. Emergencias: 112.")}</p></div>
<div class="panel"><h2 style="font-size:24px">{T(lang,"Shopping and sport","Compras y deporte")}</h2><p>{T(lang,"Westfield Parquesur, one of Spain's largest shopping centres, plus Arroyosur and Plaza Nueva. Municipal pools, sports halls, an ice rink and five public libraries.","Westfield Parquesur, uno de los mayores centros comerciales de España, además de Arroyosur y Plaza Nueva. Piscinas municipales, polideportivos, pista de hielo y cinco bibliotecas públicas.")}</p></div>
<div class="panel"><h2 style="font-size:24px">{T(lang,"Parks, football and fiestas","Parques, fútbol y fiestas")}</h2><p>{T(lang,"Parque de Polvoranca, about 150 ha with lagoons. CD Leganés plays in LaLiga Hypermotion in 2026-27 at Estadio Butarque. Fiestas de Butarque in mid-August.","Parque de Polvoranca, unas 150 ha con lagunas. El CD Leganés juega en LaLiga Hypermotion en 2026-27 en el Estadio de Butarque. Fiestas de Butarque a mediados de agosto.")}</p></div></div>
<div class="wrap">{src(lang,[('Padrón 1/1/2025','https://citypopulation.de/en/spain/madrid/madrid/28074__legan%C3%A9s/'),('Visit Madrid','https://www.visitmadrid.es/donde-ir-comunidad-madrid/area-metropolitana-madrid/leganes'),('Comunidad de Madrid','https://www.comunidad.madrid/node/6501'),('UC3M','https://uc3m.es/studentsupport/accommodation/advices-finding-accommodation-madrid')])}</div></div>
<div class="band soft"><div class="wrap">{area_gallery(lang)}</div></div>'''
    page('city', lang, T(lang, 'Living in Leganés as a student: neighbourhoods and services', 'Vivir en Leganés como estudiante: barrios y servicios'),
         T(lang, 'Neighbourhoods closest to UC3M, health care, shopping, parks, football and fiestas in Leganés, a city of about 196,000 people south of Madrid.',
           'Barrios más cercanos a la UC3M, sanidad, compras, parques, fútbol y fiestas en Leganés, ciudad de unos 196.000 habitantes al sur de Madrid.'),
         body, crumbs=C('city'),
         h1band=(T(lang,'Living in Leganés as a UC3M student','Vivir en Leganés estudiando en la UC3M'),
                 T(lang,'About 196,000 people, 11–14 km south of central Madrid, with lower rents than the capital and everything a student needs within walking distance.',
                   'Unos 196.000 habitantes, a 11–14 km al sur del centro de Madrid, con alquileres más bajos que la capital y todo lo necesario a pie.')))

    # ---------- CONTACT ----------
    body = f'''<div class="band"><div class="wrap cols"><div>{contact_box(lang)}
<p>{T(lang,"Tell us your arrival and departure dates, your home university and the room you like. We answer in English and Spanish.","Indícanos tus fechas de llegada y salida, tu universidad de origen y la habitación que te interesa. Respondemos en inglés y español.")}</p>
<p class="note">{T(lang,"Never pay a reservation before a live video call with us.","No pagues ninguna reserva antes de una videollamada en directo con nosotros.")}</p></div>
<div class="panel"><h2 style="font-size:24px">{T(lang,"Your data","Tus datos")}</h2><p>{T(lang,"We use what you send us only to answer your enquiry. See the","Usamos lo que nos envías solo para responder a tu consulta. Consulta la")} <a href="{url('privacy',lang)}">{T(lang,"privacy policy","política de privacidad")}</a>.</p></div></div></div>'''
    page('contact', lang, T(lang, 'Contact: ask about a student room in Leganés', 'Contacto: pregunta por una habitación en Leganés'),
         T(lang, 'Ask about rooms near UC3M Leganés by email or phone. Video call before any reservation.', 'Pregunta por habitaciones cerca de la UC3M Leganés por correo o teléfono. Videollamada antes de reservar.', 'Chiedi informazioni sulle stanze vicino alla UC3M Leganés per email o telefono. Videochiamata prima di prenotare.'),
         body, crumbs=C('contact'), h1band=(T(lang,'Ask about a room','Pregunta por una habitación'), T(lang,'Write to us or call and we will reply with availability and a time for a video call.','Escríbenos o llámanos y te responderemos con disponibilidad y una hora para la videollamada.', 'Scrivici o chiamaci e ti risponderemo con la disponibilità e un orario per la videochiamata.')))

    # ---------- LEGAL ----------
    pend = f'<span class="pend" style="background:var(--ochre2);padding:1px 6px;border-radius:4px">{T(lang,"pending","pendiente")}</span>'
    body = f'''<div class="band legal"><div class="wrap"><h2>{T(lang,"Website owner","Titular")}</h2><p>{T(lang,"In compliance with article 10 of Spanish Law 34/2002 (LSSI), the owner of this website is","En cumplimiento del artículo 10 de la Ley 34/2002 (LSSI), el titular de este sitio web es","Ai sensi dell’articolo 10 della legge spagnola 34/2002 (LSSI), il titolare di questo sito è")}:</p>
<p>{TITULAR["name"]} · NIF {TITULAR["nif"]}<br>{T(lang,"Address","Domicilio","Indirizzo")}: {TITULAR["address"]}<br>Email: <a href="mailto:{TITULAR["email"]}">{TITULAR["email"]}</a> · {T(lang,"Phone","Teléfono","Telefono")}: {TITULAR["phone"]}</p>
<h2>{T(lang,"Purpose","Objeto")}</h2><p>{T(lang,"Information for international students at UC3M Leganés, advertising of student rooms in Leganés offered directly by their owners, and of the legal services for students of Cigarrán Abogados, S.L. General information is given in good faith from the public sources cited; check official sources before acting on it.","Información para estudiantes internacionales de la UC3M Leganés, publicidad de habitaciones para estudiantes en Leganés ofrecidas directamente por sus propietarios y de los servicios jurídicos para estudiantes de Cigarrán Abogados, S.L. La información general se ofrece de buena fe a partir de las fuentes públicas citadas; compruébala en las fuentes oficiales antes de actuar.","Informazioni per studenti internazionali della UC3M Leganés, pubblicità di stanze per studenti a Leganés offerte direttamente dai proprietari e dei servizi legali per studenti di Cigarrán Abogados, S.L. Le informazioni generali sono fornite in buona fede a partire dalle fonti pubbliche citate; verificale sulle fonti ufficiali prima di agire.")}</p>
<h2>{T(lang,"Legal services","Servicios jurídicos","Servizi legali")}</h2><p>{T(lang,"The legal services for students are provided by Cigarrán Abogados, S.L., NIF B84520113, registered in the Madrid Commercial Register, volume 22,021, folio 152, sheet M-392574, with the address and email above. Lawyer in charge: Juan José Cigarrán Magán, member of the Madrid Bar Association (ICAM) no. 55074, professional title of abogado obtained in Spain. Professional rules: General Statute of the Spanish Legal Profession (Royal Decree 135/2021) and Code of Ethics of the Spanish Legal Profession, available at","Los servicios jurídicos para estudiantes los presta Cigarrán Abogados, S.L., NIF B84520113, inscrita en el Registro Mercantil de Madrid, tomo 22.021, folio 152, hoja M-392574, con el domicilio y el correo indicados. Abogado responsable: Juan José Cigarrán Magán, colegiado n.º 55074 del Ilustre Colegio de la Abogacía de Madrid (ICAM), título profesional de abogado obtenido en España. Normas profesionales: Estatuto General de la Abogacía Española (Real Decreto 135/2021) y Código Deontológico de la Abogacía Española, disponibles en","I servizi legali per studenti sono prestati da Cigarrán Abogados, S.L., NIF B84520113, iscritta nel Registro delle imprese di Madrid, volume 22.021, foglio 152, scheda M-392574, con l’indirizzo e l’email indicati. Avvocato responsabile: Juan José Cigarrán Magán, iscritto al n. 55074 dell’Ordine degli avvocati di Madrid (ICAM), titolo professionale di abogado conseguito in Spagna. Norme professionali: Statuto generale dell’avvocatura spagnola (Real Decreto 135/2021) e Codice deontologico dell’avvocatura spagnola, disponibili su")} <a href="https://www.abogacia.es/">abogacia.es</a> {T(lang,"and","y","e")} <a href="https://web.icam.es/">icam.es</a>.</p>
<h2>{T(lang,"Intellectual property and links","Propiedad intelectual y enlaces")}</h2><p>{T(lang,"Texts, photos and design belong to the owner unless stated. The site is not affiliated with Universidad Carlos III de Madrid. Links to third-party sites are for information only.","Textos, fotos y diseño pertenecen al titular salvo indicación. El sitio no está vinculado a la Universidad Carlos III de Madrid. Los enlaces a terceros son meramente informativos.")}</p>
<h2>{T(lang,"Law and jurisdiction","Ley y jurisdicción")}</h2><p>{T(lang,"Spanish law. Consumers may go to the courts of their domicile.","Legislación española. Los consumidores pueden acudir a los tribunales de su domicilio.")}</p></div></div>'''
    page('legal', lang, T(lang,'Legal notice','Aviso legal') + ' | ' + SITE['name'], T(lang,'Legal notice of the website.','Aviso legal del sitio web.'), body, crumbs=C('legal'), h1band=(T(lang,'Legal notice','Aviso legal'), ''))
    rows = [(T(lang,'Controller','Responsable'), f'{TITULAR["name"]} · NIF {TITULAR["nif"]} · {TITULAR["address"]} · <a href="mailto:{TITULAR["email"]}">{TITULAR["email"]}</a>'),
            (T(lang,'Purpose','Finalidad'), T(lang,'Answer accommodation enquiries received by email, phone or WhatsApp, arrange video calls and, where appropriate, prepare the rental contract.','Atender las consultas de alojamiento recibidas por correo, teléfono o WhatsApp, concertar videollamadas y, en su caso, preparar el contrato de arrendamiento.','Rispondere alle richieste di alloggio ricevute per email, telefono o WhatsApp, fissare videochiamate e, se del caso, preparare il contratto di locazione.')),
            (T(lang,'Legal services','Servicios jurídicos','Servizi legali'), T(lang,'Enquiries about the legal services for students are handled by Cigarrán Abogados, S.L., NIF B84520113 (same address and email), as controller, to answer them and, if you hire the firm, to provide the service, subject to professional secrecy.','Las consultas sobre los servicios jurídicos para estudiantes las trata Cigarrán Abogados, S.L., NIF B84520113 (mismo domicilio y correo), como responsable, para responderlas y, si contratas, prestar el servicio, con sujeción al secreto profesional.','Le richieste sui servizi legali per studenti sono trattate da Cigarrán Abogados, S.L., NIF B84520113 (stesso indirizzo ed email), come titolare, per rispondere e, se conferisci l’incarico, prestare il servizio, nel rispetto del segreto professionale.')),
            (T(lang,'Legal basis','Base jurídica'), T(lang,'Steps prior to a contract at your request and, if you rent, performance of the contract (art. 6.1.b GDPR); legitimate interest in answering your message (art. 6.1.f); and compliance with legal obligations such as depositing the rental deposit and tax rules (art. 6.1.c).','Medidas precontractuales a petición tuya y, si alquilas, ejecución del contrato (art. 6.1.b RGPD); interés legítimo en responder a tu mensaje (art. 6.1.f), y cumplimiento de obligaciones legales, como el depósito de la fianza y las normas tributarias (art. 6.1.c).','Misure precontrattuali su tua richiesta e, se prendi in affitto, esecuzione del contratto (art. 6.1.b GDPR); legittimo interesse a rispondere al tuo messaggio (art. 6.1.f); adempimento di obblighi di legge, come il deposito della cauzione e le norme fiscali (art. 6.1.c).')),
            (T(lang,'Retention','Conservación'), T(lang,'Enquiries without a contract: up to 12 months. Tenants: for the contract and the legal limitation periods.','Consultas sin contrato: hasta 12 meses. Inquilinos: durante el contrato y los plazos legales de prescripción.')),
            (T(lang,'Recipients','Destinatarios'), T(lang,'No transfers except legal obligations: if you rent, the Community of Madrid (deposit of the rental deposit) and the Spanish Tax Agency. The email provider (Google) and, if you use it, WhatsApp (Meta) process messages as processors or under their own terms, which may involve transfers to the United States covered by the EU-US Data Privacy Framework.','No se ceden datos salvo obligación legal: si alquilas, a la Comunidad de Madrid (depósito de la fianza) y a la Agencia Tributaria. El proveedor de correo (Google) y, si lo usas, WhatsApp (Meta) tratan los mensajes como encargados o según sus condiciones, lo que puede suponer transferencias a Estados Unidos amparadas por el Marco de Privacidad de Datos UE-EE. UU.','Nessuna comunicazione salvo obblighi di legge: se prendi in affitto, alla Comunidad de Madrid (deposito della cauzione) e all’Agenzia delle entrate spagnola. Il fornitore di posta (Google) e, se lo usi, WhatsApp (Meta) trattano i messaggi come responsabili del trattamento o secondo le proprie condizioni, il che può comportare trasferimenti negli Stati Uniti coperti dal Data Privacy Framework UE-USA.')),
            (T(lang,'Are you obliged to give your data?','¿Es obligatorio darnos tus datos?','Sei obbligato a fornire i dati?'), T(lang,'No, but without your contact details we cannot answer you, and without your identification details we cannot sign a rental contract.','No, pero sin tus datos de contacto no podemos responderte y sin tus datos identificativos no se puede firmar el contrato de alquiler.','No, ma senza i tuoi dati di contatto non possiamo risponderti e senza i tuoi dati identificativi non si può firmare il contratto di locazione.')),
            (T(lang,'Website','Sitio web'), T(lang,'Hosted on GitHub Pages, which may log visitors\' IP addresses for security.','Alojado en GitHub Pages, que puede registrar la IP de los visitantes por seguridad.')),
            *([(T(lang,'Visit statistics','Estadísticas de visitas','Statistiche delle visite'), T(lang,'We count visits with GoatCounter (EU-based service) to know which pages and countries interest students. It uses no cookies and stores nothing in your browser; it receives the page, referrer, browser, screen size and an approximate country derived from your IP address, which is not stored. Basis: legitimate interest in improving the site (art. 6.1.f GDPR). Data are kept in aggregated form.','Contamos las visitas con GoatCounter (servicio con sede en la UE) para saber qué páginas y países interesan a los estudiantes. No usa cookies ni guarda nada en tu navegador; recibe la página, la procedencia, el navegador, el tamaño de pantalla y un país aproximado derivado de tu IP, que no se conserva. Base: interés legítimo en mejorar el sitio (art. 6.1.f RGPD). Los datos se conservan de forma agregada.','Contiamo le visite con GoatCounter (servizio con sede nell’UE) per sapere quali pagine e paesi interessano agli studenti. Non usa cookie né salva nulla nel tuo browser; riceve la pagina, la provenienza, il browser, la dimensione dello schermo e un paese approssimativo ricavato dal tuo IP, che non viene conservato. Base: interesse legittimo a migliorare il sito (art. 6.1.f GDPR). I dati sono conservati in forma aggregata.'))] if SITE.get('goatcounter') else []),
            (T(lang,'Rights','Derechos'), T(lang,'Access, rectification, erasure, objection, restriction and portability by email to the controller. You may complain to the Agencia Española de Protección de Datos (aepd.es).','Acceso, rectificación, supresión, oposición, limitación y portabilidad por correo al responsable. Puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).'))]
    body = '<div class="band legal"><div class="wrap"><div class="scroll"><table><tbody>' + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in rows) + '</tbody></table></div></div></div>'
    page('privacy', lang, T(lang,'Privacy policy','Política de privacidad') + ' | ' + SITE['name'], T(lang,'How we handle your data.','Cómo tratamos tus datos.'), body, crumbs=C('privacy'), h1band=(T(lang,'Privacy policy','Política de privacidad'), ''))
    if SITE.get('goatcounter'):
        ck = T(lang,'This website does not use cookies or store anything in your browser, and it has no advertising tools, so no consent banner is needed (LSSI art. 22.2). Fonts and images are served from this website itself, without third-party services. We count visits with GoatCounter, a cookieless statistics service: it does not identify you or follow you across sites (see the privacy policy).','Este sitio no usa cookies ni guarda nada en tu navegador, y no tiene herramientas de publicidad, por lo que no necesita aviso de consentimiento (art. 22.2 LSSI). Las fuentes y las imágenes se sirven desde el propio sitio, sin servicios de terceros. Contamos las visitas con GoatCounter, un servicio de estadísticas sin cookies que no te identifica ni te sigue entre sitios (ver la política de privacidad).','Questo sito non usa cookie né salva nulla nel tuo browser e non ha strumenti pubblicitari, quindi non serve un avviso di consenso (art. 22.2 LSSI). Font e immagini sono serviti dal sito stesso, senza servizi di terzi. Contiamo le visite con GoatCounter, un servizio di statistiche senza cookie che non ti identifica né ti segue tra siti (vedi l’informativa privacy).')
    else:
        ck = T(lang,'This website does not use cookies or store anything in your browser, and it has no analytics or advertising tools, so no consent banner is needed (LSSI art. 22.2). If analytics are added later, they will only load after you accept them.','Este sitio no usa cookies ni guarda nada en tu navegador, y no tiene herramientas de analítica ni publicidad, por lo que no necesita aviso de consentimiento (art. 22.2 LSSI). Si se añadiera analítica, solo se cargaría tras aceptarla.')
    body = '<div class="band legal"><div class="wrap"><p>' + ck + '</p></div></div>'
    page('cookies', lang, T(lang,'Cookie policy','Política de cookies') + ' | ' + SITE['name'], T(lang,'This site uses no cookies.','Este sitio no usa cookies.'), body, crumbs=C('cookies'), h1band=(T(lang,'Cookie policy','Política de cookies'), ''))

    servicios.build(lang, sys.modules[__name__])


def build():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'assets'))
    shutil.copy(os.path.join(HERE, 'base.css'), os.path.join(OUT, 'assets', 'site.css'))
    shutil.copytree(os.path.join(HERE, 'img'), os.path.join(OUT, 'assets', 'img'))
    shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(OUT, 'assets', 'fonts'))
    for l in LANGS: build_lang(l)
    D = SITE['domain']
    # Raíz: idioma por navegador, enlace visible
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{SITE["name"]}</title>
<link rel="canonical" href="{D}/en/">{'<meta name="robots" content="noindex, follow">' if SITE['prelaunch'] else ''}<link rel="alternate" hreflang="en" href="{D}/en/"><link rel="alternate" hreflang="es" href="{D}/es/"><link rel="alternate" hreflang="it" href="{D}/it/"><link rel="alternate" hreflang="x-default" href="{D}/en/">
<script>{{const l=(navigator.language||'').toLowerCase();location.replace(l.startsWith('es')?'/es/':l.startsWith('it')?'/it/':'/en/')}}</script></head>
<body style="font-family:sans-serif;padding:24px"><p><a href="/en/">English</a> · <a href="/es/">Español</a> · <a href="/it/">Italiano</a></p></body></html>''')
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Not found</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/site.css"></head>
<body><div class="band"><div class="wrap"><h1>Page not found · Página no encontrada · Pagina non trovata</h1><p><a class="btn red" href="/en/">English</a> <a class="btn ink" href="/es/">Español</a> <a class="btn ink" href="/it/">Italiano</a></p></div></div></body></html>''')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'''User-agent: *
Allow: /

User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: GPTBot
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: ClaudeBot
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: Bingbot
User-agent: Googlebot
Allow: /

Sitemap: {D}/sitemap.xml
''')
    # sitemap con alternativas
    seen = []
    for k, r in PAGES:
        if r and SAMPLE_ROOMS: continue  # fichas de muestra fuera del sitemap
        if (k, r) not in seen: seen.append((k, r))
    xs = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for k, r in seen:
        for l in LANGS:
            xs.append(f'<url><loc>{D}{url(k,l,r)}</loc><lastmod>{SITE["updated"]}</lastmod>' +
                      ''.join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{D}{url(k,a,r)}"/>' for a in LANGS) +
                      f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{url(k,"en",r)}"/></url>')
    xs.append('</urlset>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(xs))
    # llms.txt
    lines = [f'# {SITE["name"]}', '', '> Practical guide for international and Erasmus students at Universidad Carlos III de Madrid (UC3M), Leganés campus, and rooms in shared flats in Leganés let directly by a local family. Information checked ' + SITE['updated'] + '.', '', '## Guides (English)']
    for k in ['choose', 'safe', 'campus', 'paperwork', 'transport', 'city']:
        lines.append(f'- [{NAVL[k][0]}]({D}{url(k,"en")})')
    lines += ['', '## Legal and administrative services for students (Cigarrán Abogados, Madrid)']
    for k in ['services', 'degree', 'studyvisa', 'after']:
        lines.append(f'- [{NAVL[k][0]}]({D}{url(k,"en")})')
    lines += ['', '## Rooms', f'- [Student rooms near UC3M Leganés]({D}{url("rooms","en")})', '', '## Español']
    for k in ['rooms', 'choose', 'safe', 'campus', 'paperwork', 'services', 'degree', 'studyvisa', 'after', 'transport', 'city']:
        lines.append(f'- [{NAVL[k][1]}]({D}{url(k,"es")})')
    lines += ['', '## Italiano']
    for k in ['rooms', 'choose', 'safe', 'campus', 'paperwork', 'services', 'degree', 'studyvisa', 'after', 'transport', 'city']:
        lines.append(f'- [{NAVL[k][2]}]({D}{url(k,"it")})')
    open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    open(os.path.join(OUT, 'CNAME'), 'w').write(SITE['domain'].replace('https://', '') + '\n')
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    # Clave IndexNow (ver build/indexnow.py)
    from indexnow import KEY
    open(os.path.join(OUT, KEY + '.txt'), 'w').write(KEY)
    print('pages:', len(PAGES) * 1, 'files ok')

if __name__ == '__main__':
    build()
