import assert from 'node:assert/strict'
import { describe, it } from 'node:test'
import { MODOS_AYUDA, ayudaDeModo } from './modos.js'

describe('MODOS_AYUDA', () => {
  it('cada modo tiene texto no vacío, ≤120 chars y distinto', () => {
    const keys = Object.keys(MODOS_AYUDA)
    assert.deepEqual(keys.sort(), ['fragmentos', 'sintetica'])
    for (const key of keys) {
      const texto = MODOS_AYUDA[key]
      assert.equal(typeof texto, 'string')
      assert.ok(texto.trim().length > 0, `${key} vacío`)
      assert.ok(texto.length <= 120, `${key} demasiado largo: ${texto.length}`)
    }
    assert.notEqual(MODOS_AYUDA.sintetica, MODOS_AYUDA.fragmentos)
  })

  it('ayudaDeModo refleja el modo activo', () => {
    assert.equal(ayudaDeModo('sintetica'), MODOS_AYUDA.sintetica)
    assert.equal(ayudaDeModo('fragmentos'), MODOS_AYUDA.fragmentos)
    assert.equal(ayudaDeModo('otro'), '')
  })
})
