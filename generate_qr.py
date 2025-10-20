#!/usr/bin/env python3
# Script simple para generar QRs PNG para las páginas del kit.
# Requiere: pip install qrcode[pil]

import qrcode
from pathlib import Path

pages = {
    "stilson-001": "https://TU_DOMINIO_O_RUTA/stilson-001.html",
    "llave-002": "https://TU_DOMINIO_O_RUTA/llave-002.html",
    "martillo-003": "https://TU_DOMINIO_O_RUTA/martillo-003.html"
}

outdir = Path("qrs")
outdir.mkdir(exist_ok=True)

for key, url in pages.items():
    img = qrcode.make(url)
    out = outdir / f"{key}.png"
    img.save(out)
    print("Generado:", out)
print("Listo. Reemplaza las URLs por tus URLs reales antes de ejecutar.")
