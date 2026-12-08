# Web Erasmus Leganés

Web estática multipágina (EN/ES) para estudiantes de la UC3M Leganés.

- Fuente: `build/build.py` (datos de habitaciones, contacto y textos).
- Generar: `python3 build/build.py` → escribe `docs/`.
- Publicación: GitHub Pages desde la rama `main`, carpeta `/docs`.
- Habitaciones reales desde el 08/12/2026 (15, en `ROOMS`; fotos en `build/img`, prefijos r88, s37, al2, rt22). `SITE['prelaunch'] = True` añade `noindex` a todo el sitio.

## Disponibilidad de habitaciones
Edita `build/disponibilidad.json`: para cada habitación, la lista de periodos ocupados (`desde`/`hasta`, AAAA-MM-DD). La ficha muestra «Ocupada hasta… / Libre desde…» y un calendario de 18 meses. Después ejecuta `python3 build/build.py` y sube `docs/`.

## Panel privado de habitaciones (hoja de Google)
Si existe `build/panel.json`, sustituye a `disponibilidad.json` para las habitaciones que figuran en él (las demás siguen en `disponibilidad.json`) y fija el precio vigente (tarifa de habitación > tarifa de piso > precio base), los m² y qué habitaciones se publican. Lo escribe la hoja privada «Tinbye · Panel de habitaciones» mediante Apps Script; el código de cada habitación en la hoja (p. ej. `RIO-1`) es el `id` de `ROOMS` en mayúsculas. Cada cambio en `panel.json` dispara `.github/workflows/panel.yml`, que reconstruye `docs/`; también se ejecuta a diario para que «Libre desde» avance. Las habitaciones ocupadas sin fecha de fin no se publican.
