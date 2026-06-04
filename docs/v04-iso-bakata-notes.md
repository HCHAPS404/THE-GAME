<<<<<<< C:/Users/jozer/OneDrive/The Game/Platzi-repo/THE-GAME/docs/v04-iso-bakata-notes.md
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
=======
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

## Mapa de imágenes integrado

- `pagina_inicio.jpeg`: pantalla `START`.
- `seleccion_personajes.jpeg`: pantalla `CHARACTER`, con marco dinámico sobre JES/TRISH.
- `seleccion_auto.jpeg`: pantalla `CAR`, con marco dinámico sobre CALLEJERO/BLINDADO.
- `hud.jpeg`: overlay sutil en `drawHUD` durante carrera.
- `tipos_autos.jpeg`: atlas de sprites para jugador y rivales en `RACE`.
<<<<<<< C:/Users/jozer/OneDrive/The Game/Platzi-repo/THE-GAME/docs/v04-iso-bakata-notes.md
- `sprites_imagenes.jpeg`: atlas reservado para proyectiles, pickup EMP, obstáculos y efectos.
- `marco_trabajo.jpeg`: guía visual de paleta/tipografía/efectos.

## Próximo paso recomendado

- Recortar `sprites_imagenes.jpeg` para reemplazar proyectiles, pickup EMP, explosión y pulso EMP.
- Agregar obstáculos físicos en pista usando barrera, escombros y coche civil parado.
- Mantener fallback procedural si una imagen falla.
<<<<<<< C:/Users/jozer/OneDrive/The Game/Platzi-repo/THE-GAME/docs/v04-iso-bakata-notes.md
<<<<<<< C:/Users/jozer/OneDrive/The Game/Platzi-repo/THE-GAME/docs/v04-iso-bakata-notes.md
<<<<<<< C:/Users/jozer/OneDrive/The Game/Platzi-repo/THE-GAME/docs/v04-iso-bakata-notes.md
<<<<<<< C:/Users/jozer/OneDrive/The Game/Platzi-repo/THE-GAME/docs/v04-iso-bakata-notes.md
<<<<<<< C:/Users/jozer/OneDrive/The Game/Platzi-repo/THE-GAME/docs/v04-iso-bakata-notes.md
>>>>>>> C:/Users/jozer/.windsurf/worktrees/THE-GAME/THE-GAME-940019fb/docs/v04-iso-bakata-notes.md
=======
>>>>>>> C:/Users/jozer/.windsurf/worktrees/THE-GAME/THE-GAME-940019fb/docs/v04-iso-bakata-notes.md
=======
>>>>>>> C:/Users/jozer/.windsurf/worktrees/THE-GAME/THE-GAME-940019fb/docs/v04-iso-bakata-notes.md
=======
>>>>>>> C:/Users/jozer/.windsurf/worktrees/THE-GAME/THE-GAME-940019fb/docs/v04-iso-bakata-notes.md
=======
>>>>>>> C:/Users/jozer/.windsurf/worktrees/THE-GAME/THE-GAME-940019fb/docs/v04-iso-bakata-notes.md
=======
>>>>>>> C:/Users/jozer/.windsurf/worktrees/THE-GAME/THE-GAME-940019fb/docs/v04-iso-bakata-notes.md
=======
- `sprites_imagenes.jpeg`: atlas activo para proyectiles, pickup EMP, obstáculos y efectos.
- `marco_trabajo.jpeg`: guía visual de paleta/tipografía/efectos.

## Próximo paso recomendado

- Ajustar con más precisión los recortes del atlas si se regeneran los sprites.
- Balancear cantidad/posición de obstáculos por dificultad.
- Mantener fallback procedural si una imagen falla.

## Jugabilidad integrada

- La metralleta tiene asistencia de apuntado frontal con indicador `LOCK`.
- Los proyectiles corrigen trayectoria suavemente hacia el objetivo bloqueado.
- Los pickups EMP, chispas, explosiones y pulso EMP usan atlas con animación por escala/rotación/alpha.
- La pista incluye obstáculos físicos con colisión y marcadores en minimapa.
>>>>>>> C:/Users/jozer/.windsurf/worktrees/THE-GAME/THE-GAME-940019fb/docs/v04-iso-bakata-notes.md
