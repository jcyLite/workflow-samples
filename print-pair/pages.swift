import Foundation
import PDFKit

enum ReadError: Error { case missingDocument, missingText }

let pages = try CommandLine.arguments.dropFirst().map { path -> [String] in
    guard let pdf = PDFDocument(url: URL(fileURLWithPath: path)) else {
        throw ReadError.missingDocument
    }
    return try (0..<pdf.pageCount).map { index -> String in
        guard let text = pdf.page(at: index)?.string else { throw ReadError.missingText }
        return text
    }
}
FileHandle.standardOutput.write(try JSONEncoder().encode(pages))
