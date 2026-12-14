import assert from 'node:assert/strict'
import { describe, it } from 'node:test'
import {
  etiquetaRuta,
  esPdfUrl,
  fuentesPlegadas,
  labelFuentes,
  labelMasFragmentos,
  labelPdf,
  particionHits,
  rutaCortaHit,
  textoCuerpo,
  textoExtracto,
  tieneTablaMarkdown,
  urlPublica,
} from './fragmentos.js'

describe('particionHits', () => {
  it('separa principal y resto', () => {
    const { principal, resto } = particionHits([{ chunk_id: 'a' }, { chunk_id: 'b' }])
    assert.equal(principal.chunk_id, 'a')
    assert.equal(resto.length, 1)
  })

  it('lista vacía', () => {
    assert.deepEqual(particionHits([]), { principal: null, resto: [] })
  })
})

describe('ruta y extracto', () => {
  it('ruta_corta y página', () => {
    assert.equal(
      etiquetaRuta({ ruta_corta: 'A › B', pagina: 3 }),
      'A › B · pág. 3',
    )
  })

  it('fallback de ruta desde array', () => {
    assert.equal(rutaCortaHit({ ruta: ['uno', 'dos', 'tres'] }), 'dos › tres')
  })

  it('prefiere extracto sobre snippet', () => {
    assert.equal(
      textoExtracto({ extracto: 'bueno', snippet: 'malo' }),
      'bueno',
    )
  })

  it('cuerpo sin prefijo', () => {
    assert.equal(textoCuerpo({ cuerpo: 'cuerpo', text: 'prefijo' }), 'cuerpo')
  })
})

describe('urls y labels', () => {
  it('arma url relativa con BASE_URL', () => {
    assert.equal(
      urlPublica({ url: 'corpus/x.pdf#page=2' }, '/asistente/'),
      '/asistente/corpus/x.pdf#page=2',
    )
  })

  it('detecta PDF y etiqueta', () => {
    assert.equal(esPdfUrl('corpus/a.pdf#page=1'), true)
    assert.equal(labelPdf(4), 'Abrir el PDF en la pág. 4')
  })

  it('labels de pliegue', () => {
    assert.equal(labelMasFragmentos(4), 'Ver 4 fragmentos más')
    assert.equal(labelFuentes(5), 'Fuentes (5)')
    assert.equal(fuentesPlegadas('hola'), true)
    assert.equal(fuentesPlegadas(''), false)
  })

  it('detecta tabla markdown', () => {
    assert.equal(tieneTablaMarkdown('| a | b |\n|---|---|'), true)
    assert.equal(tieneTablaMarkdown('sin tabla'), false)
  })
})
