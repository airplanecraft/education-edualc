import Foundation
import PDFKit
let pdf = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
for i in 0..<pdf.pageCount {
 print(pdf.page(at: i)!.string ?? "")
 print("\u{c}")
}
