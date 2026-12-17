import shuffle from "lodash.shuffle"

const removeAlternatives = (challenges) =>
  Object.values(
    Object.fromEntries(challenges.map((challenge) => [challenge.id, challenge]))
  )

// ---------------------------------------------------------------------------
// Lektionsplan mit mehr Abwechslung (Verda Stelo)
//
// Statt wenige Woerter mit allen ihren Aufgaben (vier- bis fuenfmal dasselbe)
// nimmt der Plan mehr verschiedene Woerter und Saetze mit je hoechstens zwei
// Aufgaben. Dasselbe Wort kommt nie direkt hintereinander, und Woerter, die
// in dieser Lektion selten dran waren, haben Vorrang. Dazu kommen ein paar
// Wiederholungen aus frueheren Lektionen.
// ---------------------------------------------------------------------------

// Fuer Wiederholungen nur Aufgaben, die ohne Antwort-Alternativen der
// aktuellen Lektion auskommen
const REVIEW_TYPES = ["shortInput", "chips", "listeningExercise"]

const byGroup = (challenges) => {
  const groups = new Map()
  removeAlternatives(challenges).forEach((challenge) => {
    if (!groups.has(challenge.group)) groups.set(challenge.group, [])
    groups.get(challenge.group).push(challenge)
  })
  groups.forEach((list) => list.sort((a, b) => a.priority - b.priority))
  return groups
}

const weightedPick = (entries, weight) => {
  const total = entries.reduce((sum, entry) => sum + weight(entry), 0)
  let r = Math.random() * total
  for (const entry of entries) {
    r -= weight(entry)
    if (r <= 0) return entry
  }
  return entries[entries.length - 1]
}

// Reihenfolge: gleiche Gruppe mit Abstand, moeglichst wechselnde Aufgabentypen
export const arrangeWithSpacing = (queues, { gap = 3, reviewFrom = 3 } = {}) => {
  const pending = [...queues].map(([group, list]) => ({
    group,
    list: [...list],
    review: String(group).startsWith("review:"),
  }))
  const lastPosition = new Map()
  const sequence = []
  let previous = null

  while (pending.some((entry) => entry.list.length)) {
    const position = sequence.length
    const open = pending.filter((entry) => entry.list.length)
    const allowedReview = (entry) => !entry.review || position >= reviewFrom
    const spaced = (entry, minGap) =>
      !lastPosition.has(entry.group) ||
      position - lastPosition.get(entry.group) > minGap
    let candidates = open.filter((e) => allowedReview(e) && spaced(e, gap))
    for (let g = gap - 1; !candidates.length && g >= 0; g -= 1) {
      candidates = open.filter((e) => allowedReview(e) && spaced(e, g))
    }
    if (!candidates.length) candidates = open.filter((e) => spaced(e, 0))
    if (!candidates.length) candidates = open

    const chosen = weightedPick(candidates, (entry) => {
      const differentType = !previous || entry.list[0].type !== previous.type
      return entry.list.length * (differentType ? 5 : 1)
    })
    const challenge = chosen.list.shift()
    sequence.push(challenge)
    lastPosition.set(chosen.group, position)
    previous = challenge
  }
  return sequence
}

export const planLesson = ({
  challenges,
  review = [],
  size = 15,
  seen = {},
  perItem = 2,
}) => {
  const groups = byGroup(challenges)
  const isDialogue = (group) => groups.get(group)[0].type === "dialogue"
  const bySeen = (a, b) => (seen[a] || 0) - (seen[b] || 0)
  // Gespraechsaufgaben: genau eine pro Lektion (die am seltensten dran war)
  const dialogueIds = shuffle([...groups.keys()].filter(isDialogue)).sort(bySeen)
  const groupIds = [
    ...dialogueIds.slice(0, 1),
    ...shuffle([...groups.keys()].filter((g) => !isDialogue(g))).sort(bySeen),
  ]
  const ownIds = new Set(challenges.map((challenge) => challenge.id))
  const reviewGroups = [...byGroup(
    review.filter(
      (challenge) =>
        REVIEW_TYPES.includes(challenge.type) && !ownIds.has(challenge.id)
    )
  ).values()]
  const reviewSlots = reviewGroups.length ? Math.min(3, Math.floor(size / 5)) : 0
  const mainSize = Math.max(1, size - reviewSlots)

  // So viele verschiedene Woerter/Saetze wie moeglich, je hoechstens perItem Aufgaben
  const itemCount = Math.min(groupIds.length, Math.ceil(mainSize / perItem))
  const chosen = groupIds.slice(0, itemCount)
  const queues = new Map()
  chosen.forEach((group) => {
    const list = groups.get(group)
    const known = (seen[group] || 0) > 0 && list.length > perItem
    // Neu: mit der leichtesten Aufgabe einsteigen; bekannt: gleich die schwereren
    const picks = known
      ? shuffle(list.slice(1)).slice(0, perItem)
      : [list[0], ...shuffle(list.slice(1)).slice(0, perItem - 1)]
    queues.set(group, picks.sort((a, b) => a.priority - b.priority))
  })

  // Auf die gewuenschte Laenge bringen
  const count = () => [...queues.values()].reduce((n, list) => n + list.length, 0)
  for (const group of chosen) {
    if (count() <= mainSize) break
    if (queues.get(group).length > 1) queues.get(group).pop()
  }
  for (const group of chosen) {
    if (count() >= mainSize) break
    const rest = groups.get(group).filter((c) => !queues.get(group).includes(c))
    if (rest.length) {
      queues.get(group).push(shuffle(rest)[0])
      queues.get(group).sort((a, b) => a.priority - b.priority)
    }
  }

  shuffle(reviewGroups)
    .slice(0, reviewSlots)
    .forEach((list, index) => {
      queues.set(`review:${index}:${list[0].group}`, [shuffle(list)[0]])
    })

  return arrangeWithSpacing(queues)
}
