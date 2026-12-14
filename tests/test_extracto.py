"""Extracto legible del cuerpo: límites de oración, tablas y fallbacks."""

import json
import re
import unicodedata
from pathlib import Path

import pytest

from app.services.extracto import extracto
from app.services.rag_service import _cuerpo, _snippet
from rag.chunking import _prefijo
from rag.hybrid import HybridRetriever

_ACCENT_RE = re.compile(r"[\u0300-\u036f]")
_GOLD = (
    Path(__file__).resolve().parents[1] / "data" / "gold_test.json",
    Path(__file__).resolve().parents[1] / "data" / "gold_tuning.json",
)


def _norm(text: str) -> str:
    return _ACCENT_RE.sub("", unicodedata.normalize("NFD", text.lower()))


def _terminos(query: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]{4,}", _norm(query)))


def _empieza_bien(texto: str) -> bool:
    if not texto or texto.startswith("…") or texto.startswith("..."):
        return False
    c = texto.lstrip()[0]
    return c.isupper() or c.isdigit() or c in "¿¡-*•|"


def _termina_bien(texto: str) -> bool:
    t = texto.rstrip()
    if not t:
        return False
    if t.endswith((".", "!", "?", ":", "…")):
        return True
    # Paso de lista o fila de tabla.
    ultima = t.splitlines()[-1].strip()
    return bool(re.match(r"^(\d+[\.\)]|[-*•]|\|)", ultima))


def _es_tabla(texto: str) -> bool:
    return bool(re.search(r"^\|.+\|", texto, re.M))


def _sin_breadcrumb(texto: str, hit: dict) -> bool:
    if " › " in texto.split("\n", 1)[0] and texto.startswith(
        (hit.get("proyecto_nombre") or "")[:3] or "\0"
    ):
        return False
    pref = _prefijo(
        hit.get("proyecto_nombre") or "",
        hit.get("title") or "",
        hit.get("seccion") or "",
    )
    return not (pref and texto.startswith(pref))


def test_cuerpo_corto_devuelve_todo():
    cuerpo = "Primera oración. Segunda oración."
    texto, completo = extracto(cuerpo, "cliente")
    assert texto == cuerpo
    assert completo is True


def test_empieza_y_termina_en_oracion():
    relleno = "Texto de contexto sin interés. " * 20
    cuerpo = (
        f"{relleno}"
        "Para agregar un cliente completá el formulario con nombre y mail. "
        "Después guardá los cambios y listo. "
        f"{relleno}"
    )
    texto, completo = extracto(cuerpo, "agregar un cliente")
    assert not completo
    assert texto.startswith("Para agregar")
    assert texto.endswith(".")
    assert "…" not in texto
    assert len(texto) <= 400


def test_lista_numerada_se_mantiene_junta():
    cuerpo = (
        "Pasos para agregar un cliente:\n"
        "1. Abrí Clientes.\n"
        "2. Pulsá Nuevo.\n"
        "3. Completá nombre y mail.\n"
        "4. Guardá."
    )
    texto, _ = extracto(cuerpo, "agregar cliente")
    assert "1. Abrí Clientes." in texto
    # No parte a mitad de un ítem.
    assert not texto.endswith("Abrí")


def test_tabla_markdown_no_se_parte_por_la_mitad():
    cuerpo = (
        "Resumen de precios.\n\n"
        "| Concepto | Precio |\n"
        "| --- | --- |\n"
        "| Alta | 10 |\n"
        "| Baja | 5 |\n\n"
        "Consultá la tabla de precios antes de cotizar."
    )
    texto, _ = extracto(cuerpo, "precios tabla")
    if "|" in texto:
        lineas = [ln for ln in texto.splitlines() if ln.strip().startswith("|")]
        assert len(lineas) >= 2
        assert all(ln.count("|") >= 2 for ln in lineas)


