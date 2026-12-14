# Chat UX — fragmento destacado y caja más ancha

Refinement de la UI actual (soft-UI pastel + fondo ASCII). Sin fuentes
externas (CSP `default-src 'self'`). Sin librerías nuevas.

## Tokens reutilizados (`client/src/styles.css`)

| Token | Uso |
|-------|-----|
| `--ink` `#1a3344` | Texto principal |
| `--muted` `#3d5a6c` | Ruta corta, avisos, secundario |
| `--navy` `#1e4458` | Títulos, botones |
| `--cyan` `#2eb0c9` | Foco, borde izquierdo del fragmento principal (3 px, pedido del brief) |
| `--neu` / `--neu-hi` / `--neu-muted` | Superficies translúcidas |
| `--neu-raised` / `--neu-raised-sm` / `--neu-inset*` | Relieve neumórfico |
| `--blur` `14px` | Backdrop de la hoja |
| `system-ui, Segoe UI` | Tipografía (sin webfonts) |

## Escala tipográfica de la tarjeta de fragmento

| Elemento | Tamaño | Interlineado | Peso |
|----------|--------|--------------|------|
| `ruta_corta` (+ pág.) | 12–13 px | 1.35 | regular, `--muted` |
| `extracto` / cuerpo | 15–16 px | ~1.55 | regular; medida ~70 ch |
| Acciones | ≥ 14 px | — | botones ≥ 44 px alto (táctil) |
| Título panel guía | 18–20 px | 1.25 | semibold navy |

## Ancho / alto por breakpoint

| Viewport | `.hoja` | Scroll |
|----------|---------|--------|
| 360×740, 390×844 | `min(1120px, 100%)` con margen `clamp(12px, 3vw, 32px)` + `safe-area-inset-*` | Sin scroll horizontal; scroll solo en lista de mensajes |
| 1280×800 | Ancho ≥ 1000 px; `max-height: calc(100dvh - 2*margen)` | Página sin scroll; mensajes sí |
| 1920×1080 | Ancho entre 1100 y 1200 px | Igual |

Modo chat: se quita el `min-height`/`max-height` de pantalla completa
actual; la hoja crece con el contenido hasta el tope y solo `.chat` hace
scroll. Compositor sticky abajo.

## Bocetos ASCII

### Chat vacío (proyecto elegido)

```
┌──────────────────── hoja (~1120 max) ────────────────────┐
│ Asistente de proyectos                    [modo][proy]   │
│ Descripción en una línea…                 [chip][chip]→  │
│                                                          │
│ ┌──────────────── compositor sticky ───────────────────┐ │
│ │ ¿cómo cargo un trabajo nuevo?              [Enviar]  │ │
│ └──────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

### Respuesta en Fragmentos

```
│ vos: ¿cómo agrego un cliente?                            │
│                                                          │
│ ┌▌ fragmento principal (borde cian 3px) ───────────────┐ │
│ │ Tareas › Cómo agrego un cliente · pág. 15            │ │
│ │                                                      │ │
│ │ Extracto legible (~320 chars, sin breadcrumb)…       │ │
│ │                                                      │ │
│ │ [Ver fragmento completo]  [Ver en la guía]           │ │
│ └──────────────────────────────────────────────────────┘ │
│ ▶ Ver 4 fragmentos más                                   │
```

### Panel «Ver en la guía»

```
│ ┌─ guía (debajo / derecha ≥ ~1100) ────────────────────┐ │
│ │ Título sección                          [Cerrar]     │ │
│ │ texto completo de la sección…                        │ │
│ │ [Sección anterior] [Sección siguiente]               │ │
│ │ [Abrir el PDF en la pág. N]  (si hay url PDF)        │ │
│ └──────────────────────────────────────────────────────┘ │
```

## Comportamientos clave

1. Primer hit = fragmento destacado; ranking intacto.
2. Resto en `<details>` cerrado; en sintética, «Fuentes (N)» plegado.
3. Cambio de proyecto con mensajes → abort + vaciar + aviso status.
4. Motion ≤ 180 ms; `prefers-reduced-motion: reduce` sin animación.
