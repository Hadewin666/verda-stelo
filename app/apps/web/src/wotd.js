// Wort des Tages auf Wunsch zeigen (Tipp auf den Stern oben links)
import { writable } from "svelte/store"

export const wotdRequest = writable(0)
export const requestWordOfTheDay = () => wotdRequest.update((n) => n + 1)
