import showdown from "showdown"

export default function parseMarkdown(rawMarkdown: string) {
  const converter = new showdown.Converter({ tables: true })
  const html = converter.makeHtml(rawMarkdown)
  return html
}
