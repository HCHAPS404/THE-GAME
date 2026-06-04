# The Game: Origins

Demo web autocontenida para hackathon.

## Concepto

**The Game: Origins** es una demo 2D de carreras con combate vehicular inspirada en **Rock n' Roll Racing** y **Road Rash**, ambientada en **Bakata 2089**, una Bogotá distópica donde los corredores compiten para sobrevivir.

## Cómo ejecutar

1. Descargar o clonar este repositorio.
2. Abrir `index.html` directamente en Google Chrome.
3. No requiere servidor local, Node.js, frameworks, assets externos ni instalación adicional.

## Controles

| Acción | Tecla |
|---|---|
| Iniciar / Confirmar / Reiniciar | Enter |
| Mover / Seleccionar | A/D o Flechas |
| Acelerar | W o Flecha arriba |
| Frenar | S o Flecha abajo |
| Metralleta | Space |
| Pulso EMP | E |
| Pausa | Escape |

## Mecánicas incluidas

- Menú inicial.
- Selección de personaje.
- Selección de auto.
- Carrera de 90 segundos.
- Metralleta básica.
- Pickup de EMP.
- Pulso EMP con área de efecto.
- Enemigos con vida, ralentización y respawn con estadísticas reducidas.
- Obstáculos.
- HUD con vida, velocidad, tiempo y cargas de EMP.
- Pantalla de victoria/derrota.

## Estructura sugerida

```text
THE-GAME/
├── index.html
├── README.md
├── docs/
│   ├── game-design-brief.md
│   └── hackathon-plan.md
└── assets/
    ├── sprites/
    ├── audio/
    └── ui/
```

## Alcance actual

La versión actual prioriza una demo funcional en navegador sobre arte final. Todos los elementos visuales se dibujan con Canvas 2D.
