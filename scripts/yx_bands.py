# -*- coding: utf-8 -*-
"""幼学琼林「六格句图」画具分配：一课三排六格，一格一句（一句内含上下半句）。

BANDS = {no: (课名, 卷, "课", [(左具, 句, 右具, 句), ×3])}
"""
from dui_paint import (cloud, sun, sun_clear, mountain_layers, mountain_steep,
                       stream_curves, birds_far, moon_water, figure,
                       rain_sky, rainbow, duo, flash_light, chrys_frost,
                       thunder_cloud, cart, w_moon_stars, sun_crow,
                       star_north, stars_east, w_cloud_rise, rain,
                       dog_sit, w_ox, rabbit, ice_floes,
                       w_snow_bamboo, w_snow_thaw, wind_sweep, wind_reed, w_dog_cow, w_dipper_sun,
                       moon_allnight, halberd_sun, w_cloud_star_water,
                       w_wind_rain_bell)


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
    2: ("羊角雷鞭", "卷一", "课", [
        (cell(wind_sweep, flash_light), "旋风名为羊角，闪电号曰雷鞭。",
         cell(chrys_frost, moon_water), "青女乃霜之神，素娥即月之号。"),
        (cell(cart, w_wind_rain_bell), "雷部至捷之鬼曰律令，雷部推车之女曰阿香。",
         cell(w_cloud_rise, w_snow_thaw), "云师系是丰隆，雪神乃是滕六。"),
        (cell(thunder_cloud, wind_reed), "欻火、谢仙，俱掌雷火；飞廉、箕伯，悉是风神。",
         cell(flash_light, moon_allnight), "列缺乃电之神，望舒是月之御。"),
    ]),
    3: ("雪兆丰年", "卷一", "课", [
        (cell(rain, sun_clear), "甘霖、甘澍，仅指时雨；玄穹、彼苍，悉称上天。",
         cell(w_snow_bamboo, sun_crow), "雪花飞六出，先兆丰年；日上已三竿，乃云时晏。"),
        (cell(w_dog_cow, sun), "蜀犬吠日，比人所见甚稀；吴牛喘月，笑人畏惧过甚。",
         cell(rainbow, rain), "望切者，若云霓之望；恩深者，如雨露之恩。"),
        (cell(star_north, stars_east), "参商二星，其出没不相见；牛女两宿，惟七夕一相逢。",
         cell(rabbit, w_dipper_sun), "后羿妻，奔月宫而为嫦娥；傅说死，其精神托于箕尾。"),
    ]),
    4: ("披星戴月", "卷一", "课", [
        (cell(w_moon_stars, rain), "披星戴月，谓早夜之奔驰；沐雨栉风，谓风尘之劳苦。",
         cell(w_cloud_rise, sun_clear), "事非有意，譬如云出无心；恩可遍施，乃曰阳春有脚。"),
        (cell(sun, halberd_sun), "馈物致敬，曰敢效献曝之忱；托人转移，曰全赖回天之力。",
         cell(w_snow_thaw, sun_clear), "感救死之恩，曰再造；诵再生之德，曰二天。"),
        (cell(ice_floes, mountain_layers), "势易尽者若冰山，事相悬者如天壤。",
         cell(stars_east, thunder_cloud), "晨星谓贤人廖落，雷同谓言语相符。"),
    ]),
}
