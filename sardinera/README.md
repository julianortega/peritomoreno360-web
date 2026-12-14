# Web de La Sardinera

Web estática de la marca, hecha igual que la de Bestial (`bestial/`): HTML + CSS + un JS pequeño, sin servidor.
Colores y tipografías del manual de marca (Brand Identity v3): azul sardinero #0D4765, rojo Mahou #C8102E, arena #F7F2E5; Amarante para títulos y Poppins para texto.

## Cambiar datos
Todo está en el bloque `CONFIG` al principio de `tools/build.py`: dominio, teléfono, correo, Instagram, sociedad titular, fecha de apertura, horario y datos del local.
La carta sale de `tools/fd_carta_maj.tsv`: la carta de sala del TPV de Majadahonda en Flight Director (categoría, subcategoría, nombre, descripción, precio, orden). `tools/carta.py` la ordena en secciones.

Después: `python3 sardinera/tools/build.py` y sube los cambios.

## Publicarla en Vercel
1. Vercel → Add New → Project → este repositorio. Root Directory: `sardinera`. Framework: Other. Deploy.
2. Cuando haya dominio: Settings → Domains, y ponerlo en `DOMINIO` (genera canonical y sitemap).

## Pendiente
- Teléfono público del local (`TELEFONO`, ahora vacío: se enseña el correo e Instagram).
- Enlace exacto de la ficha de Google Maps (`MAPS_URL`) cuando esté verificada.
- Pedidos online (segunda fase): poner `PEDIDOS_ONLINE = True`.
- Quitar `AVISO` (inauguración 18/12) después de la inauguración.
