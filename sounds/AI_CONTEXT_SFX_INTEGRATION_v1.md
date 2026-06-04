<ai_context>

<meta>
project: THE GAME: ORIGINS — SFX Integration
version: v1.0
date: 2026-06-03
status: active
lang_doc: ES+EN(code)
files:
  source:  index.html          (juego completo — 2381 líneas)
  sfx:     sfx_bakata2089.js   (motor SFX nuevo — 695 líneas)
  music:   music_bakata2089.js (motor BGM — 697 líneas)
</meta>

<role>
act_as: Senior Web Audio API Engineer + JS Integration Specialist
scope: Reemplazar el bloque de audio legacy de index.html con sfx_bakata2089.js
       y actualizar 4 llamadas playSFX() del countdown WOW. Sin tocar nada más.
depth: no-basics
lang_out: ES+EN(code)
</role>

<project>
name: THE GAME: ORIGINS / Bakata 2089
type: single-file HTML5 Canvas game (vanilla JS, Web Audio API)
objective: Integrar sfx_bakata2089.js en index.html — reemplazar audio legacy,
           mantener 100% de compatibilidad con todas las llamadas playSFX() existentes.

stack:
  runtime  → Chrome (file:// protocol, sin servidor)
  audio    → Web Audio API nativa (AudioContext)
  graphics → Canvas 2D API
  code     → vanilla JS ES6+ / 'use strict' / requestAnimationFrame loop

constraints:
  - El entregable FINAL sigue siendo UN SOLO archivo index.html autocontenido
  - NUNCA usar fetch(), import(), require() ni src= externos
  - NUNCA romper el gameLoop ni el resetGame()
  - audioCtx ya existe como variable global — no redeclarar
  - bgmStarted ya existe como variable global — sfx_bakata2089.js NO la usa → no hay conflicto
  - startBGM() y stopBGM() SON reemplazadas solo si se integra music_bakata2089.js
    Para esta tarea (solo SFX), startBGM() y stopBGM() legacy se CONSERVAN
  - No modificar ninguna lógica de gameplay, colisiones, render ni input
</project>

<user>
name: Nicolas
role: Process Engineer / Hackathon developer
expertise:
  JS-vanilla     → mid
  Web-Audio-API  → beginner
  HTML5-Canvas   → advanced
comms: directo | sin advertencias genéricas | pasos exactos con líneas
</user>

<!-- ============================================================ -->
<!-- MAPA DE AUDIO LEGACY EN index.html (estado actual)          -->
<!-- ============================================================ -->

<current_audio_state>
BLOQUE A — Variables legacy (mantener, no tocar):
  línea 156: let audioCtx = null;
  línea 159: let bgmStarted = false;

BLOQUE B — Funciones legacy a ELIMINAR (rango exacto):
  líneas 955–986: playBeep() + const SFX={...} + function playSFX()

BLOQUE C — BGM legacy a CONSERVAR (no tocar en esta tarea):
  líneas 988–1008: NOTAS_BGM + bgmIdx + bgmIntervalId + startBGM() + stopBGM()

BLOQUE D — initAudio() a CONSERVAR (no tocar):
  líneas 950–953: function initAudio() { ... }

BLOQUE E — Llamadas playSFX() existentes (compatibles sin cambios):
  línea  272: playSFX('impacto')            → Player.recibirDanio()
  línea  365: playSFX('explosion')          → Enemy.morir()
  línea  692: playSFX('disparo')            → dispararMetralleta()
  línea  699: playSFX('emp')               → activarEMP()
  línea  770: playSFX('impactoEnemigo')    → chequearColisiones() bala→enemigo
  línea  804: playSFX('pickup')            → chequearColisiones() jugador→pickup
  líneas 1017-1025: playSFX('select') x3, playSFX('confirm') x2  → keydown handler
  línea 1068: playSFX('win')              → terminarCarrera(true)
  línea 1069: playSFX('lose')             → terminarCarrera(false)

BLOQUE F — Llamadas de countdown a ACTUALIZAR (4 líneas):
  línea 1082: playSFX('confirm')  →  playSFX('countdown3')
  línea 1083: playSFX('confirm')  →  playSFX('countdown2')
  línea 1084: playSFX('confirm')  →  playSFX('countdown1')
  línea 1085: playSFX('win')      →  playSFX('countdownGo')
</current_audio_state>

<!-- ============================================================ -->
<!-- SCOPE: TAREA DE INTEGRACIÓN                                  -->
<!-- ============================================================ -->

<scope>
phase: 1 — SFX Drop-in Integration
phase_goal: index.html con sfx_bakata2089.js embebido, sin errores de consola,
            todos los efectos audibles en Chrome con doble clic.

active_tasks:
  - T1: Eliminar BLOQUE B (líneas 955–986) de index.html
  - T2: Insertar contenido de sfx_bakata2089.js en ese mismo punto
  - T3: Actualizar BLOQUE F (4 líneas de countdown)
  - T4: Verificar que no hay duplicados de función ni variable
  - T5: Test checklist antes de entregar

blocked_by:
  - Ninguno — toda la información está en este documento

out_of_scope:
  - Integración de music_bakata2089.js (tarea separada, phase 2)
  - Modificar gameplay, colisiones, render, HUD
  - Agregar nuevos efectos no definidos en sfx_bakata2089.js
  - Cambiar la estructura de un solo archivo
</scope>

<!-- ============================================================ -->
<!-- INSTRUCCIONES DE INTEGRACIÓN — PASO A PASO                  -->
<!-- ============================================================ -->

<integration_steps>

PASO 1 — ELIMINAR el bloque legacy (líneas 955–986)
  Borrar exactamente estas líneas (inclusive):
  ┌─────────────────────────────────────────────────────────────┐
  │ function playBeep(freq, vol, type, dur) {                   │
  │   ...                                                       │
  │ }                                                           │
  │                                                             │
  │ const SFX = {                                               │
  │   disparo:   ...                                            │
  │   ...                                                       │
  │ };                                                          │
  │                                                             │
  │ function playSFX(nombre) {                                  │
  │   if (SFX[nombre]) SFX[nombre]();                          │
  │ }                                                           │
  └─────────────────────────────────────────────────────────────┘
  Límite superior: línea que empieza con "function playBeep"
  Límite inferior: línea que termina con "}" después de playSFX

PASO 2 — INSERTAR sfx_bakata2089.js en el hueco creado
  Pegar TODO el contenido del archivo sfx_bakata2089.js
  exactamente donde estaba el bloque eliminado.
  El punto de inserción queda entre:
    ... (fin de initAudio, línea 953)   ← línea anterior
    [CONTENIDO DE sfx_bakata2089.js]    ← insertar aquí
    // BGM chiptune loop ...            ← línea siguiente (988 original)

  NOTA: sfx_bakata2089.js ya incluye playBeep() como wrapper de
  compatibilidad. No agregar ni quitar nada del contenido del archivo.

PASO 3 — ACTUALIZAR las 4 líneas de countdown
  Buscar el bloque (función update(), sección countdown WOW C):

  ANTES:
    if (countdownState.fase === 0) playSFX('confirm');
    if (countdownState.fase === 1) playSFX('confirm');
    if (countdownState.fase === 2) playSFX('confirm');
    if (countdownState.fase === 3) { playSFX('win'); }

  DESPUÉS:
    if (countdownState.fase === 0) playSFX('countdown3');
    if (countdownState.fase === 1) playSFX('countdown2');
    if (countdownState.fase === 2) playSFX('countdown1');
    if (countdownState.fase === 3) { playSFX('countdownGo'); }

  Cambio exacto: solo los strings entre comillas simples.
  No modificar la estructura if/else ni el bloque que los rodea.

PASO 4 — VERIFICACIÓN pre-entrega (ejecutar antes de cerrar)
  Abrir Chrome → doble clic en index.html → F12 → Console
  Cheklist:
  [ ] Consola limpia (cero errores al abrir)
  [ ] START screen carga sin errores
  [ ] Presionar Enter → CHARACTER_SELECT → se escucha 'confirm' (acorde SNES)
  [ ] Navegar con A/D → se escucha 'select' (2 tonos cortos)
  [ ] Confirmar personaje → CAR_SELECT → se escucha 'confirm'
  [ ] Confirmar auto → empieza countdown → "3" suena grave con bombazo
  [ ] "2" suena más tenso, "1" con eco eléctrico, "¡BAKATA!" explosión total
  [ ] Durante carrera: Space → crack metálico de bala
  [ ] Bala impacta enemigo → golpe con distorsión
  [ ] Colisión jugador-enemigo → golpe sordo con peso
  [ ] Recoger EMP → arpeggio ascendente
  [ ] Activar EMP (E) → zumbido eléctrico expansivo con eco
  [ ] Destruir enemigo → explosión 6 capas (sub-bajo + debris + eco)
  [ ] Sobrevivir 90s → fanfarria de victoria (Bb mayor ascendente)
  [ ] Vida llega a 0 → caída cromática + nota Bb grave sostenida
  [ ] Botón REINICIAR → no errores, estado limpio, audio funciona en nueva partida

</integration_steps>

<!-- ============================================================ -->
<!-- MAPA DE EFECTOS — referencia rápida de nombres              -->
<!-- ============================================================ -->

<sfx_catalog>
COMBATE:
  'disparo'          → metralleta (pulse 920Hz + click + ruido)
  'ráfaga'           → disparo sostenido (slide + ruido)
  'impactoEnemigo'   → bala golpea enemigo (distorsión + slide 320→80Hz)
  'impacto'          → colisión del jugador (slide sawtooth + peso)
  'rebote'           → choque leve (slide suave)

EXPLOSIONES:
  'explosion'        → destrucción de enemigo (6 capas + eco)
  'explosionGrande'  → choque frontal masivo (8 capas)
  'explosiónCadena'  → combo destrucciones (3 detonaciones escalonadas)

ARMAS:
  'emp'              → pulso EMP (zumbido eléctrico + chirp + estática)
  'empCarga'         → recoger núcleo EMP (arpeggio + chispa)

GAMEPLAY:
  'pickup'           → recoger ítem (arpeggio SNES 4 notas)
  'nitro'            → turbo/nitro (rugido motor + turbina)
  'colision'         → obstáculo (golpe metal + crujido)
  'derrapaje'        → neumáticos (chirrido sostenido)
  'turboArranque'    → motor arrancando (slide bajo→alto)

UI:
  'select'           → cursor menú (2 tonos square)
  'confirm'          → Enter/confirmar (acorde SNES 4 notas)
  'error'            → acción inválida (descenso square)

MOMENTOS WOW:
  'countdown3'       → "3" (bombazo grave rojo)
  'countdown2'       → "2" (bombazo + semitono más alto)
  'countdown1'       → "1" (tensión máxima + eco eléctrico)
  'countdownGo'      → "¡BAKATA!" (5 capas — explosión total de salida)
  'nivelUp'          → subida de nivel (fanfarria RPG ascendente)
  'combo'            → COMBO x2 (doble golpe + acorde distorsionado)
  'win'              → CLASIFICASTE (fanfarria Bb mayor, 7 notas, eco Monserrate)
  'lose'             → BAKATA NO PERDONA (caída cromática + Bb grave)
  'clasificaste'     → versión corta de win (4 notas + shimmer)
  'bakataNoPerdona'  → versión corta de lose (slide + ruido)
</sfx_catalog>

<!-- ============================================================ -->
<!-- ERRORES FRECUENTES Y CÓMO RESOLVERLOS                       -->
<!-- ============================================================ -->

<error_catalog>
ERROR-SFX-01:
  síntoma: "Cannot read properties of null (reading 'createOscillator')"
  causa:   audioCtx es null — el usuario no interactuó antes de llamar playSFX
  fix:     Verificar que initAudio() se llama dentro del keydown listener.
           La función initAudio() en línea 950 del index.html ya lo hace.
           No mover ni reemplazar initAudio().

ERROR-SFX-02:
  síntoma: "Uncaught SyntaxError" al abrir Chrome
  causa:   Pegado incompleto — falta cierre de función o llave
  fix:     Verificar que el bloque pegado empieza con el comentario del archivo
           y termina con "// FIN DEL ENGINE — sfx_bakata2089.js"

ERROR-SFX-03:
  síntoma: "SFX is not defined" o "playSFX is not defined"
  causa:   El bloque legacy fue borrado pero sfx_bakata2089.js no fue insertado,
           o fue insertado fuera del bloque <script>
  fix:     Todo el contenido de sfx_bakata2089.js debe estar dentro del mismo
           <script> tag donde está el resto del código JS del juego.

ERROR-SFX-04:
  síntoma: El countdown suena con "confirm" genérico en lugar de bombazo
  causa:   PASO 3 no fue aplicado (las 4 líneas de countdown no fueron actualizadas)
  fix:     Buscar las líneas con countdownState.fase === 0/1/2/3 y aplicar PASO 3.

ERROR-SFX-05:
  síntoma: "playBeep is not defined" (si otro módulo lo llama)
  causa:   sfx_bakata2089.js incluye playBeep() como wrapper — si fue omitido
  fix:     sfx_bakata2089.js incluye playBeep() en líneas 197-201 del archivo.
           No se necesita hacer nada extra. Verificar que no fue borrado al pegar.

ERROR-SFX-06:
  síntoma: Audio duplicado — un efecto suena dos veces
  causa:   El bloque legacy SFX no fue borrado completamente antes de insertar el nuevo
  fix:     Buscar si existe "const SFX = {" más de una vez en el archivo.
           Si hay dos, borrar el que tiene playBeep() sin los helpers _osc/_noise/_slide.

ERROR-SFX-07:
  síntoma: "AudioContext was not allowed to start"
  causa:   Chrome bloquea AudioContext creado antes de interacción del usuario
  fix:     No mover ni llamar initAudio() fuera del keydown/click handler.
           sfx_bakata2089.js usa _getMaster() que verifica audioCtx antes de usarlo.
</error_catalog>

<!-- ============================================================ -->
<!-- INTEGRACIÓN FUTURA — PHASE 2: music_bakata2089.js           -->
<!-- ============================================================ -->

<phase2_preview>
status: out_of_scope para esta tarea
trigger: cuando se decida integrar music_bakata2089.js

acciones_adicionales_requeridas:
  - Eliminar BLOQUE C (líneas 988-1008 originales):
      NOTAS_BGM + bgmIdx + bgmIntervalId + startBGM() + stopBGM() legacy
  - Insertar contenido de music_bakata2089.js en ese punto
  - music_bakata2089.js provee sus propias startBGM() y stopBGM()
  - Todas las llamadas startBGM()/stopBGM() del juego funcionan sin cambios
  - Verificar que bgmStarted sigue siendo accesible (var global línea 159)

conflictos_conocidos: ninguno — los dos motores usan audioCtx compartido
                      pero nodos de ganancia independientes
</phase2_preview>

<session_log>
| Fecha      | Tipo      | Completado                                      | Pendiente              |
|------------|-----------|-------------------------------------------------|------------------------|
| 2026-06-03 | kickoff   | index.html + portada Bakata + sfx_bakata2089.js | Integración SFX        |
| 2026-06-03 | feature   | music_bakata2089.js generado                    | Integración BGM        |
| 2026-06-03 | guide     | AI_CONTEXT_SFX_INTEGRATION_v1.md               | Ejecutar integración   |
</session_log>

</ai_context>
