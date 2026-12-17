// Andere richtige Wortstellungen bei den Wortbaustein-Aufgaben erkennen.
//
// Esperanto hat eine recht freie Wortstellung. Erlaubt werden hier:
//  * Adjektiv vor oder nach dem Nomen: "belan domon" = "domon belan"
//  * Zeitangaben und Adverbien vorne, vor/nach dem Verb oder am Ende:
//    "Hieraŭ mi vidis ŝin" = "Mi vidis ŝin hieraŭ", "Ĉu vi bone dormis?" = "Ĉu vi dormis bone?"
//  * Orts- und Zeitangaben mit Praeposition vorne oder am Ende:
//    "Ni naĝis en la lago" = "En la lago ni naĝis"
// Im Deutschen ist die Wortstellung strenger. Erlaubt wird nur, eine Angabe am
// Satzanfang nach hinten zu stellen: "Gestern habe ich ..." = "Ich habe gestern ..."
//
// Die Varianten werden aus der Musterloesung erzeugt (nicht aus der Antwort),
// deshalb wird nur akzeptiert, was sich wirklich aus einer richtigen Loesung ergibt.

const MAX_VARIANTEN = 3000

const norm = (t) =>
  t
    .toLowerCase()
    .replace(/['’‘`´]/g, "")
    .replace(/[!¡?¿,.;:"„“”‚«»‹›()…–—]/g, "")
    .trim()

const set = (s) => new Set(s.split(" "))

// ---------------------------------------------------------------- Esperanto

const PREP = set(
  "al de da en sur sub kun sen por pri ĉe apud el ĝis tra post antaŭ laŭ kontraŭ dum inter pro per je ekster super trans ĉirkaŭ krom malgraŭ anstataŭ po preter"
)
// haengen am vorigen Nomen: "leteron de mia patrino", "kastelon el sablo"
const PREP_AM_NOMEN = set("de da el por kun pri sen")
// duerfen mitsamt ihrer Gruppe an den Satzanfang oder ans Satzende
const PREP_BEWEGLICH = set("en al dum post antaŭ je sur sub apud ĉe ĝis tra laŭ")
const FRAGE = set(
  "kio kion kiu kiun kiuj kiujn kie kien kiam kial kiel kiom kies kia kian kiaj kiajn kioma kioman"
)
const NEBENSATZ = set("ke se ĉar kvankam")
const UND = set("kaj sed aŭ nek")
const VERGLEICH = set("ol")
// stehen fest vor dem, worauf sie sich beziehen
const PARTIKEL = set("ne ankaŭ nur eĉ ja jam ĵus ankoraŭ tamen do jen preskaŭ almenaŭ apenaŭ")
const VERSTAERKER = set("tre pli plej tro iom tiel tiom sufiĉe tute malpli malplej ege")
const ZEIT_ADV = set(
  "hieraŭ hodiaŭ morgaŭ nun baldaŭ ĉiam poste tiam iam neniam tuj antaŭhieraŭ postmorgaŭ"
)
const SONST = set("ho ha hm nu plu jes")
// Zeitadverbien auf -e (duerfen auch in Saetzen mit "esti" wandern)
const ZEIT_E = set("matene vespere nokte tage tagmeze posttagmeze antaŭtagmeze lunde marde merkrede ĵaŭde vendrede sabate dimanĉe")
const istZeit = (t) => ZEIT_ADV.has(t) || ZEIT_E.has(t)
const ZEIT_NOMEN = set(
  "tago nokto mateno vespero semajno monato jaro horo minuto momento semajnfino somero vintro printempo aŭtuno tagmezo noktomezo antaŭtagmezo posttagmezo lundo mardo merkredo ĵaŭdo vendredo sabato dimanĉo januaro februaro marto aprilo majo junio julio aŭgusto septembro oktobro novembro decembro"
)

const RE_BESITZ = /^(mi|vi|li|ŝi|ĝi|ni|ili|si|ci)aj?n?$/
const RE_KORREL_DET = /^(ki|ti|ĉi|neni|i)(uj?n?|aj?n?|es)$/
const RE_KORREL_NOM = /^(ki|ti|ĉi|neni|i)on?$/
const RE_PRON = /^(mi|vi|li|ŝi|ĝi|ni|ili|oni|si|ci)n?$/
const RE_ZAHL = /^(unu|du|tri|kvar|kvin|ses|sep|ok|naŭ|dek|cent|mil)+$/

function art(wort, gross) {
  const w = wort
  if (w === "ĉu") return "KOPF"
  if (FRAGE.has(w) || NEBENSATZ.has(w)) return "KOPF"
  if (UND.has(w)) return "UND"
  if (VERGLEICH.has(w)) return "UND"
  if (PREP.has(w)) return "PREP"
  if (PARTIKEL.has(w)) return "PART"
  if (VERSTAERKER.has(w)) return "VERST"
  if (SONST.has(w)) return "SONST"
  if (w === "la" || RE_BESITZ.test(w) || RE_KORREL_DET.test(w) || RE_ZAHL.test(w)) return "DET"
  if (RE_KORREL_NOM.test(w) || RE_PRON.test(w)) return "PRON"
  if (gross) return "NAME"
  if (ZEIT_ADV.has(w)) return "ADV"
  if (/(as|is|os|us|u)$/.test(w)) return "VERB"
  if (/i$/.test(w)) return "INF"
  if (/oj?n?$/.test(w)) return "NOMEN"
  if (/aj?n?$/.test(w)) return "ADJ"
  if (/e$/.test(w)) return "ADV"
  return "SONST"
}

const endung = (w, vokal) => {
  const m = w.match(new RegExp(vokal + "(j?)(n?)$"))
  return m ? m[1] + m[2] : null
}
const passt = (adj, nomen) => {
  const a = endung(adj, "a")
  return a !== null && a === endung(nomen, "o")
}

// Nominalgruppe ab Position i lesen
function leseNomen(w, i) {
  const vor = [] // Gruppen: Begleiter oder (Verstaerker +) Adjektiv
  const begleiter = []
  let j = i
  while (j < w.length) {
    const a = w[j].a
    if (a === "DET" && vor.length === 0) {
      begleiter.push(w[j].t)
      j++
    } else if ((a === "VERST" || a === "ADV") && j + 1 < w.length && w[j + 1].a === "ADJ") {
      vor.push([w[j].t, w[j + 1].t])
      j += 2
    } else if (a === "ADJ") {
      vor.push([w[j].t])
      j++
    } else break
  }
  let kopf = null
  let kopfArt = null
  if (j < w.length && (w[j].a === "NOMEN" || w[j].a === "PRON" || w[j].a === "NAME")) {
    kopf = w[j].t
    kopfArt = w[j].a
    j++
  }
  const nach = []
  if (kopf && kopfArt === "NOMEN") {
    while (j < w.length) {
      if (w[j].a === "ADJ" && passt(w[j].t, kopf)) {
        nach.push([w[j].t])
        j++
      } else if (
        (w[j].a === "VERST" || w[j].a === "ADV") &&
        j + 1 < w.length &&
        w[j + 1].a === "ADJ" &&
        passt(w[j + 1].t, kopf)
      ) {
        nach.push([w[j].t, w[j + 1].t])
        j += 2
      } else break
    }
  }
  if (j === i) return null
  return { ende: j, begleiter, vor, kopf, kopfArt, nach }
}

// Formen einer Nominalgruppe: Adjektive vor oder nach dem Nomen
function nomenFormen(np) {
  const flach = (gruppen) => [].concat(...gruppen)
  const original = [...np.begleiter, ...flach(np.vor), ...(np.kopf ? [np.kopf] : []), ...flach(np.nach)]
  const formen = [original]
  if (np.kopf && np.kopfArt === "NOMEN") {
    const adjs = np.vor.map((g) => g[g.length - 1])
    if (np.vor.length && !np.nach.length && adjs.every((a) => passt(a, np.kopf))) {
      formen.push([...np.begleiter, np.kopf, ...flach(np.vor)])
    }
    if (np.nach.length && !np.vor.length) {
      formen.push([...np.begleiter, ...flach(np.nach), np.kopf])
    }
  }
  return formen
}

// Satzglieder bilden. Jedes Glied: { formen: [[woerter]], typ, beweglich, einzeln }
function glieder(w) {
  const out = []
  let i = 0
  while (i < w.length) {
    const start = i
    const praefix = []
    while (i < w.length && w[i].a === "PART") {
      praefix.push(w[i].t)
      i++
    }
    if (i >= w.length) {
      out.push({ formen: [praefix], typ: "SONST", beweglich: false })
      break
    }
    const a = w[i].a
    let glied
    if (a === "KOPF" || a === "UND") {
      glied = { formen: [[w[i].t]], typ: a }
      i++
    } else if (a === "PREP") {
      const prep = w[i].t
      const np = leseNomen(w, i + 1)
      if (np) {
        glied = { formen: nomenFormen(np).map((f) => [prep, ...f]), typ: "PP", prep }
        i = np.ende
      } else if (i + 1 < w.length) {
        glied = { formen: [[prep, w[i + 1].t]], typ: "PP", prep }
        i += 2
      } else {
        glied = { formen: [[prep]], typ: "SONST" }
        i++
      }
    } else if (a === "VERB" || a === "INF") {
      const verben = []
      while (i < w.length && (w[i].a === "VERB" || w[i].a === "INF")) {
        verben.push(w[i].t)
        i++
      }
      glied = { formen: [verben], typ: "V", finit: a === "VERB", mehrere: verben.length > 1 }
    } else if (a === "ADV" && !(i + 1 < w.length && w[i + 1].a === "ADJ")) {
      glied = { formen: [[w[i].t]], typ: "ADV", zeit: istZeit(w[i].t) }
      i++
    } else {
      const np = leseNomen(w, i)
      if (np) {
        glied = { formen: nomenFormen(np), typ: np.kopf ? "NP" : "ADJP", np }
        i = np.ende
      } else {
        // Verstaerker vor Adverb ("tro rapide") oder Sonstiges
        const woerter = [w[i].t]
        i++
        if ((a === "VERST" || a === "ADV") && i < w.length && w[i].a === "ADV") {
          woerter.push(w[i].t)
          i++
        }
        glied = { formen: [woerter], typ: a === "VERST" || a === "ADV" ? "ADVP" : "SONST" }
      }
    }
    if (praefix.length) {
      glied.formen = glied.formen.map((f) => [...praefix, ...f])
      glied.praefix = true
    }
    // "de mia patrino", "el sablo" ... gehoert zum vorigen Nomen
    if (glied.typ === "PP" && PREP_AM_NOMEN.has(glied.prep) && !glied.praefix && out.length) {
      const vorher = out[out.length - 1]
      if (vorher.typ === "NP" || vorher.typ === "PP") {
        vorher.formen = kreuz(vorher.formen, glied.formen)
        vorher.verbunden = true
        continue
      }
    }
    out.push(glied)
    if (start === i) i++ // Sicherheit gegen Endlosschleifen
  }
  return out
}

function kreuz(a, b) {
  const out = []
  for (const x of a) for (const y of b) out.push([...x, ...y])
  return out
}

// Saetze an Kommas, Nebensatz-Woertern und "kaj/sed" (wenn ein Verb folgt) teilen
function teileSaetze(w, kommaNach) {
  const teile = []
  let aktuell = []
  const hatVerbAb = (k) => {
    for (let x = k; x < w.length; x++) {
      if (w[x].a === "VERB" || w[x].a === "INF") return true
      if (kommaNach[x] || NEBENSATZ.has(w[x].t)) return false
    }
    return false
  }
  for (let k = 0; k < w.length; k++) {
    const grenzeVor =
      aktuell.length &&
      (NEBENSATZ.has(w[k].t) ||
        (w[k].t === "kiam" && k > 0) ||
        (UND.has(w[k].t) && hatVerbAb(k + 1)))
    if (grenzeVor) {
      teile.push(aktuell)
      aktuell = []
    }
    aktuell.push(w[k])
    if (kommaNach[k]) {
      teile.push(aktuell)
      aktuell = []
    }
  }
  if (aktuell.length) teile.push(aktuell)
  return teile
}

function istPraedikat(verbGlied) {
  if (!verbGlied || verbGlied.typ !== "V") return false
  const v = verbGlied.formen[0][verbGlied.formen[0].length - 1]
  return /^(est|fariĝ|ŝajn|restas|restis|restos|restus)/.test(v)
}

// Alle Varianten eines Teilsatzes (als Listen von Woertern)
function satzVarianten(teil) {
  // "kaj/aŭ/ol" ohne eigenes Verb bindet an das vorige Glied
  const roh = glieder(teil)
  // "kaj" am Anfang eines Teilsatzes ist Kopf, sonst verbindet es zwei Glieder
  if (roh.length && roh[0].typ === "UND") roh[0].typ = "KOPF"
  const gl = []
  for (let k = 0; k < roh.length; k++) {
    const g = roh[k]
    if (g.typ === "UND" && gl.length) {
      const naechstes = roh[k + 1]
      const vorher = gl[gl.length - 1]
      // Verbindung wird fest: keine Umstellung innerhalb
      vorher.formen = [[...vorher.formen[0], g.formen[0][0], ...(naechstes ? naechstes.formen[0] : [])]]
      vorher.verbunden = true
      vorher.typ = vorher.typ === "V" ? "V" : "FEST"
      k++
      continue
    }
    gl.push(g)
  }

  // Kopf (ĉu, Fragewort, ke, se, kaj ...) bleibt vorne
  let kopf = 0
  while (kopf < gl.length && gl[kopf].typ === "KOPF") kopf++
  const frageKopf = kopf > 0 && FRAGE.has(gl[0].formen[0][0])
  const rest = gl.slice(kopf)
  const finit = rest.filter((g) => g.typ === "V" && g.finit)
  const darfUmstellen = finit.length === 1
  // Saetze mit "esti" & Co.: nur Zeitangaben wandern ("Ŝi estas ĉiam hejme" bleibt)
  const kopula = darfUmstellen && istPraedikat(finit[0])

  // bewegliche Glieder bestimmen
  const beweglich = rest.map((g, k) => {
    if (!darfUmstellen || g.praefix || g.verbunden) return false
    if (g.typ === "ADV") {
      if (istPraedikat(rest[k - 1])) return false
      if (kopula && !g.zeit) return false
      // "tri fojojn semajne": Haeufigkeit bleibt beim Zahlwort
      if (k > 0 && rest[k - 1].typ === "NP" && rest[k - 1].formen[0].some((x) => RE_ZAHL.test(x)))
        return false
      return "kurz"
    }
    if (g.typ === "NP" && g.np && g.np.kopfArt === "NOMEN") {
      const kopfWort = g.np.kopf
      const stamm = kopfWort.replace(/j?n$/, "").replace(/j$/, "")
      if (/n$/.test(kopfWort) && ZEIT_NOMEN.has(stamm)) return "lang"
    }
    if (g.typ === "PP" && PREP_BEWEGLICH.has(g.prep) && (k === 0 || k === rest.length - 1)) {
      // "al vi", "al mi": Dativ, kein Ort - bleibt stehen
      if (g.prep === "al" && g.formen[0].length === 2 && RE_PRON.test(g.formen[0][1])) return false
      return "lang"
    }
    return false
  })

  // benachbarte bewegliche Glieder bleiben zusammen ("morgaŭ matene")
  const einheiten = []
  const kern = []
  for (let k = 0; k < rest.length; k++) {
    if (beweglich[k]) {
      const letzte = einheiten[einheiten.length - 1]
      if (letzte && letzte.bis === k - 1) {
        letzte.glieder.push(rest[k])
        letzte.bis = k
        letzte.art = "lang"
      } else {
        einheiten.push({ glieder: [rest[k]], bis: k, art: beweglich[k], kernPos: kern.length, zeit: !!rest[k].zeit })
      }
    } else {
      kern.push(rest[k])
    }
  }

  // Positionen im Kern: Anfang, vor dem Verb, nach dem Verb, Ende
  const verbIdx = kern.findIndex((g) => g.typ === "V")
  const positionen = (einheit) => {
    const p = new Set([einheit.kernPos])
    if (!einheiten.length || !darfUmstellen) return [...p]
    if (!frageKopf) p.add(0)
    p.add(kern.length)
    if (einheit.art === "kurz" && verbIdx >= 0) {
      // Art-und-Weise bei "povas paroli malrapide": nicht vor das Modalverb
      const vorVerb = einheit.zeit || !kern[verbIdx].mehrere
      if (vorVerb && !(frageKopf && verbIdx === 0)) p.add(verbIdx)
      p.add(verbIdx + 1)
    }
    if (einheit.art === "kurz" && !einheit.zeit && verbIdx >= 0 && kern[verbIdx].mehrere) {
      p.delete(0)
      p.add(einheit.kernPos)
    }
    // zwischen Modalverb und Infinitiv: "povas malrapide paroli"
    if (einheit.art === "kurz" && verbIdx >= 0 && kern[verbIdx].mehrere) p.add(verbIdx + 0.5)
    return [...p].sort((a, b) => a - b)
  }

  // Anordnungen erzeugen (jede Einheit an eine erlaubte Position)
  let anordnungen = [[]]
  for (const e of einheiten) {
    const neu = []
    for (const anord of anordnungen) for (const pos of positionen(e)) neu.push([...anord, pos])
    anordnungen = neu.slice(0, MAX_VARIANTEN)
  }

  const kopfFormen = gl.slice(0, kopf).reduce((acc, g) => kreuz(acc, g.formen), [[]])
  const ergebnisse = []
  for (const anord of anordnungen) {
    // Liste der Glieder in neuer Reihenfolge
    const folge = []
    for (let pos = 0; pos <= kern.length; pos++) {
      einheiten.forEach((e, n) => {
        if (anord[n] === pos) folge.push(...e.glieder)
      })
      if (pos >= kern.length) continue
      const innen = einheiten.filter((e, n) => anord[n] === pos + 0.5)
      if (innen.length) {
        // Adverb vor das letzte Verb der Verbgruppe setzen
        const einschub = [].concat(...innen.map((e) => e.glieder[0].formen[0]))
        const v = kern[pos]
        folge.push({
          formen: v.formen.map((f) => [...f.slice(0, -1), ...einschub, f[f.length - 1]]),
        })
      } else {
        folge.push(kern[pos])
      }
    }
    let varianten = kopfFormen
    for (const g of folge) {
      varianten = kreuz(varianten, g.formen)
      if (varianten.length > MAX_VARIANTEN) varianten = varianten.slice(0, MAX_VARIANTEN)
    }
    ergebnisse.push(...varianten)
  }
  return ergebnisse
}

function zerlege(woerter, formatiert) {
  const roh = woerter.map((t) => String(t).trim()).filter(Boolean)
  const w0 = roh.map((t, k) => {
    const n = norm(t)
    const gross = k > 0 && t[0] !== t[0].toLowerCase()
    return { t: n, a: art(n, gross) }
  })
  // "ĉi tiu", "ĉi tie": ĉi gehoert fest zum naechsten Wort
  const w = []
  const vonOriginal = []
  w0.forEach((x, k) => {
    const vorher = w[w.length - 1]
    if (vorher && vorher.t === "ĉi" && vorher.allein) {
      vorher.t = "ĉi " + x.t
      vorher.a = x.a
      vorher.allein = false
      vonOriginal[k] = w.length - 1
      return
    }
    w.push({ t: x.t, a: x.a, allein: x.t === "ĉi" })
    vonOriginal[k] = w.length - 1
  })
  // Kommas aus der formatierten Loesung uebernehmen, wenn die Woerter passen
  const kommaNach = w.map(() => false)
  if (formatiert) {
    const f = String(formatiert).split(/\s+/).filter((x) => norm(x))
    if (f.length === w0.length && f.every((x, k) => norm(x) === w0[k].t)) {
      f.forEach((x, k) => {
        if (/[,;:–—.!?]$/.test(x)) kommaNach[vonOriginal[k]] = true
      })
    }
  }
  return { w, kommaNach }
}

export function esperantoVarianten(woerter, formatiert) {
  const { w, kommaNach } = zerlege(woerter, formatiert)
  const teile = teileSaetze(w, kommaNach)
  let alle = [[]]
  for (const teil of teile) {
    alle = kreuz(alle, satzVarianten(teil))
    if (alle.length > MAX_VARIANTEN) alle = alle.slice(0, MAX_VARIANTEN)
  }
  const out = new Set(alle.map((x) => x.join(" ")))
  out.add(w.map((x) => x.t).join(" "))
  return out
}

// ---------------------------------------------------------------- Deutsch

const DE_SUBJEKT = set("ich du er sie es wir ihr man")
const DE_OBJEKT = set("mich dich ihn uns euch mir dir ihm")
const DE_NICHT_VORNE = set(
  "was wer wen wem wie wo wann warum wohin woher welche welcher welches welchen welchem wieso weshalb wieviel wenn als weil dass ob falls obwohl nachdem bevor während und aber oder denn sondern bitte ja nein danke"
)
// koennen nicht das Verb an zweiter Stelle sein
const DE_KEIN_VERB = set(
  "der die das den dem des ein eine einen einem einer eines mich dich ihn uns euch mir dir ihm ich du er sie es wir ihr man mein meine meinen meinem meiner dein deine deinen deinem deiner sein seine seinen seinem seiner unser unsere euer eure auf in an mit zu von nach bei für aus vor über unter um durch ohne gegen bis seit am im zum zur vom beim ins ans als wie dass und oder aber denn weil wenn ob nicht kein keine keinen"
)
const DE_ZEIT = set(
  "gestern heute morgen bald jetzt dann später abends morgens nachts mittags oft immer manchmal irgendwann früher vorgestern übermorgen montags dienstags mittwochs donnerstags freitags samstags sonntags"
)

export function deutschVarianten(woerter, formatiert) {
  const roh = woerter.map((t) => String(t).trim()).filter(Boolean)
  const w = roh.map(norm)
  const out = new Set([w.join(" ")])
  if (formatiert && /\?\s*$/.test(String(formatiert))) return out
  const kleinOriginal = (k) => roh[k] && roh[k][0] === roh[k][0].toLowerCase()
  // nur im ersten Teilsatz umstellen (bis zum ersten Komma)
  let grenze = w.length
  if (formatiert) {
    const f = String(formatiert).split(/\s+/).filter((x) => norm(x))
    if (f.length === w.length) {
      const k = f.findIndex((x) => /[,;:–—]$/.test(x))
      if (k >= 0) grenze = k + 1
    }
  }

  // "Gestern habe ich ..." -> "Ich habe gestern ..."
  if (!DE_NICHT_VORNE.has(w[0]) && !DE_SUBJEKT.has(w[0])) {
    for (let k = 1; k <= 4 && k + 1 < grenze; k++) {
      const vorne = w.slice(0, k)
      if (vorne.some((x) => DE_SUBJEKT.has(x))) break
      if (DE_SUBJEKT.has(w[k + 1]) && kleinOriginal(k) && !DE_KEIN_VERB.has(w[k])) {
        const verb = w[k]
        const subj = w[k + 1]
        const rest = w.slice(k + 2)
        out.add([subj, verb, ...vorne, ...rest].join(" "))
        if (rest.length && DE_OBJEKT.has(rest[0])) {
          out.add([subj, verb, rest[0], ...vorne, ...rest.slice(1)].join(" "))
        }
        break
      }
    }
  }
  // "Ich habe gestern ..." -> "Gestern habe ich ..."
  if (DE_SUBJEKT.has(w[0]) && w.length > 3 && kleinOriginal(1) && !DE_KEIN_VERB.has(w[1])) {
    for (const k of [2, 3]) {
      if (k < grenze && DE_ZEIT.has(w[k]) && (k === 2 || DE_OBJEKT.has(w[2]))) {
        const rest = w.slice(2).filter((_, n) => n !== k - 2)
        out.add([w[k], w[1], w[0], ...rest].join(" "))
        break
      }
    }
  }
  return out
}

// ---------------------------------------------------------------- Pruefung

export function istRichtigeReihenfolge({ antwort, loesungen, zielDeutsch, formatiert }) {
  const a = antwort.map(norm).filter(Boolean).join(" ")
  for (const loesung of loesungen) {
    if (loesung.map(norm).filter(Boolean).join(" ") === a) return { richtig: true, umgestellt: false }
  }
  for (const loesung of loesungen) {
    const varianten = zielDeutsch
      ? deutschVarianten(loesung, formatiert)
      : esperantoVarianten(loesung, formatiert)
    if (varianten.has(a)) return { richtig: true, umgestellt: true }
  }
  return { richtig: false, umgestellt: false }
}
