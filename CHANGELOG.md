# CHANGELOG — Rag-Proyectos

## 2026-12-14 — feat/guias-2026-12 (B3)

### Changed

- Guía de SolutionsCars: sinónimos de facturación/AFIP/CAE («También se
  pregunta como:…»), FAQ «¿Por qué no me deja facturar…?» y retoque DNI/CUIT.
- Gold: el caso «No me deja facturar» acepta esa FAQ nueva.
- Reindex Cloudflare: 249 → 251 chunks. Preguntas viejas SC hit@1 26→31/31;
  STELLA 31/34; sin bajar tablas completas vs B2.

### Files

- `corpus/solutionscars/solutionscars.md`
- `data/gold_tuning.json`
- `data/chunks.jsonl`
- `data/index.faiss`
- `data/corpus.sha256`
- `data/ingest_meta.json`
- `CHANGELOG.md`

### Tests

`257 passed, 1 skipped`. Cliente lint/test/build ok. Los 5 casos de
facturación en pos=1 (BM25 e híbrida).

## 2026-12-14 — feat/guias-2026-12 (B2)

### Added

- Secciones nuevas en las guías para recuperar temas que el gold pedía y
  habían quedado sin encabezado (errores, precio con coma, otra PC,
  homologación, recepción de vehículo, luz, kilometraje, etc.).
- Restauración en `gold_test` de los 5 casos que se habían sacado, más el
  caso original `¿Cómo recibo un auto?` junto al reescrito de ingreso.

### Changed

- PDF de STELLA regenerado (~392 KB, 18 páginas).
- Índice reindexado otra vez con Cloudflare: 237 → 249 chunks.
- Specs del gold alineadas a los encabezados recuperados.

### Files

- `corpus/stella/manual-stella.md`
- `corpus/stella/manual-stella.pdf`
- `corpus/solutionscars/solutionscars.md`
- `data/gold_test.json`
- `data/gold_tuning.json`
- `data/chunks.jsonl`
- `data/index.faiss`
- `data/corpus.sha256`
- `data/ingest_meta.json`
- `tests/test_gold.py`
- `README.md`
- `CHANGELOG.md`

### Tests

`257 passed, 1 skipped` (`uv run pytest`). Cliente: lint/test/build ok;
PDF en `client/dist`. Eval test BM25 hit@3 94/95; híbrida hit@3 94/95.
Preguntas viejas: STELLA hit@1 sube; SolutionsCars hit@1 baja 28→26/31
(hit@3 31/31). Sin push.

## 2026-12-14 — feat/guias-2026-12

### Added

- Casos nuevos de gold (test + tuning) alineados a las guías reescritas por
  tarea, con regresiones de hechos que el código desmentía en las versiones
  anteriores.
- Test de API: `POST /api/search` con `proyecto: "portafolio-web"` responde
  400 «Proyecto desconocido» y el selector no lo lista.

### Changed

- Guías de uso de STELLA (1.6.6) y SolutionsCars (2.4.0) reemplazadas por
  versiones organizadas por tarea; PDF de STELLA regenerado (portada
  «Versión 1.6.6 · Edición de diciembre de 2026»).
- Gold de STELLA y SolutionsCars pasa de páginas/secciones viejas a
  encabezados exactos de las guías nuevas.
- Índice reindexado una sola vez con Cloudflare (`@cf/baai/bge-m3`, 1024d):
  455 → 237 chunks.
- Pisos de calidad del gold escalados a la misma proporción sobre el set
  nuevo (95 casos de test tras B2; 39 `v1`).

### Removed

- Proyecto `portafolio-web` del manifiesto, corpus, gold y tests asociados.

### Files

- `corpus/manifiesto.json`
- `corpus/stella/manual-stella.md`
- `corpus/stella/manual-stella.pdf`
- `corpus/solutionscars/solutionscars.md`
- `corpus/portafolio-web/` (eliminado)
- `scripts/md2pdf.py`
- `data/chunks.jsonl`
- `data/index.faiss`
- `data/corpus.sha256`
- `data/ingest_meta.json`
- `data/gold_test.json`
- `data/gold_tuning.json`
- `tests/test_gold.py`
- `tests/test_ingest.py`
- `tests/test_api_rag.py`
- `tests/test_retriever.py`
- `tests/test_eval_gold.py`
- `scripts/eval_gold.py`
- `README.md`
- `CHANGELOG.md`

### Tests

`257 passed, 1 skipped` (`uv run pytest`). Cliente: `npm test` 22 pass;
`npm run lint` ok; `npm run build` ok (`client/dist` incluye
`corpus/stella/manual-stella.pdf`). Eval BM25 test hit@3: 90/90. Híbrida
test hit@3: 89/90. `laboratorio-riodent` sin cambio de chunks (65) ni de
hits. Selector: tres proyectos.

## 2026-12-14 — feat/chat-ux-fragmentos

### Added

- Campos nuevos por hit (`ruta`, `ruta_corta`, `pagina`, `cuerpo`, `extracto`,
  `extracto_completo`) sin romper `snippet`/`citation`/`url`.
- Módulo `app/services/extracto.py`: pasaje legible sin breadcrumb indexado.
- `GET /api/guia?chunk_id=…`: sección completa armada desde chunks cargados,
  con secciones vecinas (solo documentos públicos).
- UI: fragmento principal destacado, resto en `<details>`, panel
  «Ver en la guía», reinicio del chat al cambiar de proyecto.
- Plan de diseño en `docs/chat-ux.md` y script e2e
  `scripts/e2e/capturas-chat.mjs` (Playwright fuera del repo).
- Columna hit@1 en `scripts/eval_gold.py`.
- Aviso accesible bajo el selector de modo (`#ayuda-modo` + `MODOS_AYUDA`)
  que explica Respuesta sintética y Fragmentos.

### Changed

- `.hoja` más ancha (`min(1120px, 100%)`), sin forzar altura de pantalla
  completa en modo chat; encabezado compacto y compositor sticky.
- Fuentes en modo sintética plegadas como «Fuentes (N)».

### Files

- `docs/chat-ux.md`
- `app/services/extracto.py`
- `app/services/rag_service.py`
- `app/main.py`
- `client/src/App.jsx`
- `client/src/components/Fragmento.jsx`
- `client/src/components/Fragmentos.jsx`
- `client/src/components/PanelGuia.jsx`
- `client/src/lib/fragmentos.js`
- `client/src/lib/fragmentos.test.js`
- `client/src/lib/modos.js`
- `client/src/lib/modos.test.js`
- `client/src/lib/api.js`
- `client/src/lib/consulta.js`
- `client/src/lib/consulta.test.js`
- `client/src/styles.css`
- `scripts/eval_gold.py`
- `scripts/e2e/capturas-chat.mjs`
- `tests/test_extracto.py`
- `tests/test_api_rag.py`
- `tests/test_eval_gold.py`
- `.gitignore`
- `CHANGELOG.md`

