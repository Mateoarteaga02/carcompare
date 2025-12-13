Scrapers
--------

Este paquete contiene implementaciones iniciales de scrapers.

- `milanuncios` y `autoscout24` tienen implementaciones de ejemplo que intentan
  hacer peticiones HTTP simples y parsear con BeautifulSoup.

Notas:
- Muchas webs usan JavaScript o protecciones anti-scraping. Para producción se recomienda
  usar Playwright/selenium con rotación de proxies y respetar `robots.txt` y TOS.
- Añade más scrapers registrando nuevas clases en `factory.py`.
