import assert from 'node:assert/strict'

// A local application model. Rows and scopes are synthetic.
async function trial(guarded) {
  const store = new Map([['A', 'aisle'], ['B', 'window']])
  const version = new Map()
  const cache = new Map()
  const epoch = user => version.get(user) ?? 0
  const pending = []
  function recall(user) {
    const atStart = epoch(user)
    const snapshot = store.get(user)
    return new Promise(resolve => {
      pending.push(() => {
        if (guarded && epoch(user) !== atStart) return resolve(undefined)
        if (snapshot !== undefined) cache.set(user, snapshot)
        resolve(snapshot)
      })
    })
  }
  function forget(user) {
    store.delete(user)
    cache.delete(user)
    version.set(user, epoch(user) + 1)
  }

  const first = recall('A')
  const other = recall('B')
  forget('A')
  assert.equal(store.has('A'), false)
  const fresh = recall('A')
  pending[2]() // Fresh read completes before the delayed pre-delete response.
  assert.equal(await fresh, undefined)
  pending[1]()
  assert.equal(await other, 'window')
  pending[0]()
  const old = await first
  assert.equal(old, guarded ? undefined : 'aisle')
  assert.equal(cache.get('A'), old)
  assert.equal(cache.get('B'), 'window')
  console.log(guarded ? 'Scoped check' : 'Baseline', '| new read: empty | late result:', old ?? 'discarded',
    '| A cache:', cache.get('A') ?? 'empty', '| B cache:', cache.get('B'))
}

await trial(false)
await trial(true)