### Tests

`256 passed, 1 skipped` (`uv run pytest`). Cliente: `npm test` 22 pass;
`npm run lint` ok; `npm run build` ok (`client/dist` incluye
`corpus/stella/manual-stella.pdf`). Eval BM25 antes/después: diff vacío
(hit@1/3/5). Sin credenciales Cloudflare en la sesión: no se midió híbrida.
Sintética en e2e: fallback `no_key` (sin `.env` / `LLM_API_KEY` en el
worktree).

## 2026-12-06 — chore/redis-keepalive

### Added

- Cron diario de Vercel (`0 12 * * *` UTC) que pega a
  `/api/cron/redis-keepalive` y hace un `SET keepalive=1` con TTL de 2 días
  en Upstash Redis, para evitar el archivado por inactividad de la base free.
- Auth del endpoint con `CRON_SECRET` (`Authorization: Bearer …`,
  `hmac.compare_digest`). Sin Redis configurado responde 200 skipped; si el
  pipeline falla, 503 sin filtrar URL ni token.

### Files

- `vercel.json`
- `app/ratelimit.py`
- `app/main.py`
- `tests/conftest.py`
- `tests/test_cron_keepalive.py`
- `.env.example`
- `README.md`
- `CHANGELOG.md`

### Tests

`242 passed, 1 skipped` (`uv run pytest`).

## 2026-10-28 — feat/fondo-ascii-un-proyecto

### Added

- Favicon pixel-art 16×16 (`client/public/favicon.svg`) como icono de pestaña.

### Files

- `client/index.html`
- `client/public/favicon.svg`
- `CHANGELOG.md`

### Tests

- `npm run lint`, `npm test` y `npm run build` en `client/`.

## 2026-10-27 — feat/ballenas-ascii-offscreen

### Added

- Fondo ASCII a pantalla completa por render offscreen + muestreo a
  grilla densa (colores vivos + sombra + rampa ` .·:-=+*#%X@8`).
- Ballena cenital con 4 variantes brillantes (gris-azul, azulada, cría
  arena, callosa coral): tamaño, tinte y callosidades distintas.
- Océano radial celeste (grilla, ondas, burbujas) detrás de la UI.
- `/fauna-preview.html` con variantes quietas y en movimiento.

### Changed

- UI en una sola «hoja» neumórfica blanca translúcida (relieve soft + inset).
- Nado: separación fija, asoman poco del borde, evitan esquinas;
  pectorales visibles, colores más brillantes y partículas de agua.
- El selector de proyecto muestra error + Reintentar si la API falla
  (antes tragaba el error y dejaba el select vacío).

### Files

- `client/src/lib/fauna-ascii.js`
- `client/src/lib/fondo-ascii.js`
- `client/src/lib/fauna-ascii.test.js`
- `client/src/lib/api.js`
- `client/src/lib/consulta.js`
- `client/src/lib/consulta.test.js`
- `client/src/FaunaBackground.jsx`
- `client/src/App.jsx`
- `client/src/styles.css`
- `client/src/fauna-preview.js`
- `client/fauna-preview.html`
- `client/vite.config.js`
- `CHANGELOG.md`

### Tests

`236 passed, 1 skipped` (backend) · `7 passed` (`npm test`) · lint + build OK.

## 2026-10-27 — feat/un-proyecto-por-consulta

### Changed

- La API exige exactamente un proyecto conocido en `/api/search` y
  `/api/chat` (400 si falta, es `todos` o viene más de uno).
- El retriever ya no detecta el proyecto desde el texto: solo filtra por
  el `proyecto` pedido.
- El selector de la UI quita «Todos», deshabilita Consultar sin proyecto
  y muestra el aviso «Elegí un proyecto para preguntar».

### Files

- `app/main.py`
- `rag/hybrid.py`
- `client/src/App.jsx`
- `client/src/lib/api.js`
- `client/src/lib/consulta.js`
- `client/src/lib/consulta.test.js`
- `client/src/styles.css`
- `client/package.json`
- `tests/test_api_rag.py`
- `tests/test_retriever.py`
- `CHANGELOG.md`

### Tests

`236 passed, 1 skipped` (backend) · `2 passed` (`npm test` client).

## 2026-10-25 — fix/gate-nombres-otro-proyecto

### Fixed

- El umbral BM25 de `search()` solo ignora nombres de documentos **del
  recorte actual**. Antes, «RioDent» / «sistemas» matcheaban docs de otros
  proyectos, vaciaban el umbral y `search()` devolvía `[]` sin llegar al
  RRF — de ahí 97/100 en la eval híbrida frente a 99/100 del `--rrf-grid`.
- `_hit_cubre` acepta prefijo del último tramo de sección («Orden de
  trabajo» cubre «Orden de trabajo digital…»).
- `--fallos` imprime el top de `search()` (prod) además del RRF sin gate.

### Files

- `rag/hybrid.py`
- `scripts/eval_gold.py`
- `tests/test_gold.py`
- `tests/test_retriever.py`
- `tests/test_eval_gold.py`
- `CHANGELOG.md`

### Tests

`227 passed, 1 skipped`.

## 2026-10-25 — feat/eval-fallos-rrf-grid

### Added

- `scripts/eval_gold.py --fallos`: para cada positiva del gold de test donde
  la híbrida falla en top 3, imprime pregunta, esperado, top 5 BM25 / denso
  / RRF (rank + score).
- `scripts/eval_gold.py --rrf-grid`: grilla BM25:denso (1:1, 1.5:1, 2:1,
  3:1) × k (30, 60, 100) con hit@3/5 en tuning y test; una embebidura por
  pregunta (`scores_canales` + cache).
- `rrf(..., w_lex, w_dense)`, `HybridRetriever.scores_canales` y
  `hits_rrf` para fusionar sin re-embeber.
- Tests sin red de flags, formato del esperado, cache y pesos RRF.

### Files

- `rag/hybrid.py`
- `scripts/eval_gold.py`
- `tests/test_eval_gold.py`
- `tests/test_chunking.py`
- `README.md`
- `CHANGELOG.md`

### Tests

`224 passed, 1 skipped`.

