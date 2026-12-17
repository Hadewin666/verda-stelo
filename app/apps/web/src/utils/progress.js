// Lernstand aller Lektionen (aus der lokalen Datenbank)
import db from "../db/db"
import getSkillStats from "../db/skill/getSkillStats"

export const loadSkillStats = async (ids) => {
  if (!db) return {}
  const results = await Promise.all(
    ids.map((id) => getSkillStats(db, { id }).catch(() => null))
  )
  return Object.fromEntries(ids.map((id, i) => [id, results[i]]))
}

export const startedIds = (stats) =>
  new Set(
    Object.entries(stats)
      .filter(([, s]) => s && s.started)
      .map(([id]) => id)
  )

// Alle Uebungen (Lektionen und Quiz) aus der Datenbank
export const loadPractices = async () => {
  if (!db) return []
  try {
    const { rows } = await db.allDocs({ include_docs: true, startkey: "skills/", endkey: "skills/\ufff0" })
    return rows.flatMap(({ doc }) => doc.practiced || [])
  } catch {
    return []
  }
}
