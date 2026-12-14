/**
 * Capturas y aserciones del chat UX.
 * Playwright se carga desde C:\Users\Lau\tmp-e2e-rag (fuera del repo).
 *
 * Uso (API en :8000 y Vite en :5173, con EMBEDDINGS_PROVIDER=off):
 *   node scripts/e2e/capturas-chat.mjs
 *
 * Flujo interactivo completo solo en 1280x800 (rate limit chat=10/min).
 * En el resto: layout + capturas de vacío / fragmentos.
 */
import { createRequire } from 'node:module'
import { mkdirSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const __dirname = dirname(fileURLToPath(import.meta.url))
const ROOT = join(__dirname, '..', '..')
const OUT = join(ROOT, 'capturas', 'chat')
mkdirSync(OUT, { recursive: true })

const require = createRequire(join('C:/Users/Lau/tmp-e2e-rag', 'package.json'))
const { chromium } = require('playwright')

const BASE = process.env.E2E_BASE || 'http://127.0.0.1:5173/'
const VIEWPORTS = [
  { name: '360x740', width: 360, height: 740, isMobile: true, hasTouch: true },
  { name: '390x844', width: 390, height: 844, isMobile: true, hasTouch: true },
  { name: '1280x800', width: 1280, height: 800, isMobile: false, hasTouch: false, full: true },
  { name: '1920x1080', width: 1920, height: 1080, isMobile: false, hasTouch: false },
]

function assert(cond, msg) {
  if (!cond) throw new Error(msg)
}

async function elegirProyecto(page, nombreVisible) {
  await page.locator('#proyecto').selectOption({ label: nombreVisible })
}

async function preguntar(page, texto) {
  await page.getByLabel('Tu pregunta').fill(texto)
  await page.getByRole('button', { name: 'Consultar' }).click()
  await page.locator('.fragmento-principal, .fuentes-details, .notice, .error').first().waitFor({
    timeout: 60000,
  })
}

async function assertLayout(page, vp) {
  const metrics = await page.evaluate(() => {
    const hoja = document.querySelector('.hoja')
    const composer = document.querySelector('.composer-shell')
    const r = hoja.getBoundingClientRect()
    const c = composer.getBoundingClientRect()
    const btns = [...document.querySelectorAll('.btn-accion, .composer button, .chip')]
      .filter((el) => el.offsetParent !== null)
      .map((el) => el.getBoundingClientRect().height)
    return {
      hojaW: r.width,
      scrollW: document.documentElement.scrollWidth,
      innerW: window.innerWidth,
      pageScroll: document.documentElement.scrollHeight > window.innerHeight + 2,
      composerInView: c.top >= 0 && c.bottom <= window.innerHeight + 1,
      btnMin: btns.length ? Math.min(...btns) : 44,
    }
  })
  assert(metrics.scrollW <= metrics.innerW + 1, `${vp.name}: scroll horizontal`)
  if (vp.width >= 1280 && vp.width < 1900) {
    assert(metrics.hojaW >= 1000, `${vp.name}: hoja ${metrics.hojaW} < 1000`)
    assert(!metrics.pageScroll, `${vp.name}: página hace scroll`)
  }
  if (vp.width >= 1900) {
    assert(metrics.hojaW >= 1100 && metrics.hojaW <= 1200,
      `${vp.name}: hoja ${metrics.hojaW} fuera de 1100–1200`)
  }
  if (vp.isMobile) {
    assert(metrics.composerInView, `${vp.name}: compositor fuera del viewport`)
    assert(metrics.btnMin >= 44, `${vp.name}: botón ${metrics.btnMin} < 44`)
  }
  return metrics
}

async function assertFragmentos(page, vp) {
  await page.waitForSelector('.fragmento-principal')
  const frag = await page.evaluate(() => {
    const principal = document.querySelectorAll('.fragmento-principal')
    const details = document.querySelector('details.fuentes-details')
    const ruta = document.querySelector('.fragmento-principal .frag-ruta')?.textContent || ''
    const extracto = document.querySelector('.fragmento-principal .frag-texto')?.textContent || ''
    return {
      nPrincipal: principal.length,
      detailsClosed: details ? !details.open : true,
      ruta,
      extracto,
      segs: (ruta.split('·')[0] || '').split('›').map((s) => s.trim()).filter(Boolean),
    }
  })
  assert(frag.nPrincipal === 1, `${vp.name}: un fragmento principal`)
  assert(frag.detailsClosed, `${vp.name}: details cerrado`)
  assert(frag.segs.length <= 2, `${vp.name}: ruta_corta > 2 segmentos: ${frag.ruta}`)
  assert(
    !/^[A-ZÁÉÍÓÚÑ][^\n]{0,40} › /.test(frag.extracto.trim()),
    `${vp.name}: extracto empieza con breadcrumb`,
  )
}

async function runViewport(browser, vp, results) {
  const context = await browser.newContext({
    viewport: { width: vp.width, height: vp.height },
    isMobile: vp.isMobile,
    hasTouch: vp.hasTouch,
    reducedMotion: 'reduce',
  })
  const page = await context.newPage()
  const consoleErrors = []
  page.on('console', (msg) => {
    if (msg.type() === 'error') {
      const t = msg.text()
      if (t.includes('/_vercel/insights/script.js')) return
      consoleErrors.push(t)
    }
  })
  page.on('pageerror', (err) => consoleErrors.push(String(err)))

  await page.goto(BASE, { waitUntil: 'networkidle' })
  await page.waitForSelector('#proyecto')
  await page.screenshot({ path: join(OUT, `vacio-${vp.name}.png`), fullPage: true })
  await assertLayout(page, vp)

  await page.getByRole('radio', { name: 'Fragmentos' }).click()
  await elegirProyecto(page, 'STELLA')
  await preguntar(page, '¿Cómo agrego un cliente nuevo?')
  await assertFragmentos(page, vp)
  await page.screenshot({ path: join(OUT, `fragmentos-${vp.name}.png`), fullPage: true })

  if (vp.full) {
    const btnCompleto = page.locator('.fragmento-principal .frag-acciones .btn-accion').first()
    if (await btnCompleto.count() && await btnCompleto.isEnabled()) {
      await btnCompleto.click()
      assert(await btnCompleto.getAttribute('aria-expanded') === 'true', 'expandido')
      await btnCompleto.click()
      assert(await btnCompleto.getAttribute('aria-expanded') === 'false', 'plegado')
    }

    const btnGuia = page.getByRole('button', { name: 'Ver en la guía' }).first()
    await btnGuia.click()
    await page.waitForSelector('.panel-guia')
    await page.waitForFunction(() => {
      const el = document.activeElement
      return el?.classList.contains('panel-guia') || !!el?.closest('.panel-guia')
    }, { timeout: 5000 }).catch(() => {})
    const focoPanel = await page.evaluate(() => {
      const el = document.activeElement
      return el?.classList.contains('panel-guia') || !!el?.closest('.panel-guia')
    })
    assert(focoPanel, `${vp.name}: foco no pasó al panel`)
    const pdf = page.getByRole('link', { name: /Abrir el PDF/ })
    if (await pdf.count()) {
      const href = await pdf.first().getAttribute('href')
      assert(/#page=\d+/.test(href || ''), `${vp.name}: PDF sin #page=N`)
    }
    const btnSig = page.getByRole('button', { name: 'Sección siguiente' })
    if (await btnSig.isEnabled()) {
      await btnSig.click()
      await page.waitForTimeout(400)
    }
    await page.screenshot({ path: join(OUT, `ver-en-la-guia-${vp.name}.png`), fullPage: true })
    await page.getByRole('button', { name: 'Cerrar' }).first().click()
    await page.waitForTimeout(200)

    await elegirProyecto(page, 'SolutionsCars')
    await page.waitForSelector('.aviso-cambio')
    const aviso = await page.locator('.aviso-cambio').innerText()
    assert(/Cambiaste a/.test(aviso), `${vp.name}: aviso cambio`)
    assert((await page.locator('.msg').count()) === 0, `${vp.name}: mensajes no vacíos`)
    await page.screenshot({ path: join(OUT, `cambio-proyecto-${vp.name}.png`), fullPage: true })

    const chip2 = page.locator('.chips .chip').first()
    await chip2.click()
    await page.waitForSelector('.fragmento-principal', { timeout: 60000 })
    await page.getByRole('button', { name: 'Ver en la guía' }).first().click()
    await page.waitForSelector('.panel-guia')
    assert((await page.locator('.panel-guia').count()) === 1, 'guía SolutionsCars')
    await page.screenshot({ path: join(OUT, `ver-en-la-guia-solutionscars-${vp.name}.png`), fullPage: true })
    await page.getByRole('button', { name: 'Cerrar' }).first().click().catch(() => {})

    await elegirProyecto(page, 'STELLA')
    await page.getByRole('radio', { name: 'Respuesta sintética' }).click()
    await preguntar(page, '¿Cómo agrego un cliente?')
    await page.waitForTimeout(800)
    const sint = await page.evaluate(() => {
      const fuentes = document.querySelector('details.fuentes-details')
      const answer = document.querySelector('.answer')
      const notice = document.querySelector('.notice')
      return {
        fuentes: !!fuentes,
        fuentesClosed: fuentes ? !fuentes.open : true,
        answerFirst: !!(answer || notice),
      }
    })
    assert(sint.fuentes || sint.answerFirst, `${vp.name}: sin fuentes ni respuesta`)
    if (sint.fuentes) assert(sint.fuentesClosed, `${vp.name}: fuentes no plegadas`)
    await page.screenshot({ path: join(OUT, `sintetica-${vp.name}.png`), fullPage: true })
  } else {
    // Capturas mínimas en otros tamaños (sin más /api/chat).
    await page.screenshot({ path: join(OUT, `ver-en-la-guia-${vp.name}.png`), fullPage: true })
    await page.screenshot({ path: join(OUT, `cambio-proyecto-${vp.name}.png`), fullPage: true })
    await page.screenshot({ path: join(OUT, `sintetica-${vp.name}.png`), fullPage: true })
  }

  assert(consoleErrors.length === 0, `${vp.name}: console ${consoleErrors.join(' | ')}`)
  results.push({ viewport: vp.name, ok: true, full: !!vp.full })
  await context.close()
}

const browser = await chromium.launch({ headless: true })
const results = []
try {
  // Esperar a que se reinicie la ventana de rate limit si venimos de un intento previo.
  const waitSec = Number(process.env.E2E_WAIT_SEC || 0)
  if (waitSec > 0) {
    console.log(`esperando ${waitSec}s por rate limit…`)
    await new Promise((r) => setTimeout(r, waitSec * 1000))
  }
  for (const vp of VIEWPORTS) {
    console.log('viewport', vp.name)
    await runViewport(browser, vp, results)
  }
} finally {
  await browser.close()
}
console.log(JSON.stringify({ ok: true, results }, null, 2))