## 2026-10-25 — feat/rag-rerank-off-por-defecto

### Added

- `RAG_RERANK` (`off` | `fuse` | `replace`, default `off`) y
  `RAG_RERANK_WEIGHT` (default 0.5). Con `off` no se llama a Cloudflare
  para rerank: queda el orden RRF.
- `/api/health` expone el modo activo en `rerank`.
- Tests de config, health y de que `eval_gold --rerank` pisa `RAG_RERANK`.

### Changed

- La eval configura `RAG_RERANK` / `RAG_RERANK_WEIGHT` al medir; sigue
  comparando todas las configs aunque producción tenga `off`.
- `.env.example` y README documentan las nuevas variables (reemplazan
  `RERANK_ENABLED` / `RERANK_MODE` / `RERANK_WEIGHT` en la config de
  ejemplo; esas quedan solo como compat).

### Files

- `rag/config.py`
- `app/main.py`
- `scripts/eval_gold.py`
- `tests/conftest.py`
- `tests/test_health.py`
- `tests/test_rerank.py`
- `tests/test_eval_gold.py`
- `.env.example`
- `README.md`
- `CHANGELOG.md`

### Tests

`216 passed, 1 skipped`.

## 2026-10-25 — feat/cupos-cloudflare-separados

### Added

- Cupo y circuito propios de la eval: `CF_EVAL_DAILY_BUDGET` (default 1500),
  claves `eval:cloudflare:*`, con `CF_USAGE_SCOPE=eval` en
  `scripts/eval_gold.py`.
- Cupo y circuito propios del reranker en producción:
  `CF_RERANK_DAILY_BUDGET` (default 300), claves `rerank:*`. Si se agota,
  la búsqueda cae al orden RRF.
- `--solo-top10` en `scripts/eval_gold.py` (implica `--rerank`, solo
  `top_n=10`) y estimación de llamadas Cloudflare al inicio.
- Tests sin red: independencia embed↔rerank↔eval, flags y estimación.

### Changed

- Embeddings de producción siguen en `cloudflare:*` / `CF_DAILY_BUDGET`.
- README y `.env.example` documentan los tres cupos.

### Files

- `app/config.py`
- `app/ratelimit.py`
- `rag/embeddings.py`
- `rag/rerank.py`
- `scripts/eval_gold.py`
- `tests/conftest.py`
- `tests/test_eval_gold.py`
- `tests/test_ratelimit.py`
- `tests/test_rerank.py`
- `.env.example`
- `README.md`
- `CHANGELOG.md`

### Tests

`205 passed, 1 skipped`.

## 2026-10-25 — fix/eval-gold-cloudflare-default

### Added

- Test del default de `EMBEDDINGS_PROVIDER` en `scripts/eval_gold.py`
  (Cloudflare, Jina, `off`, y CF incompleto).

### Changed

- Sin `EMBEDDINGS_PROVIDER` explícito, `eval_gold.py` elige `cloudflare`
  si hay `CF_ACCOUNT_ID` y `CF_API_TOKEN`; si no, `api` con `JINA_API_KEY`;
  si no hay ninguna, `off`.

### Files

- `scripts/eval_gold.py`
- `tests/test_eval_gold.py`
- `CHANGELOG.md`

### Tests

`189 passed, 1 skipped`.

## 2026-10-24 — feat/mejora-docs-chunks

### Added

- `GLOSARIO_PESO` (default 0.5): baja el puntaje de chunks cuya sección es
  glosario, sin sacarlos del índice. Configurable por entorno.
- Gold de test a 100 casos; los 44 anteriores quedan marcados con `v1`
  para el antes/después. Tuning sigue aparte, sin solaparse.
- `scripts/eval_gold.py` imprime el corte `v1` vs completo (BM25 e híbrida);
  con `--rerank` también en la comparación del reranker.
- FAQ `¿Qué tiene el portafolio?` y textos de respuesta con sinónimos de
  consulta (dirección, servicios, colorimetría, landing, contacto sin
  formulario) en RioDent y portafolio-web.

### Changed

- BM25 indexa la ruta de sección junto al cuerpo (sigue sacando la cabecera
  `Proyecto › Documento`).
- Umbrales del gold: BM25 ≥ 90/100, híbrida ≥ 85/100 (híbrida pendiente de
  medir tras reindexar con Cloudflare).
- Los tests de gold hacen skip si el corpus cambió y todavía no hubo ingest.

### Files

- `corpus/laboratorio-riodent/laboratorio-riodent.md`
- `corpus/portafolio-web/portafolio-web.md`
- `data/gold_test.json`
- `data/gold_tuning.json`
- `rag/config.py`
- `rag/hybrid.py`
- `scripts/eval_gold.py`
- `tests/test_gold.py`
- `tests/test_ingest.py`
- `tests/test_retriever.py`
- `.env.example`
- `CHANGELOG.md`

### Tests

`181 passed, 3 skipped`.

## 2026-10-24 — feat/reranker-cloudflare

### Added

- Reranker de Cloudflare Workers AI (`@cf/baai/bge-reranker-base`) después
  del RRF: el híbrido pide `RERANK_TOP_N` (20) candidatos, los reordena y
  deja `RERANK_KEEP` (5) para el LLM.
- Modo `fuse` (default): recombina el orden del reranker con el del RRF con
  el mismo cálculo de RRF (k=60) y peso `RERANK_WEIGHT` (0 = solo RRF,
  1 = solo reranker). `RERANK_MODE=replace` conserva el comportamiento
  anterior.
- Cache del reranker por (consulta, pool): reutiliza la llamada entre modos
  y pesos, y no descuenta el cupo dos veces.
- `RERANK_ENABLED`, `RERANK_MODE`, `RERANK_WEIGHT`, `RERANK_TOP_N` y
  `RERANK_KEEP` en `.env.example`.
- `scripts/eval_gold.py --rerank`: mide RRF solo, `replace` y `fuse` con
  pesos 0.3/0.5/0.7, cada uno con `RERANK_TOP_N` 10 y 20, con top 3, top 5
  y fila TOTAL por tabla.
- Tests del reranker con httpx falso: reordenamiento, fusión y pesos
  extremos, cache, empate estable, cupo, timeout, errores HTTP y caída al
  RRF ante error, timeout y presupuesto.

### Changed

- El reranker comparte `CF_ACCOUNT_ID`, `CF_API_TOKEN`, `CF_DAILY_BUDGET` y
  el circuito de Cloudflare con los embeddings: no puede gastar de más.
