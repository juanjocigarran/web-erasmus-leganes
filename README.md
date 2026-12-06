# Web Erasmus Leganés

Web estática multipágina (EN/ES) para estudiantes de la UC3M Leganés.

- Fuente: `build/build.py` (datos de habitaciones, contacto y textos).
- Generar: `python3 build/build.py` → escribe `docs/`.
- Publicación: GitHub Pages desde la rama `main`, carpeta `/docs`.
- `SITE['prelaunch'] = True` añade `noindex` mientras las habitaciones sean de muestra.