def test_sin_puntuacion_arranca_al_principio():
    cuerpo = "texto continuo sin puntos ni saltos de lista sobre clientes y pedidos varios " * 8
    texto, completo = extracto(cuerpo, "xyzinexistente")
    assert not completo or len(cuerpo) <= 360
    assert texto == cuerpo[: len(texto)]
    assert not texto.startswith("…")
    # Sin coincidencias: arranca por el principio.
    assert texto.startswith("texto continuo")


def test_consulta_sin_coincidencias_arranca_al_principio():
    cuerpo = (
        "Alpha beta gamma. Delta epsilon zeta. "
        "Eta theta iota. Kappa lambda mu."
    )
    texto, _ = extracto(cuerpo, "zzzz no match")
    assert texto.startswith("Alpha")


def test_regresion_stella_cliente_sin_breadcrumb():
    """Pregunta de tuning: no repetir ruta indexada ni cortar a mitad."""
    cuerpo = (
        "Para agregar un cliente, abrí el menú Clientes y pulsá Nuevo. "
        "Completá nombre, mail y lista de precios. "
        "Guardá los cambios para que quede disponible en pedidos."
    )
    texto, _ = extracto(cuerpo, "cómo agrego un cliente")
    assert " › " not in texto
    assert not texto.startswith("STELLA")
    assert texto[0].isupper() or texto[0].isdigit()
    assert texto.endswith((".", "!", "?", ":")) or texto.endswith((".",))


@pytest.fixture(scope="module")
def retriever_bm25():
    return HybridRetriever()


def test_regresion_gold_stella_cliente_real(retriever_bm25):
    """Caso de Lautaro: pregunta de gold_tuning sobre agregar cliente."""
    q = "¿Cómo agrego un cliente nuevo al sistema?"
    hits = retriever_bm25.bm25(q, 5, proyecto="stella")
    assert hits
    hit = hits[0]
    cuerpo = _cuerpo(hit)
    texto, _ = extracto(cuerpo, q)
    viejo = _snippet(hit["text"], q)
    assert " › " not in texto.split("\n", 1)[0] or not texto.startswith("STELLA")
    assert not texto.startswith("…")
    assert _empieza_bien(texto)
    assert _termina_bien(texto) or _es_tabla(texto)
    # El snippet viejo solía arrastrar breadcrumb o cortar con ….
    assert texto != viejo or " › " in viejo or viejo.startswith("…")


def test_metricas_extracto_sobre_gold(retriever_bm25):
    """Pisos de calidad de presentación (BM25, sin red)."""
    casos = []
    for path in _GOLD:
        for entry in json.loads(path.read_text(encoding="utf-8")):
            if entry.get("vacio"):
                continue
            casos.append(entry)

    n = len(casos)
    sin_pref = empieza = termina = con_termino = 0
    largos_ok = 0
    for entry in casos:
        hits = retriever_bm25.bm25(
            entry["q"], 5, proyecto=entry.get("proyecto"),
        )
        if not hits:
            # Sin hits no hay extracto que medir; no suma al denominador útil.
            n -= 1
            continue
        hit = hits[0]
        cuerpo = _cuerpo(hit)
        texto, _ = extracto(cuerpo, entry["q"])
        if _sin_breadcrumb(texto, hit):
            sin_pref += 1
        if _empieza_bien(texto):
            empieza += 1
        if _termina_bien(texto) or _es_tabla(texto):
            termina += 1
        if _es_tabla(texto) or len(texto) <= 400:
            largos_ok += 1
        terms = _terminos(entry["q"])
        cuerpo_n = _norm(cuerpo)
        relevantes = [t for t in terms if t in cuerpo_n]
        if not relevantes or any(t in _norm(texto) for t in relevantes):
            con_termino += 1

    assert n > 0
    assert sin_pref / n >= 1.0
    assert empieza / n >= 0.95
    assert termina / n >= 0.95
    assert largos_ok / n >= 1.0
    assert con_termino / n >= 0.90
