// Single-key cache. Call all methods on one serialized execution context.
final class Catalog {
    final class Ticket { fileprivate init() {} }
    private var active: Ticket?
    private(set) var value: String?

    func start() -> Ticket {
        let ticket = Ticket()
        active = ticket
        return ticket
    }

    func invalidate() {
        active = nil
        value = nil
    }

    @discardableResult
    func finish(_ ticket: Ticket, with newValue: String) -> Bool {
        guard active === ticket else { return false }
        active = nil
        value = newValue
        return true
    }
}

var naive: String?
naive = "new"
naive = "old" // The first request completes last.
precondition(naive == "old")
print("Unconditional writes finish with: " + (naive ?? "nil"))

let cache = Catalog()
let first = cache.start()
let second = cache.start()
precondition(cache.finish(second, with: "new"))
precondition(!cache.finish(first, with: "old"))
precondition(cache.value == "new")
print("B before A: kept new")

precondition(!cache.finish(second, with: "duplicate"))
precondition(cache.value == "new")
print("Repeated callback: ignored")

let pending = cache.start()
cache.invalidate()
precondition(!cache.finish(pending, with: "old"))
precondition(cache.value == nil)
print("Invalidation during refresh: stayed empty")

let earlier = cache.start()
let later = cache.start()
precondition(!cache.finish(earlier, with: "old"))
precondition(cache.finish(later, with: "new"))
precondition(cache.value == "new")
print("A before B: kept new")
