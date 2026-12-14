import { useId, useRef, useState } from 'react'
import {
  etiquetaRuta,
  textoCuerpo,
  textoExtracto,
  tieneTablaMarkdown,
} from '../lib/fragmentos'
import { renderMarkdown } from '../lib/markdown'
import PanelGuia from './PanelGuia'

/**
 * @param {{ hit: object, destacado?: boolean, sinRuta?: boolean }} props
 */
export default function Fragmento({ hit, destacado = false, sinRuta = false }) {
  const [expandido, setExpandido] = useState(false)
  const [guiaAbierta, setGuiaAbierta] = useState(false)
  const guiaBtnRef = useRef(null)
  const panelId = useId()

  const extracto = textoExtracto(hit)
  const cuerpo = textoCuerpo(hit)
  const mostrarTabla = tieneTablaMarkdown(expandido ? cuerpo : extracto)
  const contenido = expandido ? cuerpo : extracto

  return (
    <article className={destacado ? 'fragmento fragmento-principal' : 'fragmento'}>
      {!sinRuta && <p className="frag-ruta">{etiquetaRuta(hit)}</p>}
      <div
        className={mostrarTabla ? 'frag-texto frag-tabla' : 'frag-texto'}
        dangerouslySetInnerHTML={{ __html: renderMarkdown(contenido) }}
      />
      <div className="frag-acciones">
        <button
          type="button"
          className="btn-accion"
          aria-expanded={expandido}
          onClick={() => setExpandido((v) => !v)}
          disabled={!cuerpo || cuerpo === extracto}
        >
          {expandido ? 'Ocultar fragmento completo' : 'Ver fragmento completo'}
        </button>
        <button
          type="button"
          className="btn-accion"
          ref={guiaBtnRef}
          aria-expanded={guiaAbierta}
          aria-controls={guiaAbierta ? panelId : undefined}
          onClick={() => setGuiaAbierta((v) => !v)}
        >
          Ver en la guía
        </button>
      </div>
      {guiaAbierta && (
        <div id={panelId}>
          <PanelGuia
            chunkId={hit.chunk_id}
            onCerrar={() => setGuiaAbierta(false)}
            volverFocoRef={guiaBtnRef}
          />
        </div>
      )}
    </article>
  )
}
