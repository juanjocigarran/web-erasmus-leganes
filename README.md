# Web Erasmus Leganés

Web estática multipágina (EN/ES) para estudiantes de la UC3M Leganés.

- Fuente: `build/build.py` (datos de habitaciones, contacto y textos).
- Generar: `python3 build/build.py` → escribe `docs/`.
- Publicación: GitHub Pages desde la rama `main`, carpeta `/docs`.
- `SITE['prelaunch'] = True` añade `noindex` mientras las habitaciones sean de muestra.

## Disponibilidad de habitaciones
Edita `build/disponibilidad.json`: para cada habitación, la lista de periodos ocupados (`desde`/`hasta`, AAAA-MM-DD). La ficha muestra «Ocupada hasta… / Libre desde…» y un calendario de 18 meses. Después ejecuta `python3 build/build.py` y sube `docs/`.
