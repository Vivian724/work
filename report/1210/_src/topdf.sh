#!/bin/zsh
# 把 out/ 的两份 Word 档交给 Word 另存成 PDF，再转成每页缩图方便检查
cd /private/tmp/claude-501/s/742789231123/scratchpad
D=$HOME/Library/Containers/com.microsoft.Word/Data/Documents
for n in "OK BET_Version report_20261210" "WOWGames_Version report_20261210"; do
osascript <<EOS
tell application "Microsoft Word"
  if (exists document "$n.docx") then close document "$n.docx" saving no
end tell
EOS
cp "out/$n.docx" "$D/"
osascript <<EOS
tell application "Microsoft Word"
  open POSIX file "$D/$n.docx"
  delay 6
  set d to document "$n.docx"
  save as d file name "$D/$n.pdf" file format format PDF
  close d saving no
end tell
EOS
done
swift pages.swift "$D/OK BET_Version report_20261210.pdf" pg/ok
swift pages.swift "$D/WOWGames_Version report_20261210.pdf" pg/wow
