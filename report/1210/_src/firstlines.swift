import PDFKit
// 印出 PDF 每一页的第一行与最后一行文字（用来对照每页从哪一段开始）
let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
for i in 0..<doc.pageCount {
  let ls = (doc.page(at: i)!.string ?? "").split(separator: "\n").map { $0.trimmingCharacters(in: .whitespaces) }.filter { !$0.isEmpty }
  print("\(i+1)\t\(ls.first ?? "")\t\(ls.last ?? "")")
}