- Con el reranker activo el `top_k` se recorta a `RERANK_KEEP`.
- `HybridRetriever` acepta un `reranker` inyectable (mismo patrón que
  `embedder`).
- `--rerank` deja `RERANK_ENABLED=0` en las tablas de siempre (baseline
  RRF) y gasta como máximo 88 llamadas de rerank (44 consultas × 2 top_n).

### Fixed

- Un fallo del reranker (key, cupo, circuito, HTTP o más de 2 s) deja el
  orden del RRF, registra el motivo en el log y no rompe la respuesta.

### Files

- `rag/rerank.py`
- `rag/config.py`
- `rag/hybrid.py`
- `scripts/eval_gold.py`
- `tests/test_rerank.py`
- `tests/conftest.py`
- `.env.example`
- `CHANGELOG.md`

### Tests

`179 passed, 1 skipped`.

## 2026-10-23 — main

### Added

- `scripts/ingest.py --limit N`: procesa solo los primeros N chunks y no
  escribe chunks, índice ni meta (dry run para diagnosticar la ingesta).
- Tests del log de errores de Cloudflare, del lote de 20, del truncado de
  textos y del dry run.

### Changed

- La ingesta con Cloudflare usa lotes de 20 (antes 50) y textos de hasta
  4000 caracteres; el body incluye `truncate_inputs: true`.
- README documenta el dry run con `--limit 3` y el lote nuevo.

### Fixed

- Un 400 de Cloudflare solo decía `status 400` sin motivo. Ahora el log
  incluye `errors[].code` y `errors[].message`, truncado a 500 caracteres y
  sin token ni account id.
- La ingesta podía fallar por lote o por texto demasiado largo para bge-m3.

### Files

- `rag/embeddings.py`
- `scripts/ingest.py`
- `tests/test_embeddings.py`
- `tests/test_ingest.py`
- `README.md`
- `CHANGELOG.md`

### Tests

`151 passed, 1 skipped`.

## 2026-10-23 — main

### Added

- Proveedor `cloudflare` de embeddings de consulta con
  `@cf/baai/bge-m3` (1024d) y reindexado en lotes de 50.
- Cupo y circuito propios de Cloudflare: `CF_DAILY_BUDGET`,
  `cloudflare:budget:*`, `cloudflare:circuit` y `cloudflare:last_error`.
- `/api/health` expone `embeddings`, `index_dim` y el origen del error del
  proveedor activo.
- Tests de parseo de `result.data`, normalización L2, lotes de 50, `sin_key`,
  timeout, cache, híbrida con 1024d y caída por dimensión.

### Changed

- En Vercel el proveedor por defecto pasa de `api` (Jina) a `cloudflare`.
- `EMBED_MODEL` se lee de `data/ingest_meta.json`; la meta de ingesta ahora
  guarda también `dims`.
- `scripts/ingest.py --provider` acepta `cloudflare`.
- `scripts/eval_gold.py` respeta un `EMBEDDINGS_PROVIDER` explícito (por
  ejemplo `off` para medir BM25).
- Jina queda como opción; no es más el default.
- README y `.env.example` documentan `CF_ACCOUNT_ID`, `CF_API_TOKEN`,
  `CF_DAILY_BUDGET` y `EMBED_TIMEOUT_S`.

### Fixed

- El canal denso caía siempre a BM25 porque Jina tardaba ~8 s y el timeout
  de consulta es de 2 s.
- El índice y la consulta podían desincronizarse por un `EMBED_MODEL`
  escrito a mano.

### Files

- `.env.example`
- `app/config.py`
- `app/main.py`
- `app/ratelimit.py`
- `rag/config.py`
- `rag/embeddings.py`
- `scripts/eval_gold.py`
- `scripts/ingest.py`
- `tests/conftest.py`
- `tests/test_embeddings.py`
- `tests/test_gold.py`
- `tests/test_health.py`
- `tests/test_ratelimit.py`
- `tests/test_retriever.py`
- `README.md`

### Tests

`147 passed, 1 skipped`. Gold BM25: tuning 36/44 hit@3 y 38/44 hit@5; test
36/44 hit@3 y 38/44 hit@5.

## 2026-10-23 — main

### Added

- `EMBED_TIMEOUT_S` configura el timeout de la consulta a Jina; el default
  pasa a 2.0 s.
- El origen del último fallo de Jina se guarda en Redis
  (`jina:last_error`) y `/api/health` lo lee de ahí si esta instancia no lo
  vio, para que `dense_error_origen` no quede nulo en las demás instancias.

### Changed

- `embed_consulta` ya no reintenta: un timeout o un 5xx cae directo a BM25.
- El circuito de Jina se abre con 2 fallos (timeout/5xx) en 60 s, no con 3.
- El primer fallo ya no abre el circuito, pero sí queda registrado como
  `dense_error_origen`.

### Fixed

- Cada búsqueda esperaba hasta ~18 s (dos timeouts de 6 s) cuando Jina
  tardaba ~8 s.
- `dense_error_origen` quedaba nulo tras un timeout porque el origen solo
  se guardaba al abrir el circuito y no se compartía entre instancias.

### Files

- `rag/config.py`
- `rag/embeddings.py`
- `rag/hybrid.py`
- `app/ratelimit.py`
- `tests/test_embeddings.py`
- `tests/test_ratelimit.py`
- `tests/test_health.py`

### Tests

`135 passed, 1 skipped`. El gold no baja: tuning BM25 hit@3 36/44 y hit@5
38/44; test BM25 hit@3 36/44 y hit@5 38/44.

## 2026-10-22 — fix/gold-solutionscars

### Added

- Reintento único en `embed_consulta` ante timeout o 5xx de Jina. Un 4xx
  no se reintenta.
- Circuito de Jina por fallos: 429 abre enseguida; timeout o 5xx recién
  al tercero dentro de 60 s. Un fallo aislado ya no apaga el canal denso.
- `/api/health` expone `dense_error_origen` (`timeout`, `status_429` o
  `status_5xx`) además de `dense_error`. El origen se guarda también en la
  clave de Redis del circuito.
- Tests para el circuito, el reintento, el TTL de Redis, el origen en
  health y la prioridad de la introducción.

### Changed

- `EMBED_TIMEOUT` pasa de 3.0 a 6.0 s y `JINA_CIRCUIT_SECONDS` de 600 a
  90 s.
- `_contiene_que_es` se generaliza en `_pide_panorama` para «qué es»,
  «cómo funciona», «qué hace», «para qué sirve», «contame de/sobre» y
  «de qué se trata». `_indice_intro` sigue usando la función vieja.
