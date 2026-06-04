# v0.4 — Iso Bakata Integration Notes

## Base tomada del prototipo UI

Del archivo `bakata_2089_ui_components.html` se reutilizó conceptualmente:

- Paleta Bakata 2089.
- HUD superior.
- Estados de selección de personaje y auto.
- Mensajes de daño y EMP.
- Pantallas finales.
- Estética CRT/glitch.
- Autos y personajes como inspiración SVG/procedural.

## Decisiones de estabilidad

1. No se usa Google Fonts para evitar dependencia externa.
2. No se cargan imágenes externas.
3. Los autos se dibujan por Canvas como fallback procedural.
4. Todo el código está dentro de `index.html`.
5. Hay control defensivo de errores de render/update.
6. La demo corre con doble clic en Chrome.

## Próximo paso recomendado

Cuando los assets reales estén en GitHub:

- moverlos a `assets/cars`, `assets/characters`, `assets/track`, `assets/ui`;
- agregar `loadImageSafe`;
- reemplazar autos procedurales por sprites isométricos;
- mantener fallback procedural si una imagen falla.
