# -*- coding: utf-8 -*-
"""《幼学琼林》底本抽取：子夜星整理本（gb18030 四页），按「●类」切篇、以「。」切句。

产出 scripts/yx_source.py：SEC = [(类名, [句, ...]), ...]（33 类），及 VOL 归属。
用法：python3 scripts/extract_source.py /tmp/yx.html /tmp/yx_02.html /tmp/yx_03.html /tmp/yx_04.html
"""
import re, html, sys, pprint

VOLS = {
    "天文": "卷一", "地舆": "卷一", "岁时": "卷一", "朝廷": "卷一", "文臣": "卷一", "武职": "卷一",
    "祖孙父子": "卷二", "兄弟": "卷二", "夫妇": "卷二", "叔侄": "卷二", "师生": "卷二",
    "朋友宾主": "卷二", "婚姻": "卷二", "女子": "卷二", "外戚": "卷二", "老幼寿诞": "卷二",
    "身体": "卷二", "衣服": "卷二",
    "人事": "卷三", "饮食": "卷三", "宫室": "卷三", "器用": "卷三", "珍宝": "卷三",
    "贫富": "卷三", "疾病死丧": "卷三",
    "文事": "卷四", "科第": "卷四", "制作": "卷四", "技艺": "卷四", "讼狱": "卷四",
    "释道鬼神": "卷四", "鸟兽": "卷四", "花木": "卷四",
}

# 明显讹字（OCR/传刻），只正其形，不动底本用字之异
FIX = [
    ("王皇为皇", "三皇为皇"), ("天于天下之主", "天子天下之主"), ("礼都春官", "礼部春官"),
    ("甲乙属本", "甲乙属木"), ("其色发，故中央帝", "其色黄，故中央帝"),
    ("多多益券", "多多益善"), ("即以知县之以称", "即知县之称"),
    ("回阿香", "曰阿香"), ("歘火", "欻火"), ("尽属帮", "尽属邦"),
    ("帮。", "邦。"), ("雨者睛之馀", "雨者晴之馀"), ("为学己大成", "为学已大成"),
    ("全瓯覆宰相之名", "金瓯覆宰相之名"), ("贰候", "贰侯"), ("羡仇番之为主簿", "羡仇香之为主簿"), ("郭汲为并州守", "郭伋为并州守"),
    ("尝合甘棠之下", "尝舍甘棠之下"), ("即知县之以称", "即知县之称"),
    ("名为千蛊", "名为干蛊"), ("伯俞位杖", "伯俞泣杖"), ("鳞趾呈祥", "麟趾呈祥"),
    ("考、已身", "考、己身"),
    ("不弃槽糠", "不弃糟糠"),
]


def clean(body, name):
    body = re.sub(r"<br[^>]*>", "\n", body)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body)
    body = body.replace("●" + name, "")
    body = re.sub(r"〔共\s*4\s*頁〕", "", body)
    body = re.sub(r"\s+", "", body)
    # 行内注音（如 廌(zhì)史）移到注里，正文只留字
    body = re.sub(r"\([a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü\s:]+\)", "", body)
    return body


def parse(paths):
    secs = []
    for pi, p in enumerate(paths):
        s = open(p, "rb").read().decode("gb18030", "ignore").replace("\r", "")
        marks = [(m.start(), m.group(1).strip()) for m in re.finditer(r"<b>●([^<]{1,8})</b>", s)]
        # 卷四首页在 ●科第 之前是「文事」，站上未标头
        if pi == 3 and marks:
            secs.append(("文事", split(clean(s[:marks[0][0]], ""))))
        for i, (pos, name) in enumerate(marks):
            end = marks[i + 1][0] if i + 1 < len(marks) else len(s)
            secs.append((name, split(clean(s[pos:end], name))))
    return secs


def split(txt):
    out = []
    for seg in txt.split("。"):
        seg = seg.strip("。 　")
        if len(seg) < 2:
            continue
        # 去掉篇末页码尾字
        seg = re.sub(r"^[0-9]+$", "", seg)
        out.append(seg + "。")
    return [x for x in out if len(x) > 3]


def apply_fix(s):
    for a, b in FIX:
        s = s.replace(a, b)
    return s


if __name__ == "__main__":
    secs = parse(sys.argv[1:])
    fixed = [(n, [apply_fix(x) for x in ss]) for n, ss in secs]
    with open("/home/user/Doubao/chats/38458486221466626/幼学琼林/scripts/yx_source.py", "w", encoding="utf-8") as f:
        f.write("# -*- coding: utf-8 -*-\n")
        f.write('"""《幼学琼林》底本：明·程登吉撰，子夜星整理本。SEC = [(类名, 卷, [句...]), ...]\n')
        f.write("底本讹字已正者见 extract_source.py 的 FIX 表；异文不径改，页内注。\n\"\"\"\n")
        f.write("SEC = " + pprint.pformat([(n, VOLS.get(n, ""), ss) for n, ss in fixed], width=120) + "\n")
    total = sum(len(x[1]) for x in fixed)
    print("sections", len(fixed), "sentences", total)
    for n, ss in fixed:
        print(f"  {n}\t{VOLS.get(n,'?')}\t{len(ss)}")
