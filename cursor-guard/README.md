# Can zero start a filtered Directus export?

For posts with positive integer IDs, zero is a valid starting cursor. A truthiness check can lose it. Here the caller must supply a nonnegative safe integer. Reject invalid input before building a request, then ask for published posts ordered by ascending ID with a strict lower bound.

Run with Node.js 22.16 and npm from this folder.

```sh
npm ci --ignore-scripts
node check.mjs
```

The real Directus SDK serializes two reads. A local fetch stub captures the URLs and returns synthetic rows. The assertions check the collection path, field list, filter, order, page size and response unpacking. Eight invalid inputs must generate zero reads.

This tests the client request contract only. It makes no network requests at runtime. It does not test server filtering or permissions. Enforce access rules on the server and choose a snapshot strategy separately if posts can change during an export.

AI-assisted example using synthetic data.
