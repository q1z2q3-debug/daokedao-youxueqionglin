# -*- coding: utf-8 -*-
"""出包前剥除课页内嵌音轨（仅作用于 assets，不动 docs）。

约 110 课把 mp3 以 base64 内嵌进课页，单页近 2 MB；全量灌进 APK 会到 200 MB 级。
本脚本把 `<div class="audiorow">…</audio></div>` 整块换成一句说明，包体回到 40 MB 级；
在线页与 book.html 的音轨不受影响。
用法（在书库根）：python3 scripts/strip_apk_audio.py
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "dist", "apk-youxueqionglin", "app", "src", "main", "assets")

NOTE = '<div class="audiorow"><div class="audlab">音 频 · 本包不含内嵌音轨，完整朗诵见在线课页</div></div>'
PAT = re.compile(r'<div class="audiorow">.*?</audio></div>', re.S)


def main():
    n = 0
    for f in sorted(glob.glob(os.path.join(ASSETS, "*.html"))):
        s = open(f, encoding="utf-8").read()
        if "data:audio" not in s:
            continue
        s = PAT.sub(NOTE, s)
        assert "data:audio" not in s, f
        open(f, "w", encoding="utf-8").write(s)
        n += 1
    print("stripped audio in %d pages" % n)


if __name__ == "__main__":
    main()
