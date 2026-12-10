# -*- coding: utf-8 -*-
"""《幼学琼林》课骨架：三十三类、968 句，八句一课；类内成课，不跨类。

OUTLINE = [dict(no, vol, sec, sub, tag, idx0, idx1, lines)]，句序按类内 0-based。
类内末课不足八成句者并入前一课（每课 8–12 句），不出现零碎课。
"""
from yx_source import SEC

PER = 6
MIN = 3

CN = "〇一二三四五六七八九"
def cn(n):
    if n < 10: return CN[n]
    t, u = divmod(n, 10)
    return ("" if t == 1 else CN[t]) + "十" + ("" if u == 0 else CN[u])

def build():
    out = []
    no = 0
    for sec, vol, sents in SEC:
        n = len(sents)
        chunks = [list(range(i, min(i + PER, n))) for i in range(0, n, PER)]
        if len(chunks) > 1 and len(chunks[-1]) < MIN:
            last = chunks.pop()
            chunks[-1] += last
        for k, ch in enumerate(chunks, 1):
            no += 1
            out.append(dict(no=no, vol=vol, sec=sec, sub=k, tag=f"{sec}{cn(k)}",
                            idx0=ch[0], idx1=ch[-1], lines=[sents[i] for i in ch]))
    return out

OUTLINE = build()

if __name__ == "__main__":
    print("课数", len(OUTLINE), "句数", sum(len(o["lines"]) for o in OUTLINE))
    from collections import Counter
    print(Counter(len(o["lines"]) for o in OUTLINE))
    for o in OUTLINE[:4]:
        print(o["no"], o["vol"], o["tag"], len(o["lines"]))
    print("---末课", OUTLINE[-1]["no"], OUTLINE[-1]["tag"], len(OUTLINE[-1]["lines"]))