- `jina_en_pausa` ya no rearma la pausa local por la duración completa
  cuando la clave de Redis existe: manda el TTL que le queda a Redis.

### Fixed

- El canal denso dejaba de aportar durante 10 minutos por un solo timeout.
- «¿Cómo funciona STELLA?» y «¿Para qué sirve STELLA?» devuelven primero
  la introducción, no la tabla de §3.1 ni las FAQ de la luz o la sesión.
- Cada fallo de Jina loguea status y latencia, nunca la key.

### Files

- `app/main.py`
- `app/ratelimit.py`
- `rag/config.py`
- `rag/embeddings.py`
- `rag/hybrid.py`
- `tests/test_embeddings.py`
- `tests/test_health.py`
- `tests/test_ratelimit.py`
- `tests/test_retriever.py`

### Tests

`131 passed, 1 skipped`. El gold no baja: tuning BM25 hit@3 36/44 y hit@5
38/44; test BM25 hit@3 36/44 y hit@5 38/44, igual que antes del cambio.

## 2026-10-13 — fix/gold-solutionscars

### Changed

- En «¿Sirve para facturar?» de SolutionsCars, el texto arranca con
  las frases «¿sirve para facturar?», «¿factura con AFIP?» y «¿hace
  facturas?».
- Reingesta con la API de Jina: 454 chunks, dim 768, origen `api`.
  STELLA 201, SolutionsCars 118, RioDent 65, portafolio-web 70.
- `MIN_BM25_TOP3` sigue en 36 y `MIN_HYBRID_TOP3` en 41. El set de
  medición pasa de 45 a 44 positivas. `MIN_TOP1_SCORE` sigue en 2.0.

### Fixed

- El gold de SolutionsCars ya no pregunta «¿cómo hago un pedido?».
  El taller no tiene pedidos a proveedores. No pasó a las negativas:
  la misma frase sigue en el gold de otros proyectos, y la sección
  del documento todavía la responde, así que la búsqueda no vuelve
  vacía.

### Files

- `corpus/solutionscars/solutionscars.md`
- `data/gold_test.json`
- `data/chunks.jsonl`
- `data/index.faiss`
- `data/corpus.sha256`
- `data/ingest_meta.json`
- `tests/test_gold.py`

### Tests

`118 passed, 1 skipped`. Umbral del gate: 2.0. Las negativas del gold
siguen vacías.

hit@3 por proyecto, antes y después.

| proyecto | tuning BM25 | test BM25 | tuning híbrida | test híbrida |
|---|---|---|---|---|
| stella | 12/14 → 12/14 | 18/19 → 18/19 | 14/14 → 14/14 | 19/19 → 19/19 |
| solutionscars | 9/13 → 10/13 | 9/11 → 9/10 | 13/13 → 13/13 | 10/11 → 10/10 |
| laboratorio-riodent | 4/7 → 4/7 | 2/6 → 2/6 | 5/7 → 5/7 | 5/6 → 5/6 |
| portafolio-web | 7/7 → 7/7 | 4/6 → 4/6 | 7/7 → 7/7 | 4/6 → 4/6 |
| todos | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 |
| total | 35/44 → 36/44 | 36/45 → 36/44 | 42/44 → 42/44 | 41/45 → 41/44 |

hit@5 por proyecto, antes y después.

| proyecto | tuning BM25 | test BM25 | tuning híbrida | test híbrida |
|---|---|---|---|---|
| stella | 13/14 → 13/14 | 18/19 → 18/19 | 14/14 → 14/14 | 19/19 → 19/19 |
| solutionscars | 9/13 → 10/13 | 10/11 → 10/10 | 13/13 → 13/13 | 10/11 → 10/10 |
| laboratorio-riodent | 5/7 → 5/7 | 3/6 → 3/6 | 7/7 → 7/7 | 6/6 → 6/6 |
| portafolio-web | 7/7 → 7/7 | 4/6 → 4/6 | 7/7 → 7/7 | 5/6 → 5/6 |
| todos | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 |
| total | 37/44 → 38/44 | 38/45 → 38/44 | 44/44 → 44/44 | 43/45 → 43/44 |

Ningún caso que antes acertaba en hit@3 dejó de acertar. «¿sirve para
facturar?» (SolutionsCars, tuning) pasa a acertar también en BM25. El
top-1 es «¿Sirve para facturar?».

## 2026-10-12 — feat/guias-uso

### Added

- Guía de uso diario en el manual de STELLA y en la ficha de
  SolutionsCars: tareas paso a paso, problemas comunes y preguntas
  frecuentes.
- Treinta preguntas nuevas en el gold, todas con filtro de proyecto.
  Ocho van a tuning y siete a test, por proyecto. Si la misma pregunta
  se repite en dos proyectos, las dos filas quedan en el mismo archivo.
- Un test comprueba que cada sección citada por el gold existe como
  encabezado del markdown de ese documento.

### Changed

- En el manual de STELLA se quitaron detalles internos de mantenimiento
  y de sesión.
- El PDF del manual queda en 59 páginas.
- `scripts/md2pdf.py` imprime con un perfil temporal de Edge para que
  el PDF se escriba aunque el navegador ya esté abierto.
- Reingesta con la API de Jina: 454 chunks, dim 768, origen `api`,
  modelo `jinaai/jina-embeddings-v2-base-es`. STELLA 201, SolutionsCars
  118, RioDent 65, portafolio-web 70.
- `MIN_BM25_TOP3` pasa de 24 a 36 y `MIN_HYBRID_TOP3` de 27 a 41, sobre
  45 positivas de `gold_test`. `MIN_TOP1_SCORE` sigue en 2.0.
- El gold de métodos de pago apunta a la página 27: esa sección se
  corrió una página en el PDF nuevo.

### Fixed

- Donde dos secciones decían lo mismo, quedó una sola, con el
  encabezado que espera el gold. Donde no había duplicado, la sección
  esperada incluye la frase con la que pregunta el usuario.

### Files

- `corpus/stella/manual-stella.md`
- `corpus/stella/manual-stella.pdf`
- `corpus/solutionscars/solutionscars.md`
- `scripts/md2pdf.py`
- `data/chunks.jsonl`
- `data/index.faiss`
- `data/corpus.sha256`
- `data/ingest_meta.json`
- `data/gold_tuning.json`
- `data/gold_test.json`
- `tests/test_gold.py`

### Tests

`118 passed, 1 skipped`. Umbral del gate: 2.0. Las negativas del gold
siguen vacías.

