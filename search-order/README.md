# The same search twice

Type **map**, change it to **maps**, then delete the last letter. The first and third requests have identical text. If the first response arrives while the third is loading, a text comparison accepts stale results and can even hide the spinner.

Run this example on a Mac with Swift 6.

```sh
swiftc -swift-version 6 -parse-as-library Search.swift -o search
./search
```

| Callback delivered | Compare text only | Compare request identity |
|---|---|---|
| Middle request fails | Keep waiting | Keep waiting |
| First request succeeds | Show old rows and stop waiting | Keep waiting |
| Last request succeeds | Already finished, ignore | Show current rows |

The two models run on the main actor. That serializes state changes, but the view still has to decide which callback owns the state. In the second model each request gets a distinct sequence number. The callback must match the active request before it can update **any** of the rows, error or loading state. Clearing the search also invalidates outstanding results.

**Try it.** Change the first request to a different term. Predict which assertion in the deliberately faulty model will fail. Next, deliver the first request as a failure and check whether the latest request can still finish.

The tasks deliver synthetic callbacks in a fixed order so the failure can be reproduced without sleeping, network access or a simulator. This is a Swift state model, with no UI or timing benchmark. Cancel unneeded work separately to save resources. The check protects against late responses even when an operation ignores cancellation.
