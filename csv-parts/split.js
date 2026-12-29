// A small reference implementation for well-formed, comma-delimited UTF-8.
// Input is already decoded. Preserve the exact original records, including CRLF.
function splitCSV(text, limit) {
  if (!Number.isSafeInteger(limit) || limit < 1) throw new RangeError('Invalid row limit')
  const bom = text.startsWith('\ufeff') ? '\ufeff' : ''
  const rows = []
  let start = bom.length
  let quoted = false
  for (let i = start; i < text.length; i++) {
    const ch = text[i]
    if (ch === '"') {
      if (quoted && text[i + 1] === '"') i++
      else quoted = !quoted
    } else if (!quoted && (ch === '\r' || ch === '\n')) {
      if (ch === '\r' && text[i + 1] === '\n') i++
      rows.push(text.slice(start, i + 1))
      start = i + 1
    }
  }
  if (quoted) throw new Error('Unclosed quote')
  if (start < text.length) rows.push(text.slice(start))
  const parts = []
  for (let i = 1; i < rows.length; i += limit) {
    parts.push(bom + rows[0] + rows.slice(i, i + limit).join(''))
  }
  return parts
}