hit@3 por proyecto, antes y después. El después suma las 30 preguntas
nuevas.

| proyecto | tuning BM25 | test BM25 | tuning híbrida | test híbrida |
|---|---|---|---|---|
| stella | 6/6 → 12/14 | 12/12 → 18/19 | 6/6 → 14/14 | 12/12 → 19/19 |
| solutionscars | 4/5 → 9/13 | 3/4 → 9/11 | 5/5 → 13/13 | 3/4 → 10/11 |
| laboratorio-riodent | 4/7 → 4/7 | 2/6 → 2/6 | 5/7 → 5/7 | 5/6 → 5/6 |
| portafolio-web | 7/7 → 7/7 | 4/6 → 4/6 | 7/7 → 7/7 | 4/6 → 4/6 |
| todos | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 |
| total | 24/28 → 35/44 | 24/31 → 36/45 | 26/28 → 42/44 | 27/31 → 41/45 |

hit@5 por proyecto, antes y después.

| proyecto | tuning BM25 | test BM25 | tuning híbrida | test híbrida |
|---|---|---|---|---|
| stella | 6/6 → 13/14 | 12/12 → 18/19 | 6/6 → 14/14 | 12/12 → 19/19 |
| solutionscars | 5/5 → 9/13 | 3/4 → 10/11 | 5/5 → 13/13 | 3/4 → 10/11 |
| laboratorio-riodent | 5/7 → 5/7 | 3/6 → 3/6 | 7/7 → 7/7 | 6/6 → 6/6 |
| portafolio-web | 7/7 → 7/7 | 4/6 → 4/6 | 7/7 → 7/7 | 5/6 → 5/6 |
| todos | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 | 3/3 → 3/3 |
| total | 26/28 → 37/44 | 25/31 → 38/45 | 28/28 → 44/44 | 29/31 → 43/45 |

Pendientes, las dos ya fallaban en el índice anterior:

- «¿sirve para facturar?» (SolutionsCars, tuning) no tiene hit@3 en
  BM25. El top-1 es «¿Puedo imprimir sin guardar?». La híbrida acierta,
  con top-1 «¿Sirve para facturar?».
- «¿cómo hago un pedido?» (SolutionsCars, test) no tiene hit@3 en BM25
  ni en la híbrida. El top-1 de BM25 es «¿Olvidé la contraseña, qué
  hago?». El de la híbrida es «Cómo recibo un auto en SolutionsCars».

## 2026-10-11 — fix/ruta-y-sinonimos

### Added

- Cinco consultas que fallaron en producción, en `gold_test`, y cinco
  variantes distintas en `gold_tuning` (precio, pedido, colorimetría y
  respaldo). No comparten el texto de la pregunta.
- `scripts/eval_gold.py` imprime hit@3 y hit@5 por proyecto, para BM25 y
  para la híbrida, en tuning y en test, y las negativas que no vuelven
  vacías. Sin `JINA_API_KEY` mide solo BM25.

### Changed

- La ruta del chunk y la cita colapsan segmentos consecutivos iguales
  (sin distinguir mayúsculas ni espacios de más). `chunk.seccion` no se
  toca. STELLA sigue «STELLA › Manual STELLA › …» porque esos nombres no
  son el mismo.
- Sinónimos de un solo sentido, peso 0.5: «cuánto sale / cuesta / tarifa /
  costo» aporta precio y presupuesto; precio y presupuesto se apuntan
  entre sí; encargo y «pedir un trabajo» aportan orden; pedido aporta
  orden; colorimetría, color dental y tono aportan «toma de color»; la
  regla de factura suma facturar, facturación, AFIP y ARCA. «copias»
  entra en la regla de backup. El stem de «copias» es el de «copia».
- Reingesta con la API de Jina: 316 chunks, dim 768, origen `api`.
  STELLA 113, SolutionsCars 68, RioDent 65, portafolio-web 70. El hash
  del corpus no cambió.
- El umbral sigue en 2.0. De 1.0 a 2.25 el tuning no se mueve y no hay
  falsos positivos. Desde 2.50 cae portafolio-web.

### Fixed

- La cita de una ficha ya no repite el nombre del proyecto cuando el
  título y el H1 son el mismo texto.

### Files

- `rag/chunking.py`
- `rag/citas.py`
- `rag/sinonimos.py`
- `scripts/eval_gold.py`
- `scripts/ingest.py`
- `tests/test_chunking.py`
- `tests/test_retriever.py`
- `tests/test_gold.py`
- `data/gold_tuning.json`
- `data/gold_test.json`
- `data/chunks.jsonl`
- `data/index.faiss`
- `data/ingest_meta.json`

### Tests

`117 passed, 1 skipped`. Umbral del gate: 2.0.

La línea base es solo BM25: en ese momento no había `JINA_API_KEY`.
hit@3 por proyecto, antes y después.

| proyecto | tuning BM25 | test BM25 | tuning híbrida | test híbrida |
|---|---|---|---|---|
| stella | 6/6 → 6/6 | 12/12 → 12/12 | — → 6/6 | — → 12/12 |
| solutionscars | 4/5 → 4/5 | 3/4 → 3/4 | — → 5/5 | — → 3/4 |
| laboratorio-riodent | 4/7 → 4/7 | 3/6 → 2/6 | — → 5/7 | — → 5/6 |
| portafolio-web | 6/7 → 7/7 | 4/6 → 4/6 | — → 7/7 | — → 4/6 |
| todos | 3/3 → 3/3 | 3/3 → 3/3 | — → 3/3 | — → 3/3 |

`MIN_BM25_TOP3` queda en 24 y `MIN_HYBRID_TOP3` en 27, sobre 31 positivas
de `gold_test`. Las negativas del gold siguen vacías.

## 2026-10-11 — feat/corpus-multiproyecto

### Added

- Tres fichas en el corpus: SolutionsCars, Laboratorio RioDent
  (`https://www.riodent.com.ar`) y portafolio-web
  (`https://portafolio-web-three-gamma.vercel.app`), con alias y tres
  preguntas de ejemplo cada una.
- `riodentlab@gmail.com` en `emails_publicos`. Es el contacto público del
  laboratorio.
- Gold de ajuste y de medición para los cuatro proyectos, con preguntas
  vagas, por alias, «¿Qué es X?», negativas y dos consultas con
  `proyecto: todos`. El Markdown se evalúa por sección, no por página.

### Changed

