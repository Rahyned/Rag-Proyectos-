import { useEffect, useId, useRef, useState } from 'react'
import { fetchGuia } from '../lib/api'
import {
  esPdfUrl,
  etiquetaRuta,
  labelPdf,
  urlPublica,
} from '../lib/fragmentos'
import { renderMarkdown } from '../lib/markdown'

/**
 * Panel de sección completa bajo / junto al fragmento.
 * @param {{ chunkId: string, onCerrar: () => void, volverFocoRef?: React.RefObject }} props
 */
export default function PanelGuia({ chunkId, onCerrar, volverFocoRef }) {
  const tituloId = useId()
  const panelRef = useRef(null)
  const [estado, setEstado] = useState({ fase: 'cargando', data: null, error: '' })
  const [pedido, setPedido] = useState(chunkId)
  const [intento, setIntento] = useState(0)

  useEffect(() => {
    setPedido(chunkId)
  }, [chunkId])

  useEffect(() => {
    const ctrl = new AbortController()
    setEstado({ fase: 'cargando', data: null, error: '' })
    fetchGuia(pedido, ctrl.signal)
      .then((data) => setEstado({ fase: 'ok', data, error: '' }))
      .catch((err) => {
        if (err.name === 'AbortError') return
        setEstado({
          fase: 'error',
          data: null,
          error: err.message || 'No se pudo cargar la sección.',
        })
      })
    return () => ctrl.abort()
  }, [pedido, intento])

  useEffect(() => {
    if (estado.fase === 'ok' || estado.fase === 'error') {
      panelRef.current?.focus()
    }
  }, [estado.fase, pedido])

  function cerrar() {
    onCerrar()
    queueMicrotask(() => volverFocoRef?.current?.focus())
  }

  const data = estado.data
  const pdfUrl = data ? urlPublica(data, import.meta.env.BASE_URL) : null
  const mostrarPdf = esPdfUrl(pdfUrl)

  return (
    <aside
      className="panel-guia"
      ref={panelRef}
      tabIndex={-1}
      role="region"
      aria-labelledby={tituloId}
    >
      <div className="panel-guia-head">
        <h3 id={tituloId} className="panel-guia-titulo">
          {data?.ruta_corta || data?.doc_titulo || 'Guía'}
        </h3>
        <button type="button" className="btn-accion" onClick={cerrar}>
          Cerrar
        </button>
      </div>

      {estado.fase === 'cargando' && (
        <p className="pending" role="status">Buscando la sección…</p>
      )}

      {estado.fase === 'error' && (
        <p className="error" role="alert">
          {estado.error}{' '}
          <button
            type="button"
            className="linkish"
            onClick={() => setIntento((n) => n + 1)}
          >
            Reintentar
          </button>
        </p>
      )}

      {estado.fase === 'ok' && data && (
        <>
          {data.pagina ? (
            <p className="frag-ruta">{etiquetaRuta(data)}</p>
          ) : null}
          <div
            className="panel-guia-cuerpo"
            dangerouslySetInnerHTML={{ __html: renderMarkdown(data.texto || '') }}
          />
          <div className="panel-guia-nav">
            <button
              type="button"
              className="btn-accion"
              disabled={!data.anterior}
              onClick={() => data.anterior && setPedido(data.anterior.chunk_id)}
            >
              Sección anterior
            </button>
            <button
              type="button"
              className="btn-accion"
              disabled={!data.siguiente}
              onClick={() => data.siguiente && setPedido(data.siguiente.chunk_id)}
            >
              Sección siguiente
            </button>
          </div>
          {mostrarPdf && (
            <p className="panel-guia-pdf">
              <a href={pdfUrl} target="_blank" rel="noreferrer">
                {labelPdf(data.pagina)}
              </a>
            </p>
          )}
        </>
      )}
    </aside>
  )
}
