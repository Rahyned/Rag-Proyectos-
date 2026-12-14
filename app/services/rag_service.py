"""Acceso al recuperador híbrido (lazy: el modelo solo se carga al usarlo)."""

import re
import unicodedata

from rag import hybrid as _hybrid
from rag.citas import formatear_cita, url_cita
from rag.chunking import _prefijo, segmentos_sin_repetir
from rag.hybrid import HybridRetriever

from app.services.extracto import extracto as elegir_extracto

_retriever: HybridRetriever | None = None

_ACCENT_RE = re.compile(r"[̀-ͯ]")
_PATH_RE = re.compile(r"(?:[A-Za-z]:\\[^\s\"'<>|]+|(?:/[\w.-]+)+)")
_SNIPPET_LEN = 200
_SNIPPET_BEFORE = 80


def get_retriever() -> HybridRetriever:
    global _retriever
    if _retriever is None:
        _retriever = HybridRetriever()
    return _retriever


def set_retriever(retriever) -> None:
    """Costura de inyección para tests."""
    global _retriever
    _retriever = retriever


def _eq_seg(a: str, b: str) -> bool:
    return " ".join(a.split()).casefold() == " ".join(b.split()).casefold()


def _ruta_hit(hit: dict) -> list[str]:
    """Segmentos de sección sin repetir proyecto ni documento."""
    proyecto = (hit.get("proyecto_nombre") or "").strip()
    documento = (hit.get("title") or "").strip()
    seccion = (hit.get("seccion") or "").strip()
    planos = segmentos_sin_repetir(
        [p for p in (proyecto, documento, seccion) if p]
    )
    ruta = list(planos)
    if ruta and proyecto and _eq_seg(ruta[0], proyecto):
        ruta = ruta[1:]
    if ruta and documento and _eq_seg(ruta[0], documento):
        ruta = ruta[1:]
    return ruta


def _ruta_corta(ruta: list[str]) -> str:
    if not ruta:
        return ""
    return " › ".join(ruta[-2:])


def _cuerpo(hit: dict) -> str:
    """Texto del chunk sin el prefijo indexado Proyecto › Documento › Sección."""
    text = hit.get("text") or ""
    pref = _prefijo(
        hit.get("proyecto_nombre") or "",
        hit.get("title") or "",
        hit.get("seccion") or "",
    )
    if pref and text.startswith(pref):
        return text[len(pref):].lstrip("\n")
    return text


def enrich(hits: list[dict], query: str = "") -> list[dict]:
    """Agrega cita legible, URL pública si existe, y snippet de lectura."""
    out = []
    for h in hits:
        item = dict(h)
        item["citation"] = formatear_cita(h)
        item["url"] = url_cita(h)
        item["snippet"] = _snippet(h["text"], query)
        ruta = _ruta_hit(h)
        item["ruta"] = ruta
        item["ruta_corta"] = _ruta_corta(ruta)
        page = h.get("page")
        item["pagina"] = page if isinstance(page, int) else None
        cuerpo = _cuerpo(h)
        item["cuerpo"] = cuerpo
        ext, completo = elegir_extracto(cuerpo, query)
        item["extracto"] = ext
        item["extracto_completo"] = completo
        out.append(item)
    return out


def _norm(text: str) -> str:
    return _ACCENT_RE.sub("", unicodedata.normalize("NFD", text.lower()))


def _snippet(text: str, query: str) -> str:
    """Ventana de ~200 chars centrada en la palabra de la query más larga
    que aparezca en el fragmento; sin coincidencia, la cabecera del texto."""
    flat = re.sub(r"\s+", " ", text).strip()
    norm = _norm(flat)
    words = set(re.findall(r"[a-z0-9]{4,}", _norm(query)))
    pos = next((norm.find(w) for w in sorted(words, key=len, reverse=True)
                if w in norm), 0)
    start = max(0, pos - _SNIPPET_BEFORE)
    end = min(len(flat), start + _SNIPPET_LEN)
    snip = flat[start:end]
    if start > 0:
        snip = "…" + snip
    if end < len(flat):
        snip += "…"
    return snip


def last_dense_error() -> str | None:
    """Último error denso, saneado: rutas locales fuera (viaja al cliente
    vía /api/health)."""
    err = _hybrid.LAST_DENSE_ERROR
    if err is None:
        return None
    err = _PATH_RE.sub("<ruta>", err)
    err = re.sub(r"Bearer\s+\S+", "Bearer <omitido>", err)
    err = re.sub(
        r"(?i)\b(api[_-]?key|token|authorization)\b\s*[:=]\s*\S+",
        r"\1=<omitido>",
        err,
    )
    return err[:200]


def search(query: str, top_k: int = 5, proyecto: str | None = None) -> list[dict]:
    return enrich(get_retriever().search(query, top_k, proyecto=proyecto), query)


class GuiaNoEncontrada(LookupError):
    """chunk_id desconocido o documento no público."""


def _vecino_seccion(doc_chunks: list[dict], seccion: str, delta: int) -> dict | None:
    """Sección anterior/siguiente del mismo documento (orden de aparición)."""
    vistas: list[str] = []
    for c in doc_chunks:
        sec = c.get("seccion") or ""
        if sec not in vistas:
            vistas.append(sec)
    try:
        idx = vistas.index(seccion or "")
    except ValueError:
        return None
    dest = idx + delta
    if dest < 0 or dest >= len(vistas):
        return None
    destino = vistas[dest]
    primero = next(c for c in doc_chunks if (c.get("seccion") or "") == destino)
    ruta = _ruta_hit(primero)
    return {
        "chunk_id": primero["chunk_id"],
        "ruta_corta": _ruta_corta(ruta),
    }


def guia_seccion(chunk_id: str) -> dict:
    """Arma la sección completa solo desde chunks cargados (sin leer disco)."""
    chunks = getattr(get_retriever(), "chunks", None)
    if not chunks:
        raise GuiaNoEncontrada(chunk_id)
    hit = next((c for c in chunks if c.get("chunk_id") == chunk_id), None)
    if hit is None or not hit.get("publico"):
        raise GuiaNoEncontrada(chunk_id)

    doc_id = hit.get("doc_id")
    seccion = hit.get("seccion") or ""
    del_doc = [c for c in chunks if c.get("doc_id") == doc_id]
    mismos = [c for c in del_doc if (c.get("seccion") or "") == seccion]
    partes = [_cuerpo(c).strip() for c in mismos]
    texto = "\n\n".join(p for p in partes if p)
    ruta = _ruta_hit(hit)
    page = hit.get("page")
    return {
        "chunk_id": chunk_id,
        "doc_titulo": hit.get("title") or "",
        "ruta": ruta,
        "ruta_corta": _ruta_corta(ruta),
        "pagina": page if isinstance(page, int) else None,
        "url": url_cita(hit),
        "texto": texto,
        "anterior": _vecino_seccion(del_doc, seccion, -1),
        "siguiente": _vecino_seccion(del_doc, seccion, 1),
    }
