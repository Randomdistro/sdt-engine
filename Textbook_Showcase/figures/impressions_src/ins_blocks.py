"""Insert text blocks into a chapter at anchored lines.
Usage: python ins_blocks.py <chapter.md> <blocks.txt>
blocks.txt has sections:   @@AFTER <unique substring of one line>   or   @@BEFORE <unique substring of one line>
followed by the block text, up to the next @@ line.  A block whose first line is already present in the chapter is skipped,
so the script can be re-run.  Every anchor must match exactly one line.
"""
import sys

chap, blocks = sys.argv[1], sys.argv[2]
lines = open(chap, encoding="utf-8").read().split("\n")
secs, cur = [], None
for ln in open(blocks, encoding="utf-8").read().split("\n"):
    if ln.startswith("@@AFTER ") or ln.startswith("@@BEFORE "):
        mode, anchor = ln.split(" ", 1)
        cur = [mode[2:], anchor, []]
        secs.append(cur)
    elif cur is not None:
        cur[2].append(ln)
text = "\n".join(lines)
for mode, anchor, body in secs:
    while body and body[-1] == "":
        body.pop()
    while body and body[0] == "":
        body.pop(0)
    if not body:
        continue
    if body[0] in lines:
        print("skip (present):", body[0][:60])
        continue
    hits = [i for i, l in enumerate(lines) if anchor in l]
    assert len(hits) == 1, f"anchor must match one line ({len(hits)}): {anchor}"
    i = hits[0]
    if mode == "AFTER":
        lines[i + 1:i + 1] = [""] + body
    else:
        lines[i:i] = body + [""]
    print("inserted", mode, anchor[:50], len(body), "lines")
open(chap, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
