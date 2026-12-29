import assert from 'node:assert/strict'

// Synthetic application state. The assistant's older message was copied into a summary.
function exercise(keepSourceIds) {
  const forgot = 'seat:1'
  const keep = 'meal:2'
  const entries = new Map([[forgot, 'aisle'], [keep, 'vegan']])
  const summary = [
    {sources: [forgot], text: 'Prefer an aisle seat.'},
    {sources: [keep], text: 'Order a vegan meal.'},
    {sources: [keep, forgot], text: 'Request a vegan meal and an aisle seat.'},
    {text: 'Previously booked the aisle.'}
  ]
  const build = () => ({
    preferences: [...entries.values()],
    context: summary.filter(part => !keepSourceIds ||
      (part.sources?.length && part.sources.every(id => entries.has(id))))
      .map(part => part.text),
    request: 'Book the return flight.'
  })
  const before = build()
  assert(before.preferences.includes('aisle'))
  entries.delete(forgot)
  assert(!entries.has(forgot))
  const payload = JSON.parse(JSON.stringify(build()))
  assert.deepEqual(payload.preferences, ['vegan'])
  assert.equal(payload.request, before.request)
  if (keepSourceIds) {
    assert.deepEqual(payload.context, ['Order a vegan meal.'])
    assert(!JSON.stringify(payload).includes('aisle'))
  } else {
    assert.equal(payload.context.filter(x => x.includes('aisle')).length, 3)
  }
  console.log(keepSourceIds ? 'With lineage' : 'Blind reuse', JSON.stringify(payload))
}
exercise(false)
exercise(true)
