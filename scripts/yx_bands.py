# -*- coding: utf-8 -*-
"""幼学琼林「六格句图」画具分配：一课三排六格，一格一句（一句内含上下半句）。

BANDS = {no: (课名, 卷, "课", [(左具, 句, 右具, 句), ×3])}
"""
from dui_paint import (cloud, sun, sun_clear, mountain_layers, mountain_steep,
                       stream_curves, birds_far, waves, moon_water, figure,
                       rain_sky, rainbow, duo)


def person(d, box):
    figure(d, box, 0.52, 0.60, 1.0)


def cell(a, b):
    return duo(a, b, split_gap=0.06)


BANDS = {
    1: ("混沌初开", "卷一", "课", [
        (cell(cloud, sun), "混沌初开，乾坤始奠。",
         cell(mountain_layers, stream_curves), "气之轻清上浮者为天，气之重浊下凝者为地。"),
        (cell(sun, moon_water), "日为众阳之宗，月乃太阴之象。",
         cell(mountain_layers, person), "日月五星，谓之七政；天地与人，谓之三才。"),
        (cell(rainbow, moon_water), "虹名螮蝀，乃天地之淫气；月里蟾蜍，是月魄之精光。",
         cell(birds_far, rain_sky), "风欲起而石燕飞，天将雨而商羊舞。"),
    ]),
}
