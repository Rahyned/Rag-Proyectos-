"""Extracto legible del cuerpo: límites de oración, tablas y fallbacks."""

from app.services.extracto import extracto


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
