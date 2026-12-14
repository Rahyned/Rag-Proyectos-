/** ¿Se puede enviar la pregunta con el selector actual? */
export function puedeConsultar(proyecto, texto, busy = false) {
  return Boolean(proyecto && String(texto).trim() && !busy)
}

/**
 * Aplica la elección del selector. Ignora el placeholder vacío.
 * @returns {{ proyecto: string, listo: boolean }}
 */
export function elegirProyecto(proyectoId, texto = '', busy = false) {
  const proyecto = proyectoId && proyectoId !== 'todos' ? String(proyectoId) : ''
  return {
    proyecto,
    listo: puedeConsultar(proyecto, texto, busy),
  }
}

/**
 * ¿Hay que reiniciar el chat al cambiar de proyecto?
 * El placeholder vacío no reinicia nada.
 * @returns {{ reiniciar: boolean, aviso: string | null }}
 */
export function cambioDeProyecto(anterior, nuevo, hayMensajes, nombreNuevo = '') {
  const prev = anterior && anterior !== 'todos' ? String(anterior) : ''
  const next = nuevo && nuevo !== 'todos' ? String(nuevo) : ''
  if (!next || next === prev) {
    return { reiniciar: false, aviso: null }
  }
  if (!hayMensajes) {
    return { reiniciar: false, aviso: null }
  }
  const nombre = nombreNuevo || next
  return {
    reiniciar: true,
    aviso: `Cambiaste a ${nombre}. Empezamos una conversación nueva.`,
  }
}
