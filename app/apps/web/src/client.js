import * as sapper from "@sapper/app"
import "./mystyles.scss"
// Einstellungen laden und Hell/Dunkel anwenden
import "./prefs"
import "./i18n"
import { library, dom } from "@fortawesome/fontawesome-svg-core"
import {
  faVolumeUp,
  faCheckSquare,
  faDumbbell,
  faStar,
  faUser,
  faLock,
  faEnvelope,
  faHeart,
  faSpinner,
  faCircleArrowRight,
  faCircleArrowLeft,
} from "@fortawesome/free-solid-svg-icons"
import { faTwitter } from "@fortawesome/free-brands-svg-icons"

library.add(faVolumeUp)
library.add(faCheckSquare)
library.add(faDumbbell)
library.add(faTwitter)
library.add(faStar)
library.add(faUser)
library.add(faLock)
library.add(faEnvelope)
library.add(faHeart)
library.add(faSpinner)
library.add(faCircleArrowRight)
library.add(faCircleArrowLeft)
dom.watch()

sapper.start({
  target: document.querySelector("#sapper"),
})

// Nur in der Android-App: gelernte Woerter mit der App Alivo teilen
if (window.VerdaStelo && window.VerdaStelo.exchangeWords) {
  import("./alivo").then(({ starteAustausch }) => starteAustausch(window.VerdaStelo))
}

if (!window.isCypress) {
  require("@openfonts/noto-sans_all")
}
