
import docx, io, sys
d = docx.Document(r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\辩证法与逻辑学.docx")
lines=[]
for p in d.paragraphs:
    t = p.text.strip()
    if t:
        lines.append(f"[{p.style.name}] {t}")
open(r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\原文提取.txt","w",encoding="utf-8").write("\n".join(lines))
