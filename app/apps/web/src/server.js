import sirv from "sirv"
import polka from "polka"
import compression from "compression"
import * as sapper from "@sapper/server"
import "./i18n"

// eslint-disable-next-line no-undef
const { PORT, NODE_ENV } = process.env
// Unterordner, in dem die App liegt (GitHub Pages: "verda-stelo"), sonst leer
const BASIS = process.env.WEB_BASIS || "" // eslint-disable-line no-undef
const dev = NODE_ENV === "development"

polka() // You can also use Express
  .use(
    `/${BASIS}`,
    compression({ threshold: 0 }),
    sirv("static", { dev }),
    sapper.middleware()
  )
  .listen(PORT, (err) => {
    if (err) console.log("error", err)
  })
