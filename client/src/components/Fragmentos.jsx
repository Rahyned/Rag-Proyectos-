import {
  etiquetaRuta,
  fuentesPlegadas,
  labelFuentes,
  labelMasFragmentos,
  particionHits,
} from '../lib/fragmentos'
import Fragmento from './Fragmento'

function HitSecundario({ hit }) {
  return (
    <details className="frag-secundario">
      <summary>{etiquetaRuta(hit) || hit.citation || 'Fragmento'}</summary>
      <Fragmento hit={hit} sinRuta />
    </details>
  )
}

/**
 * @param {{ hits: object[], respuestaSintetica?: string }} props
 */
export default function Fragmentos({ hits, respuestaSintetica = '' }) {
  const lista = Array.isArray(hits) ? hits : []
  const plegado = fuentesPlegadas(respuestaSintetica)
  const { principal, resto } = particionHits(lista)

  if (lista.length === 0) return null

  if (plegado) {
    return (
      <details className="fuentes-details">
        <summary>{labelFuentes(lista.length)}</summary>
        <div className="fuentes-lista">
          {lista.map((h, i) => (
            i === 0
              ? <Fragmento key={h.chunk_id} hit={h} destacado />
              : <HitSecundario key={h.chunk_id} hit={h} />
          ))}
        </div>
      </details>
    )
  }

  return (
    <div className="fuentes-bloque">
      {principal && <Fragmento hit={principal} destacado />}
      {resto.length > 0 && (
        <details className="fuentes-details">
          <summary>{labelMasFragmentos(resto.length)}</summary>
          <div className="fuentes-lista">
            {resto.map((h) => (
              <HitSecundario key={h.chunk_id} hit={h} />
            ))}
          </div>
        </details>
      )}
    </div>
  )
}
