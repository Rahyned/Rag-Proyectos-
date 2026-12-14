/** Textos de ayuda del selector de modo de respuesta. */

export const MODOS_AYUDA = {
  sintetica:
    'Redacta una respuesta corta con IA a partir de la guía y te muestra las fuentes que usó.',
  fragmentos:
    'Te muestra el pasaje exacto de la guía que mejor responde tu pregunta, tal como está escrito.',
}

/** Texto de ayuda para el modo activo (fallback vacío si no existe). */
export function ayudaDeModo(modo) {
  return MODOS_AYUDA[modo] || ''
}
