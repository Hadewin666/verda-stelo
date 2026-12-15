// Hell / Dunkel / Automatisch (wie das Handy)
import isBrowser from "./utils/isBrowser"

const COLORS = { light: "#1f7a3f", dark: "#132019" }

const bridge = () => (isBrowser() && window.VerdaStelo) || null

export const systemIsDark = () => {
  try {
    const app = bridge()
    if (app && app.isSystemDark) return Boolean(app.isSystemDark())
    return window.matchMedia("(prefers-color-scheme: dark)").matches
  } catch {
    return false
  }
}

export const isDark = (choice) =>
  choice === "dark" || (choice !== "light" && systemIsDark())

export const applyTheme = (choice) => {
  if (!isBrowser()) return
  const dark = isDark(choice)
  document.documentElement.setAttribute("data-theme", dark ? "dark" : "light")
  const meta = document.querySelector('meta[name="theme-color"]')
  if (meta) meta.setAttribute("content", dark ? COLORS.dark : COLORS.light)
  try {
    const app = bridge()
    if (app && app.setDarkMode) app.setDarkMode(dark)
  } catch {
    // aeltere App-Version ohne diese Funktion
  }
}

// Bei "Automatisch" auf Aenderungen des Systems reagieren
export const watchSystemTheme = (getChoice) => {
  if (!isBrowser()) return
  const update = () => applyTheme(getChoice())
  try {
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", update)
  } catch {
    // sehr alte Browser
  }
  window.addEventListener("verdastelo-systemtheme", update)
}
