// Service Worker: macht die App offline-faehig und installierbar (PWA)
import { timestamp, files, shell } from "@sapper/service-worker"

const ASSETS = `cache${timestamp}`
const RUNTIME = `offline${timestamp}`

// App-Code, Sprachausgabe, Toene, Icons vorab laden (Schriften kommen bei Bedarf)
const toCache = shell
  .concat(files)
  .filter(
    (file) =>
      !file.includes("/files/") && !file.includes("..") && !file.endsWith(".map")
  )
const cached = new Set(toCache)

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
        if (key !== ASSETS && key !== RUNTIME) await caches.delete(key)
      }
      self.clients.claim()
    })
  )
})

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET" || event.request.headers.has("range")) return

  const url = new URL(event.request.url)
  if (!url.protocol.startsWith("http")) return
  if (url.origin !== self.location.origin) return
  if (url.pathname.startsWith("/api/")) return

  // Vorab geladene Dateien direkt aus dem Cache
  if (cached.has(url.pathname)) {
    event.respondWith(
      caches.match(event.request).then((hit) => hit || fetch(event.request))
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
          const shellPage = await caches.match("/service-worker-index.html")
          if (shellPage) return shellPage
        }
        throw err
      }
    })
  )
})
