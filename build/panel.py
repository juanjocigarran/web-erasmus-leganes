"""Datos del panel privado (hoja de Google) exportados a build/panel.json.

La hoja «Tinbye · Panel de habitaciones» publica aquí solo datos públicos:
códigos, m², precios base, tarifas por temporada y periodos ocupados.
Si panel.json no existe, la web sigue usando disponibilidad.json y los
precios de build.py.
"""
import json, os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, 'panel.json')
SIN_FIN = '2099-12-31'  # ocupación sin fecha de fin


def load():
    if not os.path.exists(PATH):
        return None
    with open(PATH, encoding='utf-8') as f:
        return json.load(f)


def availability(data):
    """{codigo: [{'desde', 'hasta'}]} con el formato de disponibilidad.json."""
    out = {}
    for o in data.get('ocupacion', []):
        out.setdefault(o['habitacion'].lower(), []).append(
            {'desde': o['desde'], 'hasta': o.get('hasta') or SIN_FIN})
    return out


def seasons(data, code, flat):
    """Tarifas que aplican a una habitación (por código o por piso), ordenadas."""
    code, flat = code.upper(), (flat or '').upper()
    return sorted((t for t in data.get('tarifas', []) if t['aplica'].upper() in (code, flat)),
                  key=lambda t: t['desde'])


def price_on(data, code, flat, base, day):
    """Precio mensual vigente en una fecha: tarifa de habitación > tarifa de piso > base."""
    d = day.isoformat()
    hit = [t for t in seasons(data, code, flat) if t['desde'] <= d <= t['hasta']]
    hit.sort(key=lambda t: t['aplica'].upper() != code.upper())
    return hit[0]['precio'] if hit else base


def generated(data):
    return date.fromisoformat(data['generado'][:10])
