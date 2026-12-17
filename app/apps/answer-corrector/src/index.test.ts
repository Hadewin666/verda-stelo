import evaluateAnswer from "."

describe("evaluateAnswer", () => {
  it("erkennt eine richtige Antwort", () => {
    expect(
      evaluateAnswer({ answer: "foo", validAnswers: ["baz", "foo", "bar"] })
    ).toEqual({ correct: true, suggestion: "" })
  })

  it("erkennt eine falsche Antwort", () => {
    expect(
      evaluateAnswer({ answer: "foo", validAnswers: ["baz", "bar"] })
    ).toEqual({ correct: false, suggestion: "" })
  })

  it("zeigt bei einem Tippfehler die richtige Schreibweise", () => {
    expect(
      evaluateAnswer({ answer: "ba", validAnswers: ["foo", "bar"] })
    ).toEqual({
      correct: true,
      suggestion: "Richtige Schreibweise: bar",
    })
  })

  it("ignoriert Satzzeichen ganz", () => {
    expect(
      evaluateAnswer({
        answer: "Ne zorgu cxio estos bona",
        validAnswers: ["Ne zorgu, ĉio estos bona."],
      })
    ).toEqual({ correct: true, suggestion: "" })
  })

  it("eigene Satzzeichen plus ein Tippfehler sind noch richtig", () => {
    expect(
      evaluateAnswer({
        answer: "Ne zorgu, cio estos bona!",
        validAnswers: ["Ne zorgu, ĉio estos bona."],
      }).correct
    ).toBe(true)
  })

  it("eine falsche Zeitform ist kein Tippfehler", () => {
    expect(
      evaluateAnswer({ answer: "Ŝi venis", validAnswers: ["Ŝi venos."] }).correct
    ).toBe(false)
  })

  it("nur Satzzeichen sind keine Antwort", () => {
    expect(evaluateAnswer({ answer: "?!", validAnswers: ["a"] }).correct).toBe(false)
  })
})
