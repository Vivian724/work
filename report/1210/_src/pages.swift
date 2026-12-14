import PDFKit
import AppKit
// 把 PDF 每 3 页并排成一张大图，方便仔细看版面
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let n = doc.pageCount
print("pages", n)
let tw = 700, th = 990, cols = 3
var i = 0
while i < n {
  let cnt = min(cols, n - i)
  let img = NSImage(size: NSSize(width: cols*tw, height: th))
  img.lockFocus()
  NSColor.gray.setFill(); NSRect(x:0,y:0,width:cols*tw,height:th).fill()
  for k in 0..<cnt {
    let t = doc.page(at: i+k)!.thumbnail(of: NSSize(width: tw-6, height: th-6), for: .mediaBox)
    t.draw(in: NSRect(x: k*tw+3, y: 3, width: tw-6, height: th-6))
  }
  img.unlockFocus()
  let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
  try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.85])!.write(to: URL(fileURLWithPath: "\(a[2])_\(String(format: "%02d", i/cols)).jpg"))
  i += cnt
}
