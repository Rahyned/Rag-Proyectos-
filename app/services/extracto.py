"""Pasaje legible del cuerpo del chunk, sin el prefijo indexado."""

from __future__ import annotations

import re
import unicodedata

_ACCENT_RE = re.compile(r"[\u0300-\u036f]")
_MAX_CORTO = 360
_MAX_EXTRACTO = 320
_LISTA_RE = re.compile(r"^\s*(?:\d+[\.\)]\s+|[-*•]\s+)")
_ORACION_RE = re.compile(r"(?<=[.!?…])\s+(?=[A-ZÁÉÍÓÚÑ¿¡0-9])")


def _norm(text: str) -> str:
    return _ACCENT_RE.sub("", unicodedata.normalize("NFD", text.lower()))


def _terminos(query: str) -> set[str]:
    """Misma idea que `_snippet`: tokens ≥4 tras normalizar."""
    return set(re.findall(r"[a-z0-9]{4,}", _norm(query)))


def _es_tabla_linea(linea: str) -> bool:
    s = linea.strip()
    return s.startswith("|") and s.count("|") >= 2


def _es_lista_linea(linea: str) -> bool:
    return bool(_LISTA_RE.match(linea))


def _bloques(cuerpo: str) -> list[str]:
    """Parte en bloques: tablas, corridas de lista, oraciones."""
    lineas = cuerpo.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i = 0
    while i < len(lineas):
        ln = lineas[i]
        if _es_tabla_linea(ln):
            grupo = [ln]
            i += 1
            while i < len(lineas) and (
                _es_tabla_linea(lineas[i]) or not lineas[i].strip()
            ):
                if lineas[i].strip():
                    grupo.append(lineas[i])
                i += 1
            out.append("\n".join(grupo))
            continue
        if _es_lista_linea(ln):
            grupo = [ln]
            i += 1
            while i < len(lineas) and (
                _es_lista_linea(lineas[i]) or (
                    lineas[i].strip() and not _es_tabla_linea(lineas[i])
                    and lineas[i].startswith((" ", "\t"))
                )
            ):
                grupo.append(lineas[i])
                i += 1
            out.append("\n".join(grupo))
            continue
        if not ln.strip():
            i += 1
            continue
        # Acumular párrafo hasta línea en blanco / tabla / lista.
        parrafo = [ln]
        i += 1
        while i < len(lineas) and lineas[i].strip() and not _es_tabla_linea(
            lineas[i]
        ) and not _es_lista_linea(lineas[i]):
            parrafo.append(lineas[i])
            i += 1
        texto = " ".join(p.strip() for p in parrafo)
        partes = _ORACION_RE.split(texto) if texto else []
        if len(partes) <= 1:
            out.append(texto)
        else:
            out.extend(p.strip() for p in partes if p.strip())
    return out


def _puntuar(bloque: str, terminos: set[str]) -> int:
    if not terminos:
        return 0
    norm = _norm(bloque)
    return sum(1 for t in terminos if t in norm)


def _cortar_bloque(bloque: str, max_len: int) -> str:
    """Corta sin partir palabras; en listas/tablas, en la última línea completa."""
    if len(bloque) <= max_len:
        return bloque
    if "\n" in bloque or _es_lista_linea(bloque) or _es_tabla_linea(bloque):
        lineas = bloque.split("\n")
        out: list[str] = []
        largo = 0
        for ln in lineas:
            extra = len(ln) + (1 if out else 0)
            if out and largo + extra > max_len:
                break
            if not out and len(ln) > max_len:
                return ln[:max_len].rsplit(" ", 1)[0].rstrip() or ln[:max_len]
            out.append(ln)
            largo += extra
        return "\n".join(out) if out else bloque[:max_len]
    return bloque[:max_len].rsplit(" ", 1)[0].rstrip() or bloque[:max_len]


def _ventana(bloques: list[str], inicio: int, max_len: int) -> str | None:
    partes: list[str] = []
    largo = 0
    for j in range(inicio, len(bloques)):
        b = bloques[j]
        sep = 1 if partes else 0  # espacio o salto
        extra = len(b) + sep
        if partes and largo + extra > max_len:
            break
        if not partes and len(b) > max_len:
            return _cortar_bloque(b, max_len)
        partes.append(b)
        largo += extra
    if not partes:
        return None
    # Tablas y listas: unir con salto; oraciones con espacio.
    if any("\n" in p or _es_tabla_linea(p.split("\n", 1)[0]) for p in partes):
        return "\n".join(partes)
    return " ".join(partes)


def extracto(cuerpo: str, query: str) -> tuple[str, bool]:
    """Devuelve (extracto, extracto_completo).

    Si el cuerpo entra en ~360 caracteres, el extracto es el cuerpo entero.
    Si no, elige la mejor ventana ≤ ~320 que empiece y termine en límite
    de oración/paso/bloque.
    """
    cuerpo = (cuerpo or "").strip()
    if not cuerpo:
        return "", True
    if len(cuerpo) <= _MAX_CORTO:
        return cuerpo, True

    bloques = _bloques(cuerpo)
    if not bloques:
        return cuerpo[:_MAX_EXTRACTO], False

    terminos = _terminos(query)
    # Elegir el bloque de arranque por coincidencia local (no por la ventana
    # entera: si no, el relleno inicial “engancha” términos de más adelante).
    mejor_i = 0
    mejor_clave = (-1, -1, 0)  # score local, bonus lista, -indice
    for i, bloque in enumerate(bloques):
        local = _puntuar(bloque, terminos)
        bonus = 1 if _es_lista_linea(bloque) or (bloque[:1].isdigit()) else 0
        clave = (local, bonus, -i)
        if clave > mejor_clave:
            mejor_clave = clave
            mejor_i = i

    if mejor_clave[0] <= 0:
        mejor_i = 0

    mejor = _ventana(bloques, mejor_i, _MAX_EXTRACTO) or cuerpo[:_MAX_EXTRACTO]
    return mejor.strip(), False
