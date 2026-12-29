# Can an old catalog reappear after invalidation?

Run `swift check.swift` with Swift 6.3.3. Imagine two refreshes of one shopping category list. B starts after A. Even if B finishes first, a late write from A can still replace B's list. A request that survives invalidation can repopulate an empty cache too.

The example hands each refresh a distinct ticket. Only the active ticket can commit, and a commit consumes it. Invalidation clears both the active ticket and the cached value. The checks force both completion orders, a repeated callback and invalidation while work is pending, without sleeps or network timing.

This policy deliberately prefers the most recently **started** refresh. It will discard an earlier success even if a later request fails. It does not establish server freshness. Use server versions where available, isolate mutable state on one actor in an app, and track separate keys independently.

AI-assisted Swift logic tested on macOS with synthetic values. No iOS or network benchmark.