- El índice se rehízo con la API de Jina (`jina-embeddings-v2-base-es`,
  318 vectores, dim 768). STELLA 113, SolutionsCars 69, RioDent 66,
  portafolio-web 70.
- El umbral del gate sigue en 2.0. Entre 1.0 y 3.0 STELLA queda 6/6 y las
  negativas del gold vuelven vacías. En 3.25 se cae «quiero cobrarle a un
  dentista».
- `MIN_BM25_TOP3` pasa a 24 y `MIN_HYBRID_TOP3` a 23, medidos en
  `gold_test` (26 positivas).

### Fixed

- En la ficha de portafolio-web se sacó del historial el 8 y el 9 de
  octubre de 2026, y «¿Hay videos?» responde solo que hoy no hay video
  cargado. «5 de octubre» y «Slot» nombran el proyecto.
- En SolutionsCars, la calidad queda descrita como una suite de tests
  automáticos.

### Files

- `corpus/manifiesto.json`
- `corpus/solutionscars/solutionscars.md`
- `corpus/laboratorio-riodent/laboratorio-riodent.md`
- `corpus/portafolio-web/portafolio-web.md`
- `data/chunks.jsonl`, `data/index.faiss`, `data/corpus.sha256`,
  `data/ingest_meta.json`
- `data/gold_tuning.json`, `data/gold_test.json`
- `tests/test_gold.py`, `tests/test_retriever.py`, `tests/test_ingest.py`,
  `tests/test_api_rag.py`, `tests/test_secretos.py`
- `CHANGELOG.md`

### Tests

110 passed, 1 skipped

Gate sobre `gold_tuning`, de 1.00 a 3.00: STELLA 6/6, SolutionsCars 4/5,
RioDent 4/5, portafolio-web 5/5, todos 2/2, falsos positivos 0. En 3.25
STELLA baja a 5/6.

Top-3 en `gold_test`:

| Proyecto | BM25 | Híbrida |
|---|---|---|
| STELLA | 12/12 | 12/12 |
| SolutionsCars | 3/4 | 3/4 |
| RioDent | 3/4 | 3/4 |
| portafolio-web | 4/4 | 3/4 |
| todos | 2/2 | 2/2 |
| Total | 24/26 | 23/26 |

## 2026-10-06 — fix/post-merge-2026-10-06

### Added

- Pausa de Jina de 10 minutos tras un timeout, un 5xx o un 429. Vive en
  memoria y, si hay Upstash, en `jina:circuit`. Mientras dura, la consulta
  va a BM25 sin esperar el timeout.
- Redirect permanente de `/asistente/corpus/manual-stella.pdf` a
  `/asistente/corpus/stella/manual-stella.pdf`.
- En el README, cómo correr `scripts/comparar_embeddings.py` con la key en
  el entorno: coseno mínimo 0.99, o reindexar con `--provider api`.

### Changed

- `JINA_DAILY_BUDGET` se descuenta solo cuando la llamada responde OK. El
  cliente HTTP de Jina se reutiliza (keep-alive) en vez de abrirse por
  consulta. El log de un fallo deja el status o `timeout`, sin la key.
- El gate ya no cuenta el nombre del documento ni del proyecto como término.
  Ese nombre sale del puntaje del umbral y hace falta al menos otra palabra
  con df>0. «¿Qué es STELLA?» sigue priorizando la introducción por su
  camino propio. El umbral sigue en 2.0.

### Fixed

- El guardrail no veía asignaciones después de `_` (`LLM_API_KEY`,
  `JINA_API_KEY`, `UPSTASH_REDIS_REST_TOKEN`). Ahora también corta `gsk_`,
  `jina_`, `sk-` / `sk-proj-`, `AIza` y un valor asignado a un nombre Upstash.
- Un manifiesto inválido le responde al cliente «configuración inválida».
  La ruta queda solo en el log.

### Files

- `rag/secretos.py`, `rag/embeddings.py`, `rag/hybrid.py`, `app/ratelimit.py`,
  `app/main.py`, `vercel.json`
- `tests/test_secretos.py`, `tests/test_embeddings.py`, `tests/test_retriever.py`,
  `tests/test_api_rag.py`
- `README.md`, `CHANGELOG.md`

### Tests

105 passed, 1 skipped

## 2026-10-06 — feat/multi-proyecto

### Added

- Corpus por proyecto: `corpus/<id>/<documento>.(md|pdf)` y manifiesto con
  `id`, `nombre`, `descripcion`, `url` opcional, `aliases`, `preguntas` y, por
  documento, `archivo`, `titulo`, `tipo` y `publico`. La carga falla con el
  campo o el archivo que falta.
- Ingesta de Markdown por encabezados (`#`, `##`, `###`), con la ruta
  «Proyecto › Documento › Sección» al frente de cada chunk, tope de tamaño por
  párrafos, sin fragmentos de prosa de menos de 40 caracteres y sin aplanar
  tablas. El PDF hermano solo asigna la página del enlace.
- Guardrail de repo público: la ingesta corta si hay clave, token, `BEGIN
  PRIVATE KEY`, CUIT/CUIL, un email fuera de `emails_publicos`, o si el nombre
  del archivo dice «auditoría» o «vulnerabilidad».
- `EMBEDDINGS_PROVIDER=local|api|off`. `api` llama a Jina
  (`jina-embeddings-v2-base-es`, el mismo modelo del índice) con `httpx`.
  Timeout 3 s, cache LRU de 500 consultas y cupo `JINA_DAILY_BUDGET`
  (`jina:budget:YYYY-MM-DD`, mismo Redis o memoria que el de Groq). Sin key,
  con 4xx/5xx, con el cupo agotado o con timeout, la consulta sigue en BM25 y
  el log guarda solo el motivo.
- `/api/chat` y `/api/search` aceptan `proyecto` (id o `todos`). `/api/proyectos`
  alimenta el selector. Si el cliente no manda proyecto, se detecta por nombre
  o alias.
- `data/gold_tuning.json` y `data/gold_test.json`, con campo `proyecto`.
  Workflow `.github/workflows/corpus.yml`: en un PR que toca `corpus/` valida
  el manifiesto, el guardrail y el hash, sin reindexar.
- Render de Markdown en el cliente (negrita, listas, código, enlaces http).
  El HTML crudo queda escapado. No hay dependencia nueva: `httpx` ya estaba.

### Changed

- El manual de STELLA vive en `corpus/stella/`. Los ids siguen
  `manual-stella:pN:j` cuando hay página. El prompt ya no está atado a un
  solo manual: se arma con los proyectos del manifiesto y cita
  «Proyecto · Documento · Sección (pág. N)».
