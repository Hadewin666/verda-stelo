// Service Worker: macht die App offline-faehig und installierbar (PWA)
import { timestamp, files, shell } from "@sapper/service-worker"

// Unterordner, in dem die App liegt ("" oder z. B. "/verda-stelo")
const BASIS = new URL(self.registration.scope).pathname.replace(/\/$/, "")

// Der Speicher gilt fuer die ganze Domain (bei GitHub Pages auch fuer andere
// Projekte), deshalb eigene Namen und nur eigene Eintraege aufraeumen
const EIGENE = /^(verdastelo-|(cache|offline)\d+$)/
const ASSETS = `verdastelo-app-${timestamp}`
const RUNTIME = `verdastelo-seiten-${timestamp}`
// Sprachdateien aendern sich unter demselben Namen nie: Updates behalten sie
const SPRACHE = "verdastelo-sprache"

const alle = shell
  .concat(files)
  .filter(
    (file) =>
      !file.includes("/files/") && !file.includes("..") && !file.endsWith(".map")
  )
  .map((file) => BASIS + file)
const istSprache = (pfad) => pfad.startsWith(`${BASIS}/voice/`)

// App-Code, Toene, Icons vorab laden (Schriften kommen bei Bedarf)
const toCache = alle.filter((pfad) => !istSprache(pfad))
const cached = new Set(toCache)
const sprachdateien = alle.filter(istSprache)

// Die rund 25 MB Sprachausgabe laden im Hintergrund nach, damit der erste
// Besuch schnell geht. Bricht das ab, geht es spaeter weiter.
let laedtSprache = null
let spracheFertig = false
let letzterVersuch = 0
const ladeSprache = () => {
  if (spracheFertig) return null
  if (!laedtSprache && Date.now() - letzterVersuch > 60000) {
    letzterVersuch = Date.now()
    laedtSprache = (async () => {
      const cache = await caches.open(SPRACHE)
      const gewollt = new Set(sprachdateien)
      const vorhanden = new Set()
      for (const anfrage of await cache.keys()) {
        const { pathname } = new URL(anfrage.url)
        if (gewollt.has(pathname)) vorhanden.add(pathname)
        else await cache.delete(anfrage)
      }
      const fehlt = sprachdateien.filter((pfad) => !vorhanden.has(pfad))
      for (let i = 0; i < fehlt.length; i += 8) {
        await cache.addAll(fehlt.slice(i, i + 8))
      }
      spracheFertig = true
    })()
      .catch(() => {})
      .then(() => {
        laedtSprache = null
      })
  }
  return laedtSprache
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(ASSETS)
      .then((cache) => cache.addAll(toCache))
      .then(() => self.skipWaiting())
  )
})

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then(async (keys) => {
      for (const key of keys) {
        if (EIGENE.test(key) && ![ASSETS, RUNTIME, SPRACHE].includes(key)) {
          await caches.delete(key)
        }
      }
      await self.clients.claim()
    })
  )
})

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET" || event.request.headers.has("range")) return

  const url = new URL(event.request.url)
  if (!url.protocol.startsWith("http")) return
  if (url.origin !== self.location.origin) return
  if (url.pathname.startsWith(`${BASIS}/api/`)) return

  // Hier statt in "activate": dort wuerden alle Anfragen darauf warten
  event.waitUntil(ladeSprache())

  // Vorab geladene Dateien direkt aus dem Cache
  if (cached.has(url.pathname)) {
    event.respondWith(
      caches.match(event.request).then((hit) => hit || fetch(event.request))
    )
    return
  }

  if (istSprache(url.pathname)) {
    event.respondWith(
      caches.open(SPRACHE).then(async (cache) => {
        const hit = await cache.match(event.request)
        if (hit) return hit
        const response = await fetch(event.request)
        if (response.ok) cache.put(event.request, response.clone())
        return response
      })
    )
    return
  }

  // Alles andere: zuerst Netz, sonst Cache, bei Seiten notfalls die App-Shell
  event.respondWith(
    caches.open(RUNTIME).then(async (cache) => {
      try {
        const response = await fetch(event.request)
        if (response.ok) cache.put(event.request, response.clone())
        return response
      } catch (err) {
        const hit = await cache.match(event.request)
        if (hit) return hit
        if (event.request.mode === "navigate") {
          const shellPage = await caches.match(`${BASIS}/service-worker-index.html`)
          if (shellPage) return shellPage
        }
        throw err
      }
    })
  )
})
