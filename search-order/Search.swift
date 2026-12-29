// A reproducible A → B → A search race, with no network or timers.
import Foundation

struct Request: Equatable, Sendable {
    let query: String
    let id: Int
}

enum Outcome: Sendable {
    case results([String])
    case failure(String)
}

@MainActor
final class Search {
    enum Rule { case textOnly, latestRequest }
    private let rule: Rule
    private var sequence = 0
    private var active: Request?
    private(set) var rows: [String] = []
    private(set) var error: String?
    var loading: Bool { active != nil }

    init(_ rule: Rule) { self.rule = rule }

    func begin(_ query: String) -> Request {
        sequence += 1
        let request = Request(query: query, id: sequence)
        active = request
        error = nil
        return request
    }

    func clear() {
        active = nil
        rows = []
        error = nil
    }

    func complete(_ request: Request, _ outcome: Outcome) {
        guard let current = active else { return }
        switch rule {
        case .textOnly: guard current.query == request.query else { return }
        case .latestRequest: guard current == request else { return }
        }
        active = nil
        switch outcome {
        case .results(let values): rows = values
        case .failure(let message): error = message
        }
    }
}

@main
struct Demo {
    @MainActor static func main() async {
        for rule in [Search.Rule.textOnly, .latestRequest] {
            let model = Search(rule)
            let first = model.begin("map")
            let middle = model.begin("maps")
            let last = model.begin("map")
            // Tasks finish out of issue order. Await each delivery so the order is deterministic.
            await Task { model.complete(middle, .failure("obsolete")) }.value
            precondition(model.error == nil && model.loading)
            await Task { model.complete(first, .results(["old"])) }.value
            let stillWaiting = model.loading
            await Task { model.complete(last, .results(["fresh"])) }.value
            print(rule, "waiting after stale result:", stillWaiting, "final:", model.rows)
            if rule == .textOnly {
                precondition(!stillWaiting && model.rows == ["old"])
            } else {
                precondition(stillWaiting && model.rows == ["fresh"] && !model.loading)
                let old = model.begin("book")
                let new = model.begin("book")
                model.complete(old, .failure("old error"))
                precondition(model.loading && model.error == nil)
                model.complete(new, .failure("current error"))
                precondition(!model.loading && model.error == "current error")
                let removed = model.begin("ink")
                model.clear()
                model.complete(removed, .results(["late"]))
                precondition(model.rows.isEmpty && !model.loading && model.error == nil)
                print("PASS: stale errors ignored, current error visible, clear invalidates late results")
            }
        }
    }
}