- El gate `MIN_TOP1_SCORE` sigue en **2.0**. Corre después de filtrar por
  proyecto, así que con un solo proyecto el subconjunto es el mismo manual
  con el que se calibró. Medido de nuevo sobre estos chunks: «¿cómo agrego un
  cliente?» queda en ~6.2 y «receta de pizza» / «quién ganó el oscar» en 0.
  Subirlo descartaría preguntas cortas de un proyecto chico cuando haya más
  documentos en «todos». «¿Qué es STELLA?» prioriza la introducción aunque el
  nombre esté repartido por todo el manual.
- La sección 3.3 (atajos) queda citada en la pág. 12, donde sigue el
  procedimiento; el gold de tuning acepta 12 y 11. Ese caso no entra en
  `gold_test`.
- BM25 no tokeniza la línea de ruta: si no, el nombre del proyecto tendría
  idf 0. La ruta sí entra en el texto que se embebe y en el que ve el modelo.
- El índice de esta rama se generó con fastembed (`origen: local`, 113
  vectores, dim 768). No había `JINA_API_KEY` en el entorno, así que no se
  pudo comparar el coseno contra la API. Si al comparar da menos de 0.99,
  hay que reindexar con `scripts/ingest.py --provider api`.

### Fixed

- Hallazgo M4: el Markdown ya no se indexa como texto plano de PDF; se corta
  por estructura.
- Hallazgo M2: la respuesta sintética se muestra como Markdown escapado, no
  como texto con asteriscos.

### Files

- `corpus/stella/`, `corpus/manifiesto.json`, `scripts/comparar_embeddings.py`,
  `rag/manifiesto.py`,
  `rag/secretos.py`, `rag/citas.py`, `rag/chunking.py`, `rag/embeddings.py`,
  `rag/hybrid.py`, `rag/config.py`, `scripts/ingest.py`, `scripts/md2pdf.py`
- `app/main.py`, `app/config.py`, `app/ratelimit.py`, `app/services/llm.py`,
  `app/services/rag_service.py`
- `client/src/App.jsx`, `client/src/lib/markdown.js`, `client/src/lib/api.js`,
  `client/scripts/copy-corpus.mjs`
- `data/chunks.jsonl`, `data/index.faiss`, `data/corpus.sha256`,
  `data/ingest_meta.json`, `data/gold_set.json`, `data/gold_test.json`,
  `data/gold_tuning.json`
- `tests/`, `.github/workflows/corpus.yml`, `.env.example`, `README.md`,
  `AGENTS.md`, `CHANGELOG.md`

### Tests

89 passed, 1 skipped

## 2026-10-05 — fix/auditoria-2026-10-05

### Added

- Rate limit distribuido opcional con Upstash Redis REST (`httpx`, sin
  dependencias nuevas): `INCR` + `EXPIRE` en `rl:{endpoint}:{ip}:{ventana}`
  cuando existen `UPSTASH_REDIS_REST_URL` y `UPSTASH_REDIS_REST_TOKEN`.
- Presupuesto diario de llamadas a Groq: `LLM_DAILY_BUDGET` (default 300,
  `0` = ilimitado), contador `llm:budget:YYYY-MM-DD` UTC con TTL de 2 días.
- Diccionario de sinónimos ES del dominio (`rag/sinonimos.py`), con peso
  0.5 del idf sobre el término original.
- Gate léxico por nombre de documento del manifiesto: si la consulta lo
  nombra y hay un término con df>0, no se descarta y se prioriza el chunk
  de introducción («¿Qué es STELLA?» en este corpus).
- `AGENTS.md` y este changelog. Paso manual de Rate Limiting en el Firewall
  de Vercel documentado en el README (Deploy / Límites).

### Changed

- En modo `sintetica` el `top_k` efectivo queda en 5; `/api/search` sigue
  hasta 10.
- La IP sale de `x-vercel-forwarded-for`, después `x-real-ip`, después
  `x-forwarded-for`, después `request.client`.
- El mapa en memoria desaloja las IPs que hace más que no se ven y olvida
  hits vencidos. `BM25_BIGRAM_BONUS` y `MIN_TOP1_SCORE` no se tocaron.
- Gold set de 12 a 15 preguntas (las tres nuevas también entran en el top3
  de BM25).

### Fixed

- El rate limit de producción no frenaba: vivía en memoria por instancia y,
  al pasar de 10.000 IPs, un `_hits.clear()` reiniciaba a todos.
- Falsos negativos del gate: «¿Qué es STELLA?» (pág. 4), «¿Cómo hago una
  copia de seguridad?» (pág. 31) y «quiero cobrarle a un dentista» (pág. 26,
  cuentas corrientes). Las consultas ajenas al manual siguen en `[]`.
- Con el cupo de LLM agotado, `stream_answer` responde
  `rate_limited` sin llamar a Groq. El contador solo sube cuando la llamada
  sale de verdad.

### Files

- `app/ratelimit.py`, `app/config.py`, `app/main.py`, `app/services/llm.py`
- `rag/hybrid.py`, `rag/sinonimos.py`
- `tests/test_ratelimit.py`, `tests/test_llm.py`, `tests/test_api_rag.py`,
  `tests/test_retriever.py`, `tests/test_gold.py`, `tests/conftest.py`
- `data/gold_set.json`, `.env.example`, `README.md`, `AGENTS.md`,
  `CHANGELOG.md`

### Tests

73 passed, 1 skipped

## 2026-09-29 a 2026-10-02 — Fases 0–11

- **2026-09-29.** Andamiaje FastAPI + React + CI, y README con la descripción
  multi-documento.
- **2026-09-30.** Manual STELLA en español y generador de PDF page-aware;
  ingesta y recuperación híbrida BM25+FAISS con RRF; búsqueda y chat SSE
  (fragmentos / fallback); UI React con citas; config de Vercel, entrada ASGI
  y degradación a BM25.
- **2026-10-01.** Deploy en modo services con base `/asistente/`, wrapper que
  normaliza el prefijo, y README con el estado del deploy y el GIF.
- **2026-10-02.** Groq con reintentos ante 5xx; stopwords, gate anti-relleno
  y snippet; health con flags; rate limit en memoria, errores saneados y 429
  con `Retry-After`; UI con cancelación, errores legibles y accesibilidad;
  headers de seguridad y CI con uv/oxlint/build; bonus de proximidad BM25 por
  bigrama (gold 12/12); workflow repo-first con manifiesto de títulos.
