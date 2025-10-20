# Kit básico de QRs — Instrucciones

Archivos incluidos:
- index.html: índice con enlaces.
- stilson-001.html, llave-002.html, martillo-003.html: páginas listas para cada herramienta.
- generate_qr.py: script opcional para generar códigos QR localmente (requiere instalar `qrcode[pil]`).
- README.md: este archivo.

Pasos rápidos para probar (modo fácil):
1. Copiá la carpeta en tu PC o subila a un hosting estático.
2. Abre `index.html` en el navegador. Hacé click en cualquiera de las herramientas.
3. Generá el QR con la URL pública que obtengas (ej: https://tu-dominio/qr_toolkit/stilson-001.html) usando un generador online.

Hosting en la web (recomendado para uso real):
- Subí todo a GitHub y activá GitHub Pages, o subí la carpeta a Netlify/Drive/hosting que sirva archivos estáticos.
- La URL será algo como `https://tu-usuario.github.io/qr_toolkit/stilson-001.html`.
- Generá códigos QR con esa URL y pegala en la herramienta.

Generar QR local con Python (opcional):
- Instala: `pip install qrcode[pil]`
- Editá `generate_qr.py` y reemplazá las URLs por las tuyas.
- Ejecuta: `python generate_qr.py`
- Esto creará archivos PNG con los QRs en la carpeta `qrs/`.

Notas:
- Para arrancar rápido, usá un generador online (goqr.me) y pegá la URL pública.
- Si el celular no tiene internet, podés pegar un instructivo con el ID y llamar a recepción.
