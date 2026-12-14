/** Lógica pura de presentación de fragmentos (sin React). */

export function particionHits(hits) {
  const lista = Array.isArray(hits) ? hits : []
  if (lista.length === 0) return { principal: null, resto: [] }
  return { principal: lista[0], resto: lista.slice(1) }
}

export function rutaCortaHit(hit) {
  if (!hit) return ''
  if (hit.ruta_corta) return String(hit.ruta_corta)
  if (Array.isArray(hit.ruta) && hit.ruta.length) {
    return hit.ruta.slice(-2).join(' › ')
  }
  return ''
}

export function etiquetaRuta(hit) {
  const ruta = rutaCortaHit(hit)
  const pag = hit?.pagina ?? hit?.page
  if (typeof pag === 'number' && pag > 0) {
    return ruta ? `${ruta} · pág. ${pag}` : `pág. ${pag}`
  }
  return ruta
}

export function textoExtracto(hit) {
  if (!hit) return ''
  if (hit.extracto) return String(hit.extracto)
  if (hit.snippet) return String(hit.snippet)
  const cuerpo = hit.cuerpo ?? hit.text ?? ''
  return String(cuerpo).slice(0, 320)
}

export function textoCuerpo(hit) {
  if (!hit) return ''
  return String(hit.cuerpo ?? hit.text ?? '')
}

export function urlPublica(hit, baseUrl = '/') {
  if (!hit?.url) return null
  const url = String(hit.url)
  if (url.startsWith('http://') || url.startsWith('https://')) return url
  const base = baseUrl.endsWith('/') ? baseUrl : `${baseUrl}/`
  return `${base}${url.replace(/^\//, '')}`
}

export function esPdfUrl(url) {
  if (!url) return false
  return /\.pdf(?:#|$)/i.test(url)
}

export function labelPdf(pagina) {
  if (typeof pagina === 'number' && pagina > 0) {
    return `Abrir el PDF en la pág. ${pagina}`
  }
  return 'Abrir el PDF'
}

export function labelMasFragmentos(n) {
  if (n === 1) return 'Ver 1 fragmento más'
  return `Ver ${n} fragmentos más`
}

export function labelFuentes(n) {
  return `Fuentes (${n})`
}

/** ¿Las fuentes van todas dentro de un details (modo sintética con texto)? */
export function fuentesPlegadas(hayRespuestaSintetica) {
  return Boolean(hayRespuestaSintetica)
}

export function tieneTablaMarkdown(texto) {
  if (!texto) return false
  return /^\|.+\|/m.test(texto)
}
