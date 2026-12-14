import PDFKit
import AppKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let n = doc.pageCount
print("pages", n)
let tw = 420, th = 594, cols = 5
var sheet = 0
var i = 0
while i < n {
  let cnt = min(10, n - i)
  let rows = (cnt + cols - 1) / cols
  let img = NSImage(size: NSSize(width: cols*tw, height: rows*th))
  img.lockFocus()
  NSColor.gray.setFill(); NSRect(x:0,y:0,width:cols*tw,height:rows*th).fill()
  for k in 0..<cnt {
    let t = doc.page(at: i+k)!.thumbnail(of: NSSize(width: tw-6, height: th-6), for: .mediaBox)
    let r = k / cols, c = k % cols
    t.draw(in: NSRect(x: c*tw+3, y: (rows-1-r)*th+3, width: tw-6, height: th-6))
  }
  img.unlockFocus()
  let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
  try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.8])!.write(to: URL(fileURLWithPath: "\(a[2])_\(sheet).jpg"))
  sheet += 1; i += cnt
}
