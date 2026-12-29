import { createDirectus, rest, readItems } from '@directus/sdk';
import assert from 'node:assert/strict';

const calls = [];
const client = createDirectus('https://example.invalid', {
  globals: { fetch: async (url) => {
    calls.push(new URL(url));
    return Response.json({ data: [{id: 4, title: 'Illustrative response'}] });
  } }
}).with(rest());

async function pageAfter(id) {
  // An invalid cursor must never turn into an unfiltered request.
  if (!Number.isSafeInteger(id) || id < 0) throw new RangeError('invalid cursor');
  return client.request(readItems('posts', {
    fields: ['id','title'],
    filter: { status: { _eq: 'published' }, id: { _gt: id } },
    sort: ['id'], limit: 10
  }));
}
for (const invalid of [null, undefined, '', '0', NaN, -1, 0.5, 2**53])
  await assert.rejects(pageAfter(invalid), RangeError);
assert.equal(calls.length, 0);
for (const id of [0, 3]) {
  const rows = await pageAfter(id);
  assert.equal(rows[0].id, 4);
  const {pathname, searchParams:q} = calls.at(-1);
  assert.equal(pathname, '/items/posts');
  assert.equal(q.get('fields'), 'id,title');
  assert.equal(q.get('sort'), 'id');
  assert.equal(q.get('limit'), '10');
  assert.deepEqual(JSON.parse(q.get('filter')), {status:{_eq:'published'},id:{_gt:id}});
}
assert.equal(calls.length, 2);
console.log('8 invalid cursors rejected before fetch. 2 SDK requests verified with a local stub, including cursor 0.');
