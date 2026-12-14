from dui_paint import sun_crow, hen_pig, tiger, dragon
from dui_paint import (melon_fruit, two_ducks, long_robe, w_auspice, w_moon_stars, stars_east,
                       w_sunset_cloud, white_general, eyes_brows, w_snow_frost_hair,
                       w_cane_zheng, w_dipper_sun, water_clock, stele, w_dawn_dusk,
                       grass_root, w_ink_paper, lips, w_teeth_lips, dog_sit, w_square_rule, w_four_books,
                       ice_floes, mountain_steep, egg_case, guan_robe, short_robe, long_robe, hat, hemp_shoe, horn_belt, rolled_sleeve, jade_gui, w_four_books, w_child_hat_angler_coat, loom_cut, coins, swallow_pin, straw_sandal, gold_ring, flag, cart, hut_tower, wine_house, w_ink_paper, scroll, moss_step, stream_curves, stone_chime, moon_allnight, water_clock, w_square_rule, mountain_layers, grass, empty_ladle, tortoise_shell, halberd_sun, cart, lamp, willow_pond, hen_pig, rainbow, dragon, tiger, ivory_comb, flame, coins,
                       guest_bed, hat_robe, flag, wine_house, w_herb_bath, lotus_bud, stream_curves,
                       hoe_man, elephant, porridge_pot, straw_sandal,
                       halberd_sun, w_pine_cypress, w_pine_cypress, star_crown, crane,
                       sun_clear, moon_west, bow, mountain_layers, empty_ladle,
                       bell, moss_step, egg_case, swallow_pin, moon_allnight,
                       w_crane_turtle, tortoise_shell, dragon_pearl, jade_gui, earthworm_brick, bear, w_two_insects, blossom, bell,
                       catkin, profile, w_wall_pass, peony_butterfly, small_lotus, lotus, willow, willow_pond,
                       w_ice_moon, porridge_pot, incense_burner, stone_chime,
                       girl_swing, shears_hair, merge2, mock_self, w_square_rule,
                       w_new_old, powder_rouge, wine_house, crowd_door, fan,
                       seal_ribbon, jade_gui, cart, w_visit, tea_wine, guest_bed, armor, coins, lamp, w_ink_paper,
                       w_horse_peng)
from dui_paint import (w_scholar_monk, talisman, pagoda, dust_pot, goose, gourd_world, beast,
                       qilin, phoenix, horse, horse_mount, ox_plow, sheep, duck_short, goose_flock,
                       cat_sit, w_ant_bees, peacock, hare_fox, hound, deer, two_pheasants, gate,
                       blossom, cloud, elephant, melon_fruit, two_ducks, swallow)

from dui_paint import hat_robe, tea_wine, phoenix, patched_child, profile, ox_plow, sun_clear, gate,\
    crowd_door, rabbit, sword, rainbow, coins, crane, armor, cricket, w_two_insects, bird, bird_wing, stele, horse

from dui_paint import trellis, pine, magpie_nest, hall_wind, ape, hat, hut_fence, wings_hair, \
    egg_case, mountain_steep, curtain_pillow, ellipse, bow, two_pheasants, child_loose

from dui_paint import crabapple_bird, peony_butterfly, powder_rouge, shears_hair, celery, \
    w_bend_willow, autumn_sun, path_flowers, blossom_willow, cassia_branch, chrys, w_herb_bath, \
    thorn_weed, pine, bamboo, bamboo_rail, trellis, olive_grape, peach_branch, wutong_citrus, \
    peony_butterfly as peony, w_sorghum_melon, w_grasses, grass_root, lotus, incense_burner, \
    long_robe, hat_robe, sun_clear, moon_west, rain, snow_door, mountain_layers, flame

# -*- coding: utf-8 -*-

"""幼学琼林「六格句图」画具分配：一课三排六格，一格一句（一句内含上下半句）。"""




def quad(a, b, c, d):
    def f(dr, box):
        w = (box[2] - box[0]) / 2.0
        h = (box[3] - box[1]) / 2.0
        a(dr, (box[0], box[1], box[0] + w, box[1] + h))
        b(dr, (box[0] + w, box[1], box[2], box[1] + h))
        c(dr, (box[0], box[1] + h, box[0] + w, box[3]))
        d(dr, (box[0] + w, box[1] + h, box[2], box[3]))
    return f

def cell(a, b):
    return duo(a, b, split_gap=0.06)

# ── 身体类专供画具（061 起）：五官、耳、臂、头、胸 ──
import dui_paint as _D

_INK, _INK2 = _D.INK, _D.INK2


def face_side(d, box):
    """正面五官：眉目鼻口，眼眶双瞳（重瞳之形）。"""
    _D.ellipse(d, box, 0.50, 0.50, 0.23, 0.30, fill=(240, 231, 214), outline=_INK, w=2, a=214)
    for cx in (0.40, 0.60):
        _D.ellipse(d, box, cx, 0.45, 0.045, 0.028, fill=(250, 247, 238), outline=_INK, w=2, a=215)
        _D.ellipse(d, box, cx - 0.008, 0.450, 0.012, 0.014, fill=_INK, outline=None, w=0, a=225)
        _D.ellipse(d, box, cx + 0.010, 0.452, 0.008, 0.010, fill=_INK, outline=None, w=0, a=200)
        _D.line(d, box, [(cx - 0.070, 0.382), (cx + 0.070, 0.378)], col=_INK, w=2, a=180)
    _D.line(d, box, [(0.500, 0.470), (0.480, 0.560), (0.508, 0.560)], col=_INK, w=2, a=190)
    _D.line(d, box, [(0.440, 0.640), (0.500, 0.648), (0.560, 0.640)], col=(150, 90, 80), w=2, a=200)


def ear_three(d, box):
    """耳有三漏：一耳三孔。"""
    _D.line(d, box, [(0.10, 0.84), (0.90, 0.84)], col=_INK2, w=1, a=130)
    _D.ellipse(d, box, 0.50, 0.52, 0.13, 0.19, fill=(238, 226, 208), outline=_INK, w=2, a=214)
    _D.line(d, box, [(0.40, 0.50), (0.34, 0.44), (0.36, 0.62)], col=_INK, w=2, a=190)
    for (u, v) in [(0.52, 0.40), (0.56, 0.50), (0.52, 0.60)]:
        _D.ellipse(d, box, u, v, 0.018, 0.014, fill=_INK2, outline=None, w=0, a=215)


def arm_four(d, box):
    """臂有四肘：一臂分四节。"""
    _D.line(d, box, [(0.10, 0.84), (0.90, 0.84)], col=_INK2, w=1, a=130)
    _D.poly(d, box, [(0.18, 0.74), (0.30, 0.36), (0.58, 0.30), (0.80, 0.66),
                     (0.78, 0.76), (0.52, 0.46), (0.36, 0.52), (0.28, 0.78)],
            fill=(238, 226, 208), outline=_INK, w=2, a=212)
    for k in range(3):
        u = 0.30 + k * 0.14
        _D.line(d, box, [(u, 0.40 + k * 0.02), (u + 0.05, 0.62 - k * 0.02)], col=_INK, w=1, a=165)


def head_hollow(d, box):
    """顶若圩：一头，头顶中央低凹（圩者，凹也）。"""
    _D.line(d, box, [(0.10, 0.84), (0.90, 0.84)], col=_INK2, w=1, a=130)
    _D.ellipse(d, box, 0.50, 0.56, 0.22, 0.27, fill=(238, 226, 208), outline=_INK, w=2, a=214)
    _D.line(d, box, [(0.34, 0.365), (0.42, 0.405), (0.50, 0.435), (0.58, 0.405), (0.66, 0.365)],
            col=_INK, w=2, a=205)
    _D.line(d, box, [(0.42, 0.60), (0.46, 0.645), (0.54, 0.645), (0.58, 0.60)], col=_INK, w=2, a=180)


def chest_four(d, box):
    """胸四乳：一胸四乳。"""
    _D.line(d, box, [(0.10, 0.84), (0.90, 0.84)], col=_INK2, w=1, a=130)
    _D.poly(d, box, [(0.22, 0.78), (0.28, 0.34), (0.72, 0.34), (0.78, 0.78)],
            fill=(238, 226, 208), outline=_INK, w=2, a=212)
    for (u, v) in [(0.40, 0.48), (0.60, 0.48), (0.40, 0.64), (0.60, 0.64)]:
        _D.ellipse(d, box, u, v, 0.022, 0.016, fill=(206, 176, 160), outline=_INK, w=1, a=205)



from dui_paint import (cloud, sun, sun_clear, mountain_layers, mountain_steep, stream_curves,
                       birds_far, moon_water, figure, rain_sky, rainbow, duo,
                       flash_light, chrys_frost, thunder_cloud, cart, w_moon_stars,
                       sun_crow, star_north, stars_east, w_cloud_rise, rain, dog_sit,
                       w_ox, rabbit, ice_floes, w_snow_bamboo, w_snow_thaw, wind_sweep,
                       wind_reed, w_dog_cow, w_dipper_sun, moon_allnight, halberd_sun,
                       w_cloud_star_water, w_wind_rain_bell, tiger, jade_bi, gorge_water,
                       red_door, bridge, ox_gorge, deer_marsh, qingluo_dai, w_pass_water, w_wall_pass,
                       yuanliang_zhai, chu_guan, w_mount_river, gate, w_wind_water, incense_burner, east_mountain,
                       alley, crowd_door, stele, horse, hoe_man, ox_plow, road_end, talisman,
                       w_lane_road_song, w_chant, w_square_rule, w_deep_shallow, willow_lane,
                       hut_fence, sun_clear, spring_grass, red_door, bamboo, flame, stars_east, w_sorghum_melon, grass, small_lotus, moon_west, hat, incense_burner, east_mountain, bamboo,
                       flame, stele, mountain_steep, mountain_layers, sun_peak, moon_water,
                       w_flute_jia, wutong_citrus, crescent, moon_allnight, water_clock,
                       w_dawn_dusk, w_cloud_rise, sun_crow, sun, hat, w_drunk_chess, snow_door,
                       jade_bi, palace, sword, dragon, tiger, gate, scroll, hall_wind, eyes_brows, w_teeth_lips, qilin,
                       thorn_hairpin, short_robe, tang_drum, star_north, tower, xiezhi, axe_robe, w_bell_maid, qin, army_camp, coins, jia, peony_butterfly, envoy_boat,
                       tea_wine, wine_house, lamp, bridge, moon_water, equinox_solstice, rain_sky,
                       hen_pig, book_window, sun_peak, boat_wave, lotus_leaf, magpie_nest,
                       crowd_door, traveler, mountain_steep, stream_curves, talisman, stele,
                       road_end, horse, cart, alley, w_new_old, blossom, palace)



def person(d, box):
    figure(d, box, 0.52, 0.60, 1.0)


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
    5: ("杞人忧天", "卷一", "课", [
        (cell(person, sun_crow), "心多过虑，何异杞人忧天；事不量力，不殊夸父追日。",
         cell(sun_clear, w_snow_thaw), "如夏日之可畏，是谓赵盾；如冬日之可爱，是谓赵衰。"),
        (cell(gate, chrys_frost), "齐妇含冤，三年不雨；邹衍下狱，六月飞霜。",
         cell(star_north, sun), "父仇不共戴天，子道须当爱日。"),
        (cell(sun_clear, stars_east), "盛世黎民，嬉游于光天化日之下；太平天子，上召夫景星庆云之祥。",
         cell(rain, rainbow), "夏时大禹在位，上天雨金；春秋孝经既成，赤虹化玉。"),
        (cell(wind_sweep, tiger), "箕好风，毕好雨，比庶人愿欲不同；风从虎，云从龙，比君臣会合不偶。",
         cell(rain, sun_clear), "雨旸时若，系是休徵；天地交泰，称斯盛世。"),
    ]),
    6: ("黄帝画野", "卷一", "课", [
        (cell(w_wall_pass, gorge_water), "黄帝画野，始分都邑；夏禹治水，初奠山川。",
         cell(mountain_layers, red_door), "宇宙之江山不改，古今之称谓各殊。"),
        (cell(chu_guan, bridge), "北京原属幽燕，金台是其异号；南京原为建业，金陵又是别名。",
         cell(stream_curves, w_mount_river), "浙江是武林之区，原为越国；江西是豫章之地，又曰吴皋。"),
        (cell(w_mount_river, ox_gorge), "福建省属闽中，湖广地名三楚。",
         cell(mountain_steep, w_pass_water), "东鲁西鲁，即山东山西之分；东粤西粤，乃广东广西之域。"),
    ]),
    7: ("五岳五湖", "卷一", "课", [
        (cell(gorge_water, w_wall_pass), "河南在华夏之中，故曰中州；陕西即长安之地，原为秦境。",
         cell(ox_gorge, deer_marsh), "四川为西蜀，云南为古滇。"),
        (cell(mountain_steep, stream_curves), "贵州省近蛮方，自古名为黔地。",
         cell(mountain_layers, w_mount_river), "东岳泰山，西岳华山，南岳衡山，北岳恒山，中岳嵩山，此为天下之五岳；饶州之鄱阳，岳州之青草，润州之丹阳，鄂州之洞庭，苏州之太湖，此为天下之五湖。"),
        (cell(w_wall_pass, qingluo_dai), "金城汤池，谓城池之巩固；砺山带河，乃封建之誓盟。",
         cell(red_door, yuanliang_zhai), "帝都曰京师，故乡曰梓里。"),
    ]),
    8: ("蓬莱弱水", "卷一", "课", [
        (cell(gorge_water, mountain_steep), "蓬莱弱水，惟飞仙可渡；方壶员峤，乃仙子所居。",
         cell(w_mount_river, sun_clear), "沧海桑田，谓世事之多变；河清海晏，兆天下之升平。"),
        (cell(w_wind_water, incense_burner), "水神曰冯夷，又曰阳侯；火神曰祝融，又曰回禄。",
         cell(moon_water, stream_curves), "海神曰海若，海眼曰尾闾。"),
        (cell(moon_water, w_mount_river), "望人包容，曰海涵；谢人恩泽，曰河润。",
         cell(stream_curves, person), "无系累者，曰江湖散人；负豪气者，曰湖海之士。"),
    ]),
    9: ("中流砥柱", "卷一", "课", [
        (cell(yuanliang_zhai, mountain_steep), "问舍求田，原无大志；掀天揭地，方是奇才。",
         cell(wind_sweep, ox_gorge), "凭空起事，谓之平地风波；独立不移，谓之中流砥柱。"),
        (cell(gorge_water, w_pass_water), "黑子弹丸，漫言至小之邑；咽喉右臂，皆言要害之区。",
         cell(yuanliang_zhai, chu_guan), "独立难持，曰一木焉能支大厦；英雄自恃，曰丸泥亦可封函关。"),
        (cell(sun_clear, mountain_layers), "事先败而后成，曰失之东隅，收之桑榆；事将成而终止，曰为山九仞，功亏一篑。",
         cell(moon_water, birds_far), "以蠡测海，喻人之见小；精卫衔石，比人之徒劳。"),
    ]),
    10: ("跋涉康庄", "卷一", "课", [
        (cell(mountain_layers, bridge), "跋涉谓行路艰难，康庄谓道路平坦。",
         cell(mountain_steep, deer_marsh), "硗地曰不毛之地，美田曰膏腴之田。"),
        (cell(mountain_layers, w_pass_water), "得物无所用，曰如获石田；为学已大成，曰诞登道岸。",
         cell(stream_curves, qingluo_dai), "淄渑之滋味可辨，泾渭之清浊当分。"),
        (cell(stream_curves, east_mountain), "泌水乐饥，隐居不仕；东山高卧，谢职求安。",
         cell(qingluo_dai, mountain_steep), "圣人出则黄河清，太守廉则越石见。"),
    ]),
}


BANDS[11] = ("美俗仁里", "卷一", "课", [
    (cell(willow_lane, crowd_door), "美俗曰仁里，恶俗曰互乡。",
     cell(stele, cart), "里名胜母，曾子不入；邑号朝歌，墨翟回车。"),
    (cell(hoe_man, ox_plow), "击壤而歌，尧帝黎民之自得；让畔而耕，文王百姓之相推。",
     cell(road_end, stele), "费长房有缩地之方，秦始皇有鞭石之法。"),
    (cell(stream_curves, sun_clear), "尧有九年之水患，汤有七年之旱灾。",
     cell(w_square_rule, stream_curves), "商鞅不仁而阡陌开，夏桀无道而伊洛竭。"),
    (cell(spring_grass, stream_curves), "道不拾遗，由在上有善政；海不扬波，知中国有圣人。",),
])

BANDS[12] = ("爆竹除旧", "卷一", "课", [
    (cell(bamboo, talisman), "爆竹一声除旧，桃符万户更新。",
     cell(sun_clear, person), "履端，是初一元旦；人日，是初七灵辰。"),
    (cell(blossom, tea_wine), "元日献君以椒花颂，为祝遐龄；元日饮人以屠苏酒，可除疠疫。",
     cell(w_new_old, spring_grass), "新岁曰王春，去年曰客岁。"),
    (cell(lamp, bridge), "火树银花合，谓元宵灯火之辉煌；星桥铁锁开，谓元夕金吾之不禁。",
     cell(equinox_solstice, stream_curves), "二月朔为中和节，三月三为上巳辰。"),
])

BANDS[13] = ("寒食初伏", "卷一", "课", [
    (cell(equinox_solstice, rain_sky), "冬至百六是清明，立春五戊为春社。",
     cell(willow_lane, sun_clear), "寒食节是清明前一日，初伏日是夏至第三庚。"),
    (cell(w_sorghum_melon, small_lotus), "四月乃是麦秋，端午却为蒲节。",
     cell(book_window, sun_peak), "六月六日，节名天贶；五月五日，序号天中。"),
    (cell(boat_wave, mountain_steep), "端阳竞渡，吊屈原之溺水；重九登高，效桓景之避灾。",
     cell(hen_pig, magpie_nest), "五戊鸡豚宴社，处处饮治聋之酒；七夕牛女渡河，家家穿乞巧之针。"),
])


BANDS[14] = ("中秋月朗", "卷一", "课", [
    (cell(moon_west, wind_sweep), "中秋月朗，明皇亲游于月殿；九日风高，孟嘉帽落于龙山。",
     cell(incense_burner, talisman), "秦人岁终祭神曰腊，故至今以十二月为腊；始皇当年御讳曰政，故至今读正月为征。"),
    (cell(bamboo, east_mountain), "东方之神曰太皞，乘震而司春，甲乙属木，木则旺于春，其色青，故春帝曰青帝。",
     cell(flame, sun_clear), "南方之神曰祝融，居高而司夏，丙丁属火，火则旺于夏，其色赤，故夏帝曰赤帝。"),
    (cell(stele, mountain_steep), "西方之神曰蓐收，当兑而司秋，庚辛属金，金则旺于秋，其色白，故秋帝曰白帝。",
     cell(ice_floes, moon_water), "北方之神曰玄冥，乘坎而司冬，壬癸属水，水则旺于冬，其色黑，故冬帝曰黑帝。"),
])

BANDS[15] = ("葭灰候气", "卷一", "课", [
    (cell(mountain_layers, spring_grass), "中央戊己属土，其色黄，故中央帝曰黄帝。",
     cell(sun_peak, moon_water), "夏至一阴生，是以天时渐短；冬至一阳生，是以日晷初长。"),
    (cell(w_flute_jia, wutong_citrus), "冬至到而葭灰飞，立秋至而梧叶落。",
     cell(crescent, moon_west), "上弦谓月圆其半，系初八、九；下弦谓月缺其半，系廿二、三。"),
    (cell(sun_crow, moon_water), "月光都尽谓之晦，三十日之名；月光复苏谓之朔，初一日之号；月与日对谓之望，十五日之称。",
     cell(moon_allnight, crescent), "初一是死魄，初二旁死魄，初三哉生明，十六始生魄。"),
])

BANDS[16] = ("三浣三馀", "卷一", "课", [
    (cell(sun_clear, spring_grass), "翌日、诘朝，言皆明日；谷旦、吉旦，悉是良辰。",
     cell(water_clock, sun_peak), "片晌即谓片时，日曛乃云日暮。"),
    (cell(w_dawn_dusk, road_end), "畴昔曩者，俱前日之谓；黎明昧爽，皆将曙之时。",
     cell(moon_west, book_window), "月有三浣：初旬十日为上浣，中旬十日为中浣，下旬十日为下浣；学足三馀：夜者日之馀，冬者岁之馀，雨者晴之馀。"),
    (cell(sun, moon_west), "以术愚人，曰朝三暮四；为学求益，曰日就月将。",
     cell(lamp, moon_allnight), "焚膏继晷，日夜辛勤；俾昼作夜，晨昏颠倒。"),
])


BANDS[17] = ("虚延岁月", "卷一", "课", [
    (cell(road_end, w_dawn_dusk), "自愧无成，曰虚延岁月；与人共语，曰少叙寒暄。",
     cell(flame, ice_floes), "可憎者，人情冷暖；可厌者，世态炎凉。"),
    (cell(snow_door, flame), "周末无寒年，因东周之懦弱；秦亡无燠岁，由嬴氏之凶残。",
     cell(stars_east, spring_grass), "泰阶星平曰泰平，时序调和曰玉烛。"),
    (cell(hut_fence, hen_pig), "岁歉曰饥馑之岁，年丰曰大有之年。",
     cell(w_drunk_chess, hut_fence), "唐德宗之饥年，醉人为瑞；梁惠王之凶岁，野莩堪怜。"),
])

BANDS[18] = ("丰年玉谷", "卷一", "课", [
    (cell(jade_bi, w_sorghum_melon), "丰年玉，荒年谷，言人品之可珍；薪如桂，食如玉，言薪米之腾贵。",
     cell(incense_burner, hoe_man), "春祈秋报，农夫之常规；夜寐夙兴，吾人之勤事。"),
    (cell(sun, moon_west), "韶华不再，吾辈须当惜阴；日月其除，志士正宜待旦。",),
])

BANDS[19] = ("三皇五帝", "卷一", "课", [
    (cell(stele, palace), "三皇为皇，五帝为帝。",
     cell(book_window, sword), "以德行仁者王，以力假仁者霸。"),
    (cell(sun, palace), "天子天下之主，诸侯一国之君。",
     cell(person, stele), "官天下，乃以位让贤，家天下，是以位传子。"),
    (cell(palace, w_wall_pass), "陛下，尊称天子；殿下，尊重宗藩。",
     cell(dragon, tiger), "皇帝即位曰龙飞，人臣觐君曰虎拜。"),
])


BANDS[20] = ("纶音懿旨", "卷一", "课", [
    (cell(scroll, palace), "皇帝之言，谓之纶音；皇后之命，乃称懿旨。",
     cell(red_door, hall_wind), "椒房是皇后所居，枫宸乃人君所莅。"),
    (cell(eyes_brows, w_teeth_lips), "天子尊崇，故称元首；臣邻辅翼，故曰股肱。",
     cell(dragon, qilin), "龙之种，麟之角，俱誉宗藩；君之储，国之贰，首称太子。"),
    (cell(palace, jade_bi), "帝子爰立青宫，帝印乃是玉玺。",
     cell(stars_east, book_window), "宗室之派，演于天潢；帝胄之谱，名为玉牒。"),
])

BANDS[21] = ("前星耀彩", "卷一", "课", [
    (cell(stars_east, mountain_steep), "前星耀彩，共祝太子以千秋；嵩岳效灵，三呼天子以万岁。",
     cell(jade_bi, w_bell_maid), "神器大宝，皆言帝位；妃嫔媵嫱，总是宫娥。"),
    (cell(thorn_hairpin, short_robe), "姜后脱簪而待罪，世称哲后；马后练服以鸣俭，共仰贤妃。",
     cell(sun_peak, qin), "唐放勋德配昊天，遂动华封之三祝；汉太子恩覃少海，乃兴乐府之四歌。"),
])

BANDS[22] = ("三公三台", "卷一", "课", [
    (cell(mountain_layers, sun_crow), "帝王有出震向离之象，大臣有补天浴日之功。",
     cell(stars_east, star_north), "三公上应三台，郎官上应列宿。"),
    (cell(tower, w_square_rule), "宰相位居台铉，吏部职掌铨衡。",
     cell(book_window, w_sorghum_melon), "吏部天官大冢宰，户部地官大司徒。"),
    (cell(incense_burner, sword), "礼部春官大宗伯，兵部夏官大司马。",
     cell(xiezhi, axe_robe), "刑部秋官大司寇，工部冬官大司空。"),
])


BANDS[23] = ("都宪中丞", "卷一", "课", [
    (cell(xiezhi, book_window), "都宪中丞，都御史之号；内翰学士，翰林院之称。",
     cell(envoy_boat, stele), "天使，誉称行人；司成，尊称祭酒。"),
    (cell(hall_wind, xiezhi), "称都堂曰大抚台，称巡按曰大柱史。",
     cell(gate, stele), "方伯、藩侯，左右布政之号；宪台、廉宪，提刑按察之称。"),
    (cell(w_square_rule, scroll), "宗师称为大文衡，副使称为大宪副。",
     cell(palace, tower), "郡侯、邦伯，知府名尊；郡丞、贰侯，同知誉美。"),
])

BANDS[24] = ("郡宰别驾", "卷一", "课", [
    (cell(cart, xiezhi), "郡宰、别驾，乃称通判；司理、廌史，赞美推官。",
     cell(horse, gate), "刺史、州牧，乃知州之两号；廌史、台谏，即知县之以称。"),
    (cell(red_door, hoe_man), "乡宦曰乡绅，农官曰田畯。",
     cell(scroll, army_camp), "钧座、台座，皆称仕宦；帐下、麾下，并美武官。"),
    (cell(stele, w_bell_maid), "秩官既分九品，命妇亦有七阶。",
     cell(thorn_hairpin, peony_butterfly), "一品曰夫人，二品亦夫人，三品曰淑人，四品曰恭人，五品曰宜人，六品曰安人，七品曰孺人。"),
])

BANDS[25] = ("金花诰", "卷一", "课", [
    (cell(scroll, blossom), "妇人受封曰金花诰，状元报捷曰紫泥封。",
     cell(jia, coins), "唐玄宗以金瓯覆宰相之名，宋真宗以美珠箝谏臣之口。"),
    (cell(horse, red_door), "金马玉堂，羡翰林之声价；朱幡皂盖，仰郡守之威仪。",
     cell(tower, hall_wind), "台辅曰紫阁名公，知府曰黄堂太守。"),
    (cell(stele, horse), "府尹之禄二千石，太守之马五花骢。",
     cell(sun, xiezhi), "代天巡狩，赞称巡按；指日高升，预贺官僚。"),
])

from dui_paint import (seal_ribbon, armor, brush, willow, fish, porridge_pot,
                       grass_root, peacock, hound, padded_jacket, two_pheasants)

BANDS[26] = ("下车解组", "卷一", "课", [
    (cell(cart, seal_ribbon), "初到任曰下车，告致仕曰解组。",
     cell(w_wall_pass, seal_ribbon), "藩垣屏翰，方伯犹古诸侯之国；墨绶铜章，令尹即古子男之邦。"),
    (cell(gate, scroll), "太监掌阉门之禁令，故曰阉宦；朝臣皆缙笏于绅间，故曰缙绅。",
     cell(sword, brush), "萧曹相汉高，曾为刀笔吏；汲黯相汉武，真是社稷臣。"),
    (cell(willow, hut_fence), "召伯布文王之政，尝合甘棠之下，后人思其遗爱，不忍伐其树；孔明有王佐之才，尝隐草庐之中，先主慕其令名，乃三顾其庐。",
     cell(fish, porridge_pot), "鱼头参政，鲁宗道秉性骨鲠；伴食宰相，卢怀慎居位无能。"),
])

BANDS[27] = ("黑王相公", "卷一", "课", [
    (cell(person, armor), "王德用，人称黑王相公；赵清献，世号铁面御史。",
     cell(grass_root, horse), "汉刘宽责民，蒲鞭示辱；项仲山洁己，饮马投钱。"),
    (cell(peacock, hound), "李善感直言不讳，竟称鸣凤朝阳；汉张纲弹劾无私，直斥豺狼当道。",
     cell(crowd_door, cart), "民爱邓侯之政，挽之不留；人言谢令之贪，推之不去。"),
    (cell(padded_jacket, w_sorghum_melon), "廉范守蜀郡，民歌五裤；张堪守渔阳，麦穗两歧。",
     cell(two_pheasants, horse), "鲁恭为中牟令，桑下有驯雉之异；郭汲为并州守，儿童有竹马之迎。"),
])

BANDS[28] = ("一路福星", "卷一", "课", [
    (cell(star_north, incense_burner), "鲜于子骏，宁非一路福星；司马温公，真是万家生佛。",
     cell(peacock, blossom), "鸾凤不栖枳棘，羡仇番之为主簿；河阳遍种桃花，乃潘岳之为县官。"),
    (cell(flame, ox_plow), "刘昆宰江陵，昔日反风灭火；龚遂守渤海，令民卖刀买牛。",
     cell(stele, person), "此皆德政可歌，是以令名攸著。"),
])

from dui_paint import (bow, tiger_tally, white_general, w_drum_soldiers, book_window,
                       boat_wave, halberd_sun, drum, sword_play, w_geese_eagle, envoy_boat)

BANDS[29] = ("韩柳欧苏", "卷一", "课", [
    (cell(brush, armor), "韩柳欧苏，固文人之最著；起翦颇牧，乃武将之多奇。",
     cell(armor, w_drum_soldiers), "范仲淹胸中具数万甲兵，楚项羽江东有八千子弟。"),
    (cell(halberd_sun, tiger_tally), "孙膑吴起，将略堪夸；穰苴尉缭，兵机莫测。",
     cell(book_window, scroll), "姜太公有《六韬》，黄石公有《三略》。"),
    (cell(army_camp, crowd_door), "韩信将兵，多多益善；毛遂讥众，碌碌无奇。",
     cell(armor, white_general), "大将曰干城，武士曰武弁。"),
])

BANDS[30] = ("大镇国", "卷一", "课", [
    (cell(white_general, drum), "都督称为大镇国，总兵称为大总戎。",
     cell(sword, armor), "都阃即是都司，参戎即是参将。"),
    (cell(seal_ribbon, scroll), "千户有户侯之仰，百户有百宰之称。",
     cell(cart, scroll), "以车为户曰辕门，显揭战功曰露布。"),
    (cell(sword, army_camp), "下杀上谓之弑，上伐下谓之征。",
     cell(sword_play, envoy_boat), "交锋为对垒，求和曰求成。"),
])

BANDS[31] = ("凯旋", "卷一", "课", [
    (cell(drum, army_camp), "战胜而回，谓之凯旋；战败而走，谓之奔北。",
     cell(sword, palace), "为君泄恨曰敌忾；为国救难曰勤王。"),
    (cell(wind_sweep, w_geese_eagle), "胆破心寒，比敌人慑服之状；风声鹤唳，惊士卒败北之魂。",
     cell(willow, army_camp), "汉冯异当论功，独立大树下，不夸己绩；汉文帝尝劳军，亲幸细柳营，按辔徐行。"),
    (cell(horse, stream_curves), "苻坚自夸将广，投鞭可以断流；毛遂自荐才奇，处囊便当脱颖。",
     cell(sword, boat_wave), "羞与哙等伍，韩信降作淮阴；无面见江东，项羽羞归故里。"),
])

from dui_paint import (straw_sandal, hen_pig, dog_sit, wutong_citrus, w_square_rule, w_deep_shallow, w_high_low)

BANDS[32] = ("胯下之辱", "卷一", "课", [
    (cell(person, straw_sandal), "韩信受胯下之辱，张良有进履之谦。",
     cell(hen_pig, dog_sit), "卫青为牧猪之奴，樊哙为屠狗之辈。"),
    (cell(wutong_citrus, w_square_rule), "求士莫求全，毋以二卵弃干城之将；用人如用木，毋以寸朽弃连抱之材。",
     cell(w_deep_shallow, w_high_low), "总之君子之身，可大可小；丈夫之志，能屈能伸。"),
    (cell(armor, book_window), "自古英雄，难以枚举；欲详将略，须读武经。"),
])

from dui_paint import (child_horns, child_loose, cassia_branch, laurel, loom_cut,
                       w_wasp_butterfly, magpie_nest, w_cane_zheng)

BANDS[33] = ("五伦九族", "卷二", "课", [
    (cell(book_window, scroll), "何谓五伦，君臣、父子、兄弟、夫妇、朋友；何谓九族，高、曾、祖、考、己身、子、孙、曾、玄。",
     cell(stele, child_loose), "始祖曰鼻祖，远孙曰耳孙。"),
    (cell(palace, child_horns), "父子创造，曰肯构肯堂；父子俱贤，曰是父是子。",
     cell(person, hat), "祖称王父，父曰严君。"),
    (cell(cassia_branch, laurel), "父母俱存，谓之椿萱并茂；子孙发达，谓之兰桂腾芳。",
     cell(wutong_citrus, willow), "桥木高而仰，似父之道；梓木低而俯，如子之卑。"),
])

BANDS[34] = ("阿家阿翁", "卷二", "课", [
    (cell(person, gate), "不痴不聋，不作阿家阿翁；得亲顺亲，方可为人为子。",
     cell(hoe_man, w_wasp_butterfly), "盖父愆，名为干蛊；育义子，乃曰螟蛉。"),
    (cell(child_horns, white_general), "生子当如孙仲谋，曹操羡孙权之语；生子须如李亚子，朱温叹存勖之词。",
     cell(porridge_pot, book_window), "菽水承欢，贫士养亲之乐；义方是训，父亲教子之严。"),
    (cell(loom_cut, stele), "绍箕裘，子承父业；恢先绪，子振家声。",
     cell(lamp, red_door), "具庆下，父母俱存；重庆下，祖父俱在。"),
])

BANDS[35] = ("燕翼贻谋", "卷二", "课", [
    (cell(magpie_nest, stele), "燕翼贻谋，乃称裕后之祖；克绳祖武，是称象贤之孙。",
     cell(peacock, cassia_branch), "称人有令子，曰麟趾呈祥；称宦有贤郎，曰凤毛济美。"),
    (cell(sword, child_loose), "弑父自立，隋杨广之天性何存；杀子媚君，齐易牙之人心何在。",
     cell(child_horns, white_general), "分甘以娱目，王羲之弄孙自乐；问安惟点颔，郭子仪厥孙最多。"),
    (cell(padded_jacket, book_window), "和丸教子，仲郢母之贤；戏彩娱亲，老莱子之孝。",
     cell(scroll, w_cane_zheng), "毛义捧檄，为亲之存；伯俞泣杖，因母之老。"),
])

from dui_paint import (ding, jade_bi, w_stove_lamp, cricket, w_sorghum_melon, w_birds_pair,
                       cassia_branch, blossom, peony_butterfly, w_flute_jia, geese_pass,
                       axe_robe, crane, curtain_pillow, grass_root, willow, jia, qin)

BANDS[36] = ("倚门倚闾", "卷二", "课", [
    (cell(red_door, mountain_steep), "慈母望子，倚门倚闾；游子思亲，陟岵陟屺。",
     cell(child_horns, child_loose), "爱无差等，曰兄子如邻子；分有相同，曰吾翁即若翁。"),
    (cell(jia, hall_wind), "长男为主器，令子可克家。",
     cell(red_door, w_stove_lamp), "子光前曰充闾，子过父曰跨灶。"),
    (cell(jade_bi, child_loose), "宁馨英畏，皆是羡人之儿；国器掌珠，悉是称人之子。",
     cell(cricket, w_sorghum_melon), "可爱者子孙之多，若螽斯之蛰蛰；堪羡者后人之盛，如瓜瓞之绵绵。"),
])

BANDS[37] = ("玉昆金友", "卷二", "课", [
    (cell(willow, child_loose), "天下无不是底父母，世间最难得者兄弟。",
     cell(w_birds_pair, cassia_branch), "须贻同气之光，无伤手足之雅。"),
    (cell(jade_bi, qin), "玉昆金友，羡兄弟之俱贤；伯埙仲篪，谓声气之相应。",
     cell(blossom, peony_butterfly), "兄弟既翕，谓之花萼相辉；兄弟联芳，谓之棠棣竞秀。"),
    (cell(w_birds_pair, geese_pass), "患难相顾，似鹡鸰之在原；手足分离，如雁行之折翼。",
     cell(stele, book_window), "元芳季芳俱盛德，祖太丘称为难弟难兄；宋郊宋祁俱中元，当时人号为大宋小宋。"),
])

BANDS[38] = ("八龙三凤", "卷二", "课", [
    (cell(peacock, crane), "荀氏兄弟，得八龙之佳誉；河东伯仲，有三凤之美名。",
     cell(halberd_sun, child_loose), "东征破斧，周公大义灭亲；遇贼争死，赵孝以身代弟。"),
    (cell(flame, w_sorghum_melon), "煮豆燃萁，谓其相害；斗粟尺布，讥其不容。",
     cell(w_wall_pass, w_birds_pair), "兄弟阋墙，谓兄弟之斗狠；天生羽翼，谓兄弟之相亲。"),
    (cell(curtain_pillow, flame), "姜家大被以同眠，宋君灼艾而分痛。",
     cell(wutong_citrus, grass_root), "田氏分财，忽瘁庭前之荆树；夷齐让国，共采首阳之蕨薇。"),
    (cell(cassia_branch, person), "虽曰安宁之日，不如友生；其实凡今之人，莫如兄弟。"),
])

from dui_paint import (bun_mist, long_robe, pair_walk, gold_ring, jade_gui, hut_tower, w_birds_pair, ivory_comb, silk_reel, moon_allnight, sun_crow, white_general,
                       tea_wine, shears_hair, qin, thorn_hairpin, eyes_brows, lamp, guest_bed,
                       w_qin_se, debate_pair, hen_pig, porridge_pot, w_loom_screen, drum,
                       dusty_pot, empty_ladle, w_butterflies_orioles, w_bamboo_chrys)

BANDS[39] = ("孤阴不生", "卷二", "课", [
    (cell(moon_west, sun), "孤阴则不生，独阳则不长，故天地配以阴阳；男以女为室，女以男为家，故人生偶以夫妇。",
     cell(rain_sky, hut_tower), "阴阳和而后雨泽降，夫妇和而后家道成。"),
    (cell(bun_mist, long_robe), "夫谓妻曰拙荆，又曰内子；妻称夫曰藁砧，又曰良人。",
     cell(w_birds_pair, gold_ring), "贺人娶妻，曰荣偕伉俪；留物与妻，曰归遗细君。"),
    (cell(red_door, bun_mist), "受室即是娶妻，纳宠谓人娶妾。",
     cell(sun, stars_east), "正妻谓之嫡，众妾谓之庶。"),
])

BANDS[40] = ("结发续弦", "卷二", "课", [
    (cell(ivory_comb, bun_mist), "称人妻曰尊夫人，称人妾曰如夫人。",
     cell(shears_hair, silk_reel), "结发系是初婚，续弦乃是再娶。"),
    (cell(incense_burner, lamp), "妇人重婚曰再醮，男子无偶曰鳏居。",
     cell(w_qin_se, debate_pair), "如鼓瑟琴，夫妻好合之谓；琴瑟不调，夫妇反目之词。"),
    (cell(sun_crow, tiger), "牝鸡司晨，比妇人之主事；河东狮吼，讥男子之畏妻。",
     cell(white_general, porridge_pot), "杀妻求将，吴起何其忍心；蒸梨出妻，曾子善全孝道。"),
])

BANDS[41] = ("画眉举案", "卷二", "课", [
    (cell(eyes_brows, bun_mist), "张敞为妻画眉，媚态可哂；董氏为夫封发，贞节堪夸。",
     cell(guest_bed, hoe_man), "冀郤缺夫妻，相敬如宾；陈仲子夫妇，灌园食力。"),
    (cell(porridge_pot, tea_wine), "不弃槽糠，宋弘回光武之语；举案齐眉，梁鸿配孟光之贤。",
     cell(silk_reel, drum), "苏蕙织回文，乐昌分破镜，是夫妇之生离；张瞻炊臼梦，庄子鼓盆歌，是夫妇之死别。"),
    (cell(dusty_pot, cart), "鲍宣之妻，提瓮出汲，雅得顺从之道；齐御之妻，窥御激夫，可称内助之贤。",
     cell(empty_ladle, moon_allnight), "可怪者买臣之妻，因贫求去，不思覆水难收；可丑者相如之妻，夤夜私奔，但识丝桐有意。"),
    (cell(book_window, hut_tower), "要知身修而后家齐，夫义自然妇顺。"),
])

from dui_paint import (brush, alley, long_robe, child_horns, hall_wind, sword_sabre, w_gold_jade,
                       curtain_pillow, tang_hall, bell, w_ink_paper, pine_bamboo, blossom, guest_bed, scroll, hut_fence, coins,
                       peach_branch, ice_floes, w_bamboo_chrys, padded_jacket, snow_door,
                       w_book_case_stove)

BANDS[42] = ("兰玉子侄", "卷二", "课", [
    (cell(long_robe, child_loose), "曰诸父，曰亚父，皆叔父之辈；曰犹子，曰比儿，俱侄儿之称。",
     cell(brush, horse), "阿大中郎，道韫雅称叔父；吾家龙文，杨昱比美侄儿。"),
    (cell(alley, horse), "乌衣诸郎君，江东称王谢之子弟；吾家千里驹，符坚羡苻朗为侄儿。",
     cell(pine_bamboo, blossom), "竹林叔侄之称，兰玉子侄之誉。"),
    (cell(child_horns, hall_wind), "存侄弃儿，悲伯道之无后；视叔犹父，羡公绰之居官。",
     cell(hut_tower, sword_sabre), "卢迈无儿，以侄而主身之后；张范遇贼，以子而代侄之生。"),
])

BANDS[43] = ("绛帐杏坛", "卷二", "课", [
    (cell(w_ink_paper, tang_hall), "马融设绛帐，前授生徒，后列女乐；孔子居杏坛，贤人七十，弟子三千。",
     cell(bell, porridge_pot), "称教馆曰设帐，又曰振铎；谦教馆曰糊口，又曰舌耕。"),
    (cell(guest_bed, scroll), "师曰西宾，师席曰函丈。",
     cell(hut_fence, coins), "学曰家塾，学俸曰束修。"),
    (cell(peach_branch, grass), "桃李在公门，称人弟子之多；苜蓿长阑干，奉师饮食之薄。",
     cell(ice_floes, w_bamboo_chrys), "冰生于水而寒于水，比学生过于先生；青出于蓝而胜于蓝，谓弟子优于师傅。"),
])

BANDS[44] = ("立雪程门", "卷二", "课", [
    (cell(w_wall_pass, padded_jacket), "未得及门，曰宫墙外望；称得秘授，曰衣钵真传。",
     cell(stele, book_window), "人称杨震为关西夫子，世称贺循为当世儒宗。"),
    (cell(w_ink_paper, snow_door), "负笈千里，苏章从师之殷；立雪程门，游、杨敬师之至。",
     cell(wind_sweep, rain_sky), "弟子称师之善教，曰如坐春风之中；学业感师之造成，曰仰沾时雨之化。"),
])

from dui_paint import (guest_bed, stream_curves, armor, w_books_wine, fish, w_grasses, boatman,
                       w_face_heart_friend, lips, star_north, mountain_layers, guan_robe,
                       pavilion_farewell, hemp_shoe, w_wine_pot_tea_stove)

BANDS[45] = ("金兰丽泽", "卷二", "课", [
    (cell(debate_pair, guest_bed), "取善辅仁，皆资朋友；往来交际，迭为主宾。",
     cell(blossom, stream_curves), "尔我同心，曰金兰；朋友相资，曰丽泽。"),
    (cell(hut_tower, scroll), "东家曰东主，师傅曰西宾。",
     cell(long_robe, armor), "父所交游，尊为父执；己所共事，谓之同袍。"),
    (cell(w_books_wine, tea_wine), "心志相孚为莫逆，老幼相交曰忘年。",
     cell(sword_sabre, child_horns), "刎颈交，相如与廉颇；总角好，孙策与周瑜。"),
])

BANDS[46] = ("芝兰鲍肆", "卷二", "课", [
    (cell(hen_pig, w_grasses), "胶漆相投，陈重之与雷义；鸡黍之约，元伯之与巨卿。",
     cell(blossom, fish), "与善人交，如入芝兰之室，久而不闻其香；与恶人交，如入鲍鱼之肆，久而不闻其臭。"),
    (cell(w_face_heart_friend, lips), "肝胆相照，斯为腹心之友；意气不孚，谓之口头之交。",
     cell(stars_east, ice_floes), "彼此不合，谓之参商；尔我相仇，如同冰炭。"),
    (cell(mountain_layers, stele), "民之失德，乾糇以愆；他山之石，可以攻玉。",
     cell(moon_west, w_cloud_rise), "落月屋梁，相思颜色；暮云春树，想望丰仪。"),
])

BANDS[47] = ("折梅寄春", "卷二", "课", [
    (cell(guan_robe, sword_sabre), "王阳在位，贡禹弹冠以待荐；杜伯非罪，左儒宁死不徇君。",
     cell(boatman, gate), "分首判袂，叙别之辞；拥彗扫门，迎迓之敬。"),
    (cell(peach_branch, willow), "陆凯折梅逢驿使，聊寄江南一枝春；王维折柳赠行人，遂唱阳关三叠曲。",
     cell(tea_wine, guest_bed), "频来无忌，乃云入慕之宾；不请自来，谓之不速之客。"),
    (cell(w_wine_pot_tea_stove, cart), "醴酒不设，楚王戊待士之意怠；投辖于井，汉陈遵留客之心诚。",
     cell(hemp_shoe, long_robe), "蔡邕倒屣以迎宾，周公握发而待士。"),
])

from dui_paint import (w_qin_sword, go_board, gold_ring, goose_letter, temple_gate,
                       hat_robe, coins, tea_wine, w_books_wine, green_window, red_door, ivory_comb, star_north, peacock, w_duck_goose)

BANDS[48] = ("下榻倾盖", "卷二", "课", [
    (cell(guest_bed, cart), "陈蕃器重徐稚，下榻相延；孔子道遇程生，倾盖而语。",
     cell(w_qin_sword, go_board), "伯牙绝弦失子期，更无知音之辈；管宁割席拒华歆，谓非同志之人。"),
    (cell(coins, long_robe), "分金多与，鲍叔独知管仲之贫；绨袍垂爱，须贾深怜范叔之窘。",
     cell(tea_wine, w_books_wine), "要知主宾联以情，须尽东南之美；朋友合以义，当展切偲之诚。"),
])

BANDS[49] = ("良缘由夙缔", "卷二", "课", [
    (cell(blossom, gold_ring), "良缘由夙缔，佳偶自天成。",
     cell(goose_letter, scroll), "蹇修与柯人，皆是煤妁之号；冰人与掌判，悉是传言之人。"),
    (cell(tea_wine, goose_letter), "礼须六礼之周，好合二姓之好。",
     cell(bun_mist, guan_robe), "女嫁曰于归，男婚曰完娶。"),
    (cell(coins, book_window), "婚姻论财，夷虏之道；同姓不婚，周礼则然。",
     cell(hat_robe, temple_gate), "女家受聘礼，谓之许缨；新妇谒祖先，谓之庙见。"),
])

BANDS[50] = ("雁币凤占", "卷二", "课", [
    (cell(goose_letter, hut_tower), "文定纳采，皆为行聘之名；女嫁男婚，谓了子平之愿。",
     cell(w_duck_goose, peacock), "聘仪曰雁币，卜妻曰凤占。"),
    (cell(stars_east, moon_allnight), "成婚之日曰星期，传命之人曰月老。",
     cell(coins, tea_wine), "下采即是纳币，合卺系是交杯。"),
    (cell(ivory_comb, scroll), "执巾栉，奉箕帚，皆女家自谦之词；娴姆训，习内则，皆男家称女之说。",
     cell(green_window, red_door), "绿窗是贫女之室，红楼是富女之居。"),
])

from dui_paint import (fading_flower, leaves_falling, palace, magpie_nest, w_stove_lamp,
                       armor, mountain_steep, stream_curves, silk_reel, hut_fence, mountain_layers,
                       peach_branch, blossom, w_four_books)

BANDS[51] = ("桃夭摽梅", "卷二", "课", [
    (cell(peach_branch, blossom), "桃夭谓婚姻之及时。",
     cell(blossom, leaves_falling), "摽梅谓婚期之已过。"),
    (cell(stream_curves, silk_reel), "御沟题叶，于祐始得宫娥；绣幕牵丝，元振幸获美女。",
     cell(hut_tower, gold_ring), "汉武与景帝论妇，欲将金屋贮娇；韦固与月老论婚，始知赤绳系足。"),
    (cell(hut_fence, palace), "朱陈一村而结好，秦晋两国以联姻。",
     cell(mountain_layers, green_window), "蓝田种玉，雍伯之缘；宝窗选婚，林甫之女。"),
    (cell(stars_east, peacock), "架鹊桥以渡河，牛女相会；射雀屏而中目，唐高得妻。",
     cell(red_door, scroll), "至若礼重亲迎，所以正人伦之始；诗首好逑，所以崇王化之原。"),
])

BANDS[52] = ("女中丈夫", "卷二", "课", [
    (cell(mountain_steep, stream_curves), "男子禀乾之刚，女子配坤之顺。",
     cell(bun_mist, armor), "贤后称女中尧舜，烈女称女中丈夫。"),
    (cell(blossom, silk_reel), "曰闺秀，曰淑媛，皆称贤女；曰阃范，曰懿德，并美佳人。",
     cell(w_stove_lamp, red_door), "妇主中馈，烹治饮食之名；女子归宁，回家省亲之谓。"),
    (cell(scroll, w_four_books), "何谓三从，从父从夫从子；何谓四德，妇德妇言妇工妇容。",
     cell(temple_gate, flame), "周家母仪，太王有周姜，王季有太妊，文王有太姒；三代亡国，夏桀以妹喜，商纣以妲己，周幽以褒姒。"),
])
BANDS[53] = ("柳絮才", "卷二", "课", [
    (cell(blossom, catkin), "兰蕙质，柳絮才，皆女人之美誉；冰雪心，柏舟操，悉孀妇之清声。",
     cell(peony_butterfly, w_wall_pass), "女貌娇娆，谓之尤物；妇容妖媚，实可倾城。"),
    (cell(lotus, willow_pond), "潘妃步朵朵莲花，小蛮腰纤纤杨柳。",
     cell(w_ice_moon, porridge_pot), "张丽华发光可鉴，吴绛仙秀色可餐。"),
    (cell(incense_burner, ice_floes), "丽娟气馥如兰，呵气结成香雾；太真泪红于血，滴时更结红冰。",
     cell(stone_chime, girl_swing), "孟光力大，石臼可擎；飞燕身轻，掌上可舞。"),
])

BANDS[54] = ("贞淫妍丑", "卷二", "课", [
    (merge2(shears_hair, armor), "至若缇萦上书而救父，卢氏冒刃而卫姑，此女之孝者；侃母截发以延宾，村媪杀鸡而谢客，此女之贤者；韩玖英恐贼秽而自投于秽，陈仲妻恐陨德而宁陨于崖，此女之烈者；"),
    (merge2(w_ink_paper, coins), "王凝妻被牵，断臂投地，曹令女誓志，引刀割鼻，此女之节者；曹大家续完汉帙，徐惠妃援笔成文，此女之才者；戴女之练裳竹笥，孟光之荆钗裙布，此女之贫者；柳氏秃妃之发，郭氏绝夫之嗣，此女之妒者；贾女偷韩寿之香，齐女致袄庙之毁，此女之淫者。"),
    (cell(mock_self, w_ice_moon), "东施效颦而可厌，无盐刻画以难堪，此女之丑者。",
     cell(w_square_rule, w_new_old), "自古贞淫各异，人生妍丑不齐。"),
    (cell(lamp, wine_house), "是故生菩萨，九子母，鸠盘荼，谓妇态之更变可畏；钱树子，一点红，无廉耻，谓青楼之妓女殊名。",
     cell(crowd_door, fan), "此固不列于人群，亦可附之以博笑。"),
])

BANDS[55] = ("冰清玉润", "卷二", "课", [
    (cell(red_door, cart), "帝女乃公侯主婚，故有公主之称；帝婿非正驾之车，乃是附马之职。",
     cell(scroll, jade_gui), "郡主县君，皆宗女之谓；仪宾国宾，皆宗婿之称。"),
    (cell(w_visit, tea_wine), "旧好曰通家，好亲曰懿戚。",
     cell(w_ice_moon, mountain_steep), "冰清玉润，丈人女婿同荣；泰水泰山，岳母岳父两号。"),
    (cell(guest_bed, w_horse_peng), "新婿曰娇客，贵婿曰乘龙。",
     cell(hut_fence, w_four_books), "赘婚曰馆甥，贤婚曰快婚。"),
])
BANDS[56] = ("东床半子", "卷二", "课", [
    (cell(guest_bed, scroll), "凡属东床，俱称半子。",
     cell(red_door, hut_tower), "女子号门楣，唐贵妃有光于父母；外甥称宅相，晋魏舒期报于母家。"),
    (cell(melon_fruit, grass), "共叙旧姻，曰原有瓜葛之亲；自谦劣戚，曰忝在霞莩之末。",
     cell(two_ducks, long_robe), "大乔小乔，皆姨夫之号；连襟连袂，亦姨夫之称。"),
    (merge2(grass, w_pine_cypress), "蒹葭依玉树，自谦借戚属之光；茑萝施乔松，自幸得依附之所。"),
])

BANDS[57] = ("弄璋弄瓦", "卷二", "课", [
    (cell(w_auspice, tortoise_shell), "不凡之子，必异其生；大德之人，必得其寿。",
     cell(sun_clear, moon_west), "称人生日，曰初度之辰；贺人逢旬，曰生申令旦。"),
    (cell(porridge_pot, coins), "三朝洗儿，曰汤饼之会；周岁试周，曰晬盘之期。",
     cell(bow, long_robe), "男生辰曰悬弧令旦，女生辰曰设帨佳辰。"),
    (cell(mountain_layers, empty_ladle), "贺人生子，曰嵩岳降神；自谦生女，曰缓急非益。",
     cell(jade_gui, earthworm_brick), "生子曰弄璋，生女曰弄瓦。"),
])

BANDS[58] = ("梦熊梦罴", "卷二", "课", [
    (cell(bear, w_two_insects), "梦熊梦罴，男子之兆；梦虺梦蛇，女子之祥。",
     cell(blossom, bell), "梦兰叶吉，郑文公妾生穆公之奇；英物称奇，温峤闻声知桓温之异。"),
    (cell(moss_step, egg_case), "姜嫄生稷，履大人之迹而有娠；简狄生契，吞玄鸟之卵而叶孕。",
     cell(jade_gui, swallow_pin), "鳞吐玉书，天生孔子之瑞；王燕投怀，梦孕张说之奇。"),
    (cell(moon_allnight, w_crane_turtle), "弗陵太子，怀胎十四月而始生；老子道君，在孕八十一年而始诞。",
     cell(tortoise_shell, dragon_pearl), "晚年得子，谓之老蚌生珠；暮岁登科，正是龙头属老。"),
])
BANDS[59] = ("南极星辉", "卷二", "课", [
    (cell(w_moon_stars, stars_east), "贺男寿曰南极星辉，贺女寿曰中天婺焕。",
     cell(w_pine_cypress, w_sunset_cloud), "松柏节操，美其寿元之耐久；桑榆晚景，自谦老景之无多。"),
    (cell(white_general, eyes_brows), "矍铄称人康健，聩眊自谦衰颓。",
     cell(w_snow_frost_hair, w_cane_zheng), "黄发儿齿，有寿之征；龙钟潦倒，年高之状。"),
    (cell(w_dipper_sun, water_clock), "日月逾迈，徒自伤悲；春秋几何，问人寿算。",
     cell(blossom, stele), "称少年曰春秋鼎盛，羡高年曰齿德俱尊。"),
])

BANDS[60] = ("齿德俱尊", "卷二", "课", [
    (merge2(w_dawn_dusk, water_clock), "行年五十，当知四十九年之非；在世百年，那有三万六千日之乐。"),
    (merge2(stele, w_crane_turtle), "百岁曰上寿，八十曰中寿，六十曰下寿；八十曰耋，九十曰耄，百岁曰期颐。"),
    (merge2(w_ink_paper, w_cane_zheng), "童子十岁就外傅，十三舞勺，成童舞系；老者六十杖于乡，七十杖于国，八十杖于朝。"),
    (merge2(grass_root, w_cane_zheng), "后生固为可畏，而高年尤是当尊。"),
])

BANDS[61] = ("重瞳骈胁", "卷二", "课", [
    (cell(face_side, lips), "百体皆血肉之躯，五官有贵贱之别。",
     cell(rainbow, face_side), "尧眉分八彩，舜目有重瞳。"),
    (cell(ear_three, arm_four), "耳有三漏，大禹之奇形；臂有四肘，成汤之异体。",
     cell(dragon, tiger), "文王龙颜而虎眉，汉高斗胸而隆准。"),
    (cell(head_hollow, chest_four), "孔圣之顶若芋，文王之胸四乳。",
     cell(armor, halberd_sun), "周公反握，作兴周之相；重耳骈胁，为霸晋之君。"),
])
BANDS[62] = ("怒发冲冠", "卷二", "课", [
    (cell(face_side, stele), "此皆古圣之英姿，不凡之贵品。",
     cell(ivory_comb, face_side), "至若发肤不可毁伤，曾子常以守身为大；待人须当量大，师德贵于唾面自干。"),
    (cell(flame, coins), "谗口中伤，金可铄而骨可销；虐政诛求，敲其肤而吸其髓。",
     cell(arm_four, face_side), "受人牵制曰掣肘，不知羞愧曰厚颜。"),
    (cell(lips, guest_bed), "好生议论，曰摇唇鼓舌；共话衷肠，曰促膝谈心。",
     cell(flag, flame), "怒发冲冠，蔺相如之英气勃勃；炙手可热，唐崔铉之贵势炎炎。"),
])

BANDS[63] = ("口蜜腹剑", "卷二", "课", [
    (cell(lips, armor), "貌虽瘦而天下肥，唐玄宗之自谓；口有蜜而腹有剑，李林甫之为人。",
     cell(armor, ivory_comb), "赵子龙一身都是胆，周灵王初生便有须。"),
    (cell(wine_house, chest_four), "来俊臣注醋于囚鼻，法外行凶；严子陵加足于帝腹，忘其尊贵。",
     cell(stele, arm_four), "久不屈兹膝，郭子仪尊居宰相；不为米折腰，陶渊明不拜吏胥。"),
    (cell(face_side, lotus), "断送老头皮，杨璞得妻送之诗；新剥鸡头肉，明皇爱贵妃之乳。",
     cell(grass_root, stream_curves), "纤指如春笋，媚眼若秋波。"),
])

BANDS[64] = ("玉楼银海", "卷二", "课", [
    (cell(chest_four, face_side), "肩曰玉楼，眼名银海；泪曰玉箸，顶曰珠庭。",
     cell(hoe_man, elephant), "歇担曰息肩，不服曰强项。"),
    (cell(ivory_comb, flame), "丁谓与人拂须，何其谄也；彭乐截肠决战，不亦勇乎。",
     cell(porridge_pot, straw_sandal), "剜肉医疮，权济目前之急；伤胸扪足，计安众士之心。"),
    (cell(ear_three, w_herb_bath), "汉张良蹑足附耳，东方朔洗髓伐毛。",
     cell(face_side, jade_gui), "尹维伦，契丹称为黑面大王；博尧俞，宋后称为金玉君子。"),
])
BANDS[65] = ("土木形骸", "卷二", "课", [
    (cell(mountain_layers, stone_chime), "土木形骸，不自妆饰；铁石心肠，秉性坚刚。",
     cell(eyes_brows, face_side), "叙会晤曰得挹芝眉，叙契阔曰久违颜范。"),
    (cell(lotus, straw_sandal), "请女客曰奉迓金莲，邀亲友曰敢攀玉趾。",
     cell(hoe_man, elephant), "侏儒谓人身矮，魁梧称人貌奇。"),
    (cell(w_four_books, grass), "龙章凤姿，廊庙之彦；獐头鼠目，草野之夫。",
     cell(face_side, stele), "恐惧过甚，曰畏首畏尾；感佩不忘，曰刻骨铭心。"),
])

BANDS[66] = ("獐头鼠目", "卷二", "课", [
    (cell(face_side, jade_gui), "貌丑曰不扬，貌美曰冠玉。",
     cell(straw_sandal, ear_three), "足跛曰蹒跚，耳聋曰重听。"),
    (cell(lips, w_ink_paper), "期期艾艾，口讷之称；喋喋便便，言多之状。",
     cell(w_square_rule, lips), "可嘉者小心翼翼，可鄙者大言不惭。"),
    (cell(willow_pond, hen_pig), "腰细曰柳腰，身小曰鸡肋。",
     cell(dog_sit, w_teeth_lips), "笑人齿缺，曰狗窦大开；讥人不决，曰鼠首偾事。"),
])

BANDS[67] = ("皮里春秋", "卷二", "课", [
    (cell(lips, w_four_books), "口中雌黄，言事而多改移；皮里春秋，胸中自有褒贬。",
     cell(w_teeth_lips, ice_floes), "唇亡齿寒，谓彼此之失依；足上首下，谓尊卑之颠倒。"),
    (cell(eyes_brows, chest_four), "所为得意，曰吐气扬眉；待人诚心，曰推心置腹。",
     cell(mountain_steep, incense_burner), "心荒曰灵台乱，醉倒曰玉山颓。"),
    (cell(moon_allnight, guest_bed), "睡曰黑甜，卧曰偃息。",
     cell(porridge_pot, arm_four), "口尚乳臭，谓世人年少无知；三折其肱，谓医士老成谙练。"),
])
BANDS[68] = ("西子捧心", "卷二", "课", [
    (cell(chest_four, eyes_brows), "西子捧心，愈见增妍；丑妇效颦，弄巧反拙。",
     cell(eyes_brows, face_side), "慧眼始知道骨，肉眼不识贤人。"),
    (cell(arm_four, lips), "婢膝奴颜，谄容可厌；胁肩谄笑，媚态难堪。",
     cell(porridge_pot, w_teeth_lips), "忠臣披肝，为君之药；妇人长舌，为厉之阶。"),
    (cell(jade_gui, face_side), "事遂心曰如愿，事可愧曰汗颜。",
     cell(lips, melon_fruit), "人多言，曰饶舌，物堪食，曰可口。"),
])

BANDS[69] = ("泽及枯骨", "卷二", "课", [
    (cell(stele, incense_burner), "泽及枯骨，西伯之深仁；灼艾分痛，宋祖之友爱。",
     cell(ivory_comb, w_teeth_lips), "唐太宗为臣疗病，亲剪其须；颜杲卿骂贼不辍，贼断其舌。"),
    (cell(w_square_rule, tortoise_shell), "不较横逆，曰置之度外；洞悉虏情，曰已入掌中。",
     cell(eyes_brows, face_side), "马良有白眉，独出乎众；阮籍作青眼，厚待乎人。"),
    (cell(jade_gui, halberd_sun), "咬牙封雍齿，计安众将之心；含泪斩丁公，法正叛臣之罪。",
     cell(cart, melon_fruit), "掷果盈车，潘安仁美姿可爱；投石满载，张孟阳丑态堪憎。"),
])

BANDS[70] = ("行尸走肉", "卷二", "课", [
    (cell(ivory_comb, egg_case), "事之可怪，妇人生须；事所骇闻，男人诞子。",
     cell(flame, lips), "求物济用，谓燃眉之急；悔事无成，曰噬脐何及。"),
    (cell(mountain_layers, porridge_pot), "情不相关，如秦越人之视肥瘠；事当探本，如善医者只论精神。",
     cell(empty_ladle, stele), "无功食禄，谓之尸位素餐；谫劣无能，谓之行尸走肉。"),
    (cell(w_cane_zheng, w_pine_cypress), "老当益壮，宁知白首之心；穷且益坚，不坠青云之志。",
     cell(lamp, stele), "一息尚存，此志不容少懈；十手所指，此心安可自欺。"),
])
BANDS[71] = ("冠称元服", "卷二", "课", [
    (cell(guan_robe, long_robe), "冠称元服，衣曰身章。",
     cell(hat, hemp_shoe), "曰弁曰冔曰冕，皆冠之号；曰履曰舄曰屣，悉鞋之名。"),
    (cell(long_robe, coins), "上公命服有九锡，士人初冠有三加。",
     cell(guan_robe, long_robe), "簪缨缙绅，仕宦之称；章甫缝掖，儒者之服。"),
    (cell(short_robe, w_four_books), "布衣即白丁之谓，青衿乃生员之称。",
     cell(ice_floes, long_robe), "葛屦履霜，诮俭啬之过甚；绿衣黄里，讥贵贱之失伦。"),
])

BANDS[72] = ("锦衣夜行", "卷二", "课", [
    (cell(long_robe, short_robe), "上服曰衣，下服曰裳；衣前曰襟，衣后曰裾。",
     cell(hemp_shoe, long_robe), "敝衣曰褴褛，美服曰华裾。"),
    (cell(w_child_hat_angler_coat, long_robe), "襁褓乃小儿之衣，弁髦亦小儿之饰。",
     cell(short_robe, guan_robe), "左衽是夷狄之服，短后是武夫之衣；尊卑失序，如冠履倒置；富贵不归，如锦衣夜行。"),
    (cell(long_robe, coins), "狐裘三十年，俭称晏子；锦幛四十里，富羡石崇。",
     cell(straw_sandal, swallow_pin), "孟尝君珠履三千客，牛僧孺金钗十二行。"),
])

BANDS[73] = ("三河领袖", "卷二", "课", [
    (cell(short_robe, loom_cut), "千金之裘，非一狐之腋；绮罗之辈，非养蚕之人。",
     cell(guest_bed, hemp_shoe), "贵着重裀叠褥，贫者裋褐不完。"),
    (cell(hemp_shoe, guest_bed), "卜子夏甚贫，鹑衣百结；公孙弘甚俭，布被十年。",
     cell(guan_robe, long_robe), "南州冠冕，德操称庞统之迈众；三河领袖，崔浩羡裴骏之超群。"),
    (cell(long_robe, short_robe), "虞舜制衣裳，所以命有德；昭侯藏敝裤，所以待有功。",
     cell(w_herb_bath, short_robe), "唐文宗袖经三浣，晋文公衣不重裘。"),
])
BANDS[74] = ("服之不衷", "卷二", "课", [
    (cell(hemp_shoe, long_robe), "衣履不敝，不肯更为，世称尧帝；衣不经新，何由得故，妇劝桓冲。",
     cell(swallow_pin, chest_four), "王氏之眉贴花钿，被韦固之剑所刺；贵妃之乳服诃子，为禄山之爪所伤。"),
    (cell(guest_bed, grass), "姜氏翕和，兄弟每宵同大被；三章未遇，夫妻寒夜卧牛衣。",
     cell(long_robe, mountain_layers), "绶带轻裘，羊叔子乃斯文主将；葛巾野服，陶渊明真陆地神仙。"),
    (merge2(short_robe, w_four_books), "服之不衷，身之灾也；缊袍不耻，志独超欤。",),
])

BANDS[75] = ("出言有章", "卷三", "课", [
    (cell(w_four_books, lips), "大学首重夫明新，小于莫先于应对。",
     cell(face_side, w_four_books), "其容固宜有度，出言尤贵有章。"),
    (cell(w_square_rule, chest_four), "智欲圆而行欲方，胆欲大而心欲小。",
     cell(hut_tower, stele), "阁下足下，并称人之辞；不佞鲰生，皆自谦之语。"),
    (cell(lips, face_side), "恕罪曰原宥，惶恐曰主臣。",
     cell(swallow_pin, coins), "大春元、大殿选、大会状，举人之称不一；大秋元、大经元、大三元，士人之誉多殊。"),
])

BANDS[76] = ("云程发轫", "卷三", "课", [
    (cell(stele, w_four_books), "大掾史，推美吏员；大柱石，尊称乡宦。",
     cell(cart, guan_robe), "贺入学曰云程发轫，贺新冠曰元服加荣。"),
    (cell(flag, cart), "贺人荣归，谓之锦旋；作商得财，谓之稇载。",
     cell(grass, gold_ring), "谦送礼曰献芹，不受馈曰反璧。"),
    (cell(coins, grass), "谢人厚礼曰厚贶，自谦利薄曰菲仪。",
     cell(incense_burner, coins), "送行之礼，谓之赆仪；拜见之赀，名曰贽敬。"),
])
BANDS[77] = ("祖饯洗尘", "卷三", "课", [
    (cell(incense_burner, stele), "贺寿仪曰祝敬，吊死礼曰奠仪。",
     cell(wine_house, cart), "请人远归曰洗尘，携酒送行曰祖饯。"),
    (cell(flag, lips), "犒仆夫，谓之旌使；演戏文，谓之俳优。",
     cell(scroll, lips), "谢人寄书，曰辱承华翰；谢人致问，曰多蒙寄声。"),
    (cell(gold_ring, coins), "望人寄信，曰早赐玉音；谢人许物，曰已蒙金诺。",
     cell(scroll, w_ink_paper), "具名帖，曰投刺；发书函，曰开缄。"),
])

BANDS[78] = ("一日三秋", "卷三", "课", [
    (cell(stele, w_four_books), "思暮久曰极切瞻韩，想望殷曰久怀慕蔺。",
     cell(swallow_pin, gold_ring), "相识未真，曰半面之识；不期而会，曰邂逅之缘。"),
    (cell(gold_ring, mountain_layers), "登龙门，得参名士；瞻山斗，仰望高贤。",
     cell(moon_allnight, water_clock), "一日三秋，言思慕之甚切；渴尘万斛，言想望之久殷。"),
    (cell(moss_step, grass), "暌违教命，乃云鄙吝复萌；来往无凭，则曰萍踪靡定。",
     cell(lips, cart), "虞舜慕唐尧，见尧于羹，见尧于墙；门人学孔圣，孔步亦步，孔趋亦趋。"),
])

BANDS[79] = ("耳提面命", "卷三", "课", [
    (cell(face_side, lips), "曾经会晤，曰向获承颜接辞；谢人指教，曰深蒙耳提面命。",
     cell(mountain_layers, stream_curves), "求人涵容，曰望包荒；求人吹嘘，曰望汲引。"),
    (cell(w_ink_paper, stele), "求人荐引，曰幸为先容；求人改文，曰望赐郢斫。",
     cell(cart, straw_sandal), "借重鼎言，是托人言事；望移玉趾，是浼人亲行。"),
    (cell(flag, cart), "多蒙推毂，谢人引荐之辞；望作领袖，托人倡首之说。",
     cell(stone_chime, moon_allnight), "言辞不爽，谓之金石语；乡党公论，谓之月旦评。"),
])

from dui_paint import (teeth, lips, profile, fan, sleep_scholar, thorn_weed, gorge_water, coins, empty_ladle, go_board, bamboo, grass, eyes_brows,
                       flag, crowd_door, empty_ladle, w_four_books, bamboo_book, sun_clear,
                       ice_floes, gold_ring, guest_bed, hall_wind, stele, stream_curves, cart)

BANDS[80] = ("逢人说项斯", "卷三", "课", [
    (cell(stele, lips), "逢人说项斯，表扬善行；名下无虚士，果是贤人。",
     cell(coins, go_board), "党恶为非，曰朋奸；尽财赌博，曰孤注。"),
    (cell(empty_ladle, bamboo_book), "徒了事，曰但求塞责。",
     cell(eyes_brows, thorn_weed), "戒明察，曰不可苛求。"),
    (cell(face_side, flag), "方命是逆人之言，执拗是执己之性。",
     cell(eyes_brows, crowd_door), "曰觊觎，曰睥睨，总是私心之窥望；曰倥偬，曰旁午，皆言人事之纷纭。"),
])

BANDS[81] = ("吹毛求疵", "卷三", "课", [
    (cell(eyes_brows, stele), "小过必察，谓之吹毛求疵；乘患相攻，谓之落井下石。",
     cell(gorge_water, empty_ladle), "欲心难厌如溪壑，财物易尽若漏卮。"),
    (cell(grass, lips), "望开茅塞，是求人之教导；多蒙药石，是谢人之箴规。",
     cell(w_four_books, bamboo_book), "芳规芳躅，皆善行之可慕；格言至言，悉嘉言之可听。"),
    (cell(lips, sun_clear), "无言曰缄默，息怒曰霁威。",
     cell(stream_curves, cart), "包拯寡色笑，人比其笑为黄河清；商鞅最凶残，常见论囚而渭水赤。"),
])

BANDS[82] = ("结草衔环", "卷三", "课", [
    (cell(lips, face_side), "仇深曰切齿，人笑曰解颐。",
     cell(face_side, profile), "人微笑曰莞尔，掩口笑曰胡卢。"),
    (cell(sleep_scholar, crowd_door), "大笑曰绝倒，众笑曰哄堂。",
     cell(guest_bed, hall_wind), "留位待贤，谓之虚左；官僚共署，谓之同寅。"),
    (cell(stele, ice_floes), "人失信曰爽约，又曰食言；人忘誓曰寒盟，又曰反汗。",
     cell(gold_ring, grass), "铭心镂骨，感德难忘；结草衔环，知恩必报。"),
])

from dui_paint import (flame, fish, w_convex_concave, lips, moss_step, bamboo_book, wine_house, crane, goose_flock, dust_pot, thorn_hairpin, w_jade_cinnabar, gate, w_face_heart_friend, incense_burner, hoe_man, willow,
                       jade_bi, hut_tower, geese_pass, pair_walk, loom_cut, patched_child,
                       straw_sandal, dragon_pearl, halberd_sun, w_cane_zheng, axe_robe,
                       high_tower, alley, palace, moon_water, armor)

BANDS[83] = ("解衣抱火", "卷三", "课", [
    (cell(flame, fish), "自惹其灾，谓之解衣抱火；幸离其害，真如脱网就渊。",
     cell(w_convex_concave, ice_floes), "两不相入，谓之枘凿；两不相投，谓之冰炭。"),
    (cell(lips, moss_step), "彼此不合曰龃龉，欲进不前曰趦趄。",
     cell(grass, coins), "落落不合之词，区区自谦之语。"),
    (cell(bamboo_book, wine_house), "竣者作事已毕之谓，醵者敛财饮食之名。",
     cell(jade_bi, hut_tower), "赞襄其事，谓之玉成；分裂难完，谓之瓦解。"),
])

BANDS[84] = ("问道于盲", "卷三", "课", [
    (cell(cart, goose_flock), "事有低昂曰轩轾，力相上下曰颉颃。",
     cell(armor, pair_walk), "凭空起事曰作俑，仍踵前弊曰效尤。"),
    (cell(loom_cut, dust_pot), "手口共作曰拮据，不暇修容曰鞅掌。",
     cell(straw_sandal, moss_step), "手足并行曰匍匐，俯首而思曰低徊。"),
    (cell(w_jade_cinnabar, halberd_sun), "明珠投暗，大屈才能；入室操戈，自相鱼肉。",
     cell(w_cane_zheng, jade_bi), "求教于愚人，是问道于盲；枉道以干主，是衒玉求售。"),
])

BANDS[85] = ("班门弄斧", "卷三", "课", [
    (cell(w_four_books, lips), "智谋之士，所见略同；仁人之言，其利甚溥。",
     cell(gate, high_tower), "班门弄斧，不知分量；岑楼齐末，不识高卑。"),
    (cell(thorn_weed, w_face_heart_friend), "势延莫遏，谓之滋蔓难图；包藏祸心，谓之人心叵测。",
     cell(alley, palace), "作舍道旁，议论多而难成；一国三公，权柄分而不一。"),
    (cell(incense_burner, empty_ladle), "事有奇缘，曰三生有幸；事皆拂意，曰一事无成。",
     cell(hoe_man, willow), "酒色是耽，如以双斧伐孤树；力量不胜，如以寸胶澄黄河。"),
])

from dui_paint import (flag, qin, tea_wine, w_four_books, path_flowers, gate, dragon_pearl,
                       w_convex_concave, leaves_falling, ding, hut_fence, flame, hut_tower,
                       bamboo, horse, pine, brush, pillow_dream, sword_sabre, palace,
                       armor, jade_bi, w_gold_jade, long_robe, willow, hen_pig, sheep, porridge_pot)

BANDS[86] = ("兼听则明", "卷三", "课", [
    (cell(ear_three, crowd_door), "兼听则明，偏听则暗，此魏征之对太宗；众怒难犯，专欲难成，此子产之讽子孔。",
     cell(qin, thorn_weed), "欲逞所长，谓之心烦技痒；绝无情欲，谓之槁木死灰。"),
    (cell(tea_wine, w_four_books), "座上有江南，语言须谨；往来无白丁，交接皆贤。",
     cell(path_flowers, face_side), "将近好处，曰渐入佳境；无端倨傲，曰旁若无人。"),
    (cell(gate, coins), "借事宽役曰告假，将钱嘱托曰夤缘。",
     cell(w_gold_jade, cart), "事有大利，曰奇货可居；事宜鉴前，曰覆车当戒。"),
])
BANDS[87] = ("破釜沉舟", "卷三", "课", [
    (cell(long_robe, w_convex_concave), "外彼为此曰左袒；处事两可曰摸棱。",
     cell(leaves_falling, porridge_pot), "敌甚易摧，曰发蒙振落；志在必胜，曰破釜沉舟。"),
    (cell(hut_fence, flame), "曲突徙薪无恩泽，不念豫防之力大；焦头烂额为上客，徒知救急之功宏。",
     cell(hut_tower, thorn_weed), "贼人曰梁上君子，强梗曰化外顽民。"),
    (cell(bamboo, hen_pig), "木屑竹头，皆为有用之物；牛溲马渤，可备药石之资。",
     cell(w_four_books, pine), "五经扫地，祝钦明自亵斯文；一木撑天，晋王敦未可擅动。"),
])

BANDS[88] = ("季布一诺", "卷三", "课", [
    (cell(brush, pillow_dream), "题凤题午，讥友讥亲之隐词；破麦破梨，见夫见子之奇梦。",
     cell(ding, coins), "毛遂片言九鼎，人重其言；季布一诺千金，人服其信。"),
    (cell(armor, jade_bi), "岳飞背涅精忠报国，杨震惟以清白传家。",
     cell(sheep, sword_sabre), "下强上弱，曰尾大不掉；上权下夺，曰太阿倒持。"),
    (cell(palace, w_four_books), "当今之世，不但君择臣，臣亦择君；受命之主，不独创业难，守成亦不易。",
     cell(stele, chest_four), "生平所为皆可对人言，司马光之自信；运用之妙惟存乎一心，岳武穆之论兵。"),
])

from dui_paint import (bow, powder_rouge, tube_sky, seal_ribbon, boat_wave, mountain_steep, go_board, w_cross_hands, high_tower, w_visit)

BANDS[89] = ("不修边幅", "卷三", "课", [
    (cell(long_robe, mountain_steep), "不修边幅，谓人不饰仪容；不立崖岸，谓人天性和乐。",
     cell(grass, thorn_weed), "蕞尔幺麽，言其甚小；卤莽灭裂，言其不精。"),
    (cell(bamboo_book, moss_step), "误处皆缘不学，强作乃成自然。",
     cell(moss_step, w_visit), "求事速成曰躐等，过于礼貌曰足恭。"),
    (cell(face_side, high_tower), "假忠厚者谓之乡愿，出人群者谓之巨擘。",
     cell(boat_wave, go_board), "孟浪由于轻浮，精详出于暇豫。"),
])

BANDS[90] = ("流芳百世", "卷三", "课", [
    (cell(incense_burner, thorn_weed), "为善则流芳百世，为恶则遗臭万年。",
     cell(grass, coins), "过多曰稔恶，罪满曰贯盈。"),
    (cell(powder_rouge, hut_tower), "尝见冶容诲淫，须知慢藏诲盗。",
     cell(tube_sky, water_clock), "管中窥豹，所见不多；坐井观天，知识不广。"),
    (cell(sword_sabre, palace), "无势可乘，英雄无用武之地；有道则见，君子有展采之恩。",
     cell(straw_sandal, ding), "求名利达，曰捷足先得；慰士迟滞，曰大器晚成。"),
])

BANDS[91] = ("徒读父书", "卷三", "课", [
    (cell(bamboo_book, stele), "不知通变，曰徒读父书；自作聪明，曰徒执己见。",
     cell(face_side, lips), "浅见曰肤见，俗言曰俚言。"),
    (cell(high_tower, moon_west), "识时务者为俊杰，昧先几者非明哲。",
     cell(brush, w_four_books), "村夫不识一丁，愚者岂无一得。"),
    (cell(thorn_weed, flag), "拔去一丁，谓除一害；又生一秦，是增一仇。",
     cell(ear_three, crowd_door), "戒轻言，曰恐属垣有耳；戒轻敌，曰无谓秦无人。"),
])




from dui_paint import (crowd_door, army_camp, mountain_layers, jia, moon_west, child_horns, kick_ball,
                       lips, thunder_cloud, loom_cut, moon_water, grass_root, wine_house,
                       porridge_pot, ivory_chopsticks, flame, leaves_falling, palace, armor,
                       pillow_dream, w_birds_pair, w_ox, coins, sheep, grass, stele,
                       stream_curves)

BANDS[92] = ("助桀为虐", "卷三", "课", [
    (cell(army_camp, mountain_layers), "同恶相帮，谓之助桀为虐；贪心无厌，谓之得陇望蜀。",
     cell(jia, moon_west), "当知器满则倾，须知物极必反。"),
    (cell(child_horns, kick_ball), "喜嬉戏名为好弄，好笑谑谓之诙谐。",
     cell(lips, thunder_cloud), "谗口交加，市中可信有虎；众奸鼓衅，聚蚊可以成雷。"),
    (cell(loom_cut, moon_water), "萋菲成锦，谓谮人之酿祸；含沙射影，言鬼蜮之害人。",
     cell(grass_root, wine_house), "针砭所以治病；鸩毒必至杀人。"),
])

BANDS[93] = ("笑里藏刀", "卷三", "课", [
    (cell(face_side, sword_sabre), "李义府阴柔害物，人谓之笑里藏刀；李林甫奸诡谄人，世谓之口蜜腹剑。",
     cell(porridge_pot, ivory_chopsticks), "代人作事，曰代庖；与人设谋，曰借箸。"),
    (cell(flame, leaves_falling), "见事极真，曰明若观火；对敌易胜，曰势若摧枯。",
     cell(palace, armor), "汉武内多欲而外施仁义，廉颇先国难而后私仇。"),
    (cell(pillow_dream, w_birds_pair), "卧榻之侧，岂容他人鼾睡，宋太祖之语；一统之世，真是胡越一家，唐太宗之时。",
     cell(palace, w_ox), "至若景泰以吕易嬴，是嬴亡于庄襄之手：弱晋以牛易马，是马灭于怀愍之时。"),
])

BANDS[94] = ("中宗点筹", "卷三", "课", [
    (cell(ivory_chopsticks, coins), "中宗亲为点筹于韦后，秽播千秋；明皇赐洗儿钱于贵妃，臭遗万代。",
     cell(w_birds_pair, crowd_door), "非类相从，不如鹑鹊；父子同牝，谓之聚麀。"),
    (cell(palace, grass), "以下淫上谓之烝，野合奸伦谓之乱。",
     cell(stele, stream_curves), "从来淑慝殊途，惟在后人法戒；欺世情浊异品，全赖吾辈激扬。"),
])

from dui_paint import (w_feast_fairy, tea_wine, jia, w_wine_pot_tea_stove, wine_house,
                       w_bamboo_leaf_cup, w_sorghum_melon, w_stove_lamp, w_chrys_wine,
                       olive_grape, w_drunk_chess, dust_pot, w_books_wine, fish_jump,
                       hut_fence, porridge_pot, flame, melon_fruit, lips, crowd_door,
                       straw_sandal, grass_root, drum, incense_burner)

BANDS[95] = ("甘脆肥脓", "卷三", "课·饮食", [
    (cell(w_feast_fairy, w_sorghum_melon), "甘脆肥脓，命曰腐肠之药；羹藜含糗，难语太牢之滋。",
     cell(tea_wine, w_sorghum_melon), "御食曰珍馐，白米曰玉粒。"),
    (cell(jia, w_wine_pot_tea_stove), "好酒曰青州从事，次酒曰平原督邮。",
     cell(wine_house, w_bamboo_leaf_cup), "鲁酒茅柴，皆为薄酒；龙团雀舌，尽是香茗。"),
    (cell(w_stove_lamp, w_sorghum_melon), "待人礼衰，曰醴酒不设；款客甚薄，曰脱粟相留。",
     cell(w_chrys_wine, olive_grape), "竹叶青，状元红，俱为美酒；葡萄绿，珍珠红，悉是香醪。"),
])

BANDS[96] = ("五斗解酲", "卷三", "课·饮食", [
    (cell(w_drunk_chess, tea_wine), "五斗解酲，刘伶独溺于酒；两腋生风，卢仝偏嗜乎茶。",
     cell(w_bamboo_leaf_cup, w_sorghum_melon), "茶曰酪奴，又曰瑞草；米曰白粲，又曰长腰。"),
    (cell(jia, dust_pot), "太羹玄酒，亦可荐馨；尘饭涂羹，焉能充饿。",
     cell(w_wine_pot_tea_stove, w_stove_lamp), "酒系杜康所造，腐乃淮南所为。"),
    (cell(fish_jump, hut_fence), "僧谓鱼曰水梭花，僧谓鸡曰穿篱菜。",
     cell(fish_jump, porridge_pot), "临渊羡鱼，不如退而结网；扬汤止沸，不如去火抽薪。"),
])

BANDS[97] = ("羔酒自劳", "卷三", "课·饮食", [
    (cell(w_sorghum_melon, melon_fruit), "羔酒自劳，田家之乐；含哺鼓腹，盛世之风。",
     cell(porridge_pot, lips), "人贪食曰徒餔餟，食不敬曰嗟来食。"),
    (cell(w_feast_fairy, face_side), "多食不厌，谓之饕餮之徒；见食垂涎，谓有欲炙之色。",
     cell(crowd_door, incense_burner), "未获同食，曰向隅；谢人赐食，曰饱德。"),
    (cell(straw_sandal, melon_fruit), "安步可以当车，晚食可以当肉。",
     cell(grass_root, porridge_pot), "饮食贫难，曰半菽不饱；厚恩图报，曰每饭不忘。"),
])

from dui_paint import (ice_floes, hall_wind, library_pavilion, w_gold_jade, scroll, pine,
                       grass_root, moon_west, army_camp, hut_fence, bamboo, gate, stele)

BANDS[98] = ("兵厨之扰", "卷三", "课·饮食", [
    (cell(w_feast_fairy, grass_root), "谢扰人曰兵厨之扰，谦待薄曰草具之陈。",
     cell(porridge_pot, w_gold_jade), "白饭青刍，待仆马之厚；炊金爨玉，谢款客之隆。"),
    (cell(moon_west, ice_floes), "家贫待客，但知抹月披风；冬月邀宾，乃曰敲冰煮茗。",
     cell(w_wine_pot_tea_stove, olive_grape), "君侧元臣，若作酒醴之麴蘖；朝中冢宰，若作和羹之盐梅。"),
    (cell(crowd_door, porridge_pot), "宰肉甚均，陈平见重于父老；戛羹示尽，邱嫂心厌乎汉高。",
     cell(w_drunk_chess, army_camp), "毕卓为吏部而盗酒，逸兴太豪；越王爱士卒而投醪，战气百倍。"),
])

BANDS[99] = ("惩羹吹齑", "卷三", "课·饮食", [
    (cell(porridge_pot, w_books_wine), "惩羹吹齑，谓人惩前警后；酒囊饭袋，谓人少学多餐。",
     cell(stream_curves, pillow_dream), "隐逸之士，漱石枕流；沉湎之夫，藉糟枕麴。"),
    (cell(w_feast_fairy, grass_root), "昏庸桀纣，胡为酒池肉林；苦学仲淹，惟有断齑画粥。",),
])

BANDS[100] = ("洪荒之世", "卷三", "课·宫室", [
    (cell(hut_fence, palace), "洪荒之世，野处穴居；有巢以后，上栋下宇。",
     cell(bamboo, pine), "竹苞松茂，谓制度之得宜；鸟革翚飞，谓创造之尽善。"),
    (cell(palace, gate), "朝廷曰紫宸，禁门曰青琐。",
     cell(scroll, hall_wind), "宰相职掌丝纶，内居黄阁；百官具陈章疏，敷奏丹墀。"),
    (cell(library_pavilion, stele), "木天署，学士所居，紫薇省，中书所莅。",
     cell(w_gold_jade, gate), "金马玉堂，翰林院宇；柏台乌府，御史衙门。"),
])

from dui_paint import (army_camp, w_sorghum_melon, w_feast_fairy, flame, moon_west, ice_floes,
                       jia, w_books_wine, mountain_steep, pillow_dream, grass_root,
                       pine_bamboo, deep_pavilion, gate, stele, library_pavilion, pagoda,
                       w_history_brush, tower)

BANDS[98] = ("兵厨之扰", "卷三", "课·饮食", [
    (cell(army_camp, porridge_pot), "谢扰人曰兵厨之扰，谦待薄曰草具之陈。",
     cell(w_sorghum_melon, w_feast_fairy), "白饭青刍，待仆马之厚；炊金爨玉，谢款客之隆。"),
    (cell(ice_floes, tea_wine), "家贫待客，但知抹月披风；冬月邀宾，乃曰敲冰煮茗。",
     cell(w_wine_pot_tea_stove, jia), "君侧元臣，若作酒醴之麴蘖；朝中冢宰，若作和羹之盐梅。"),
    (cell(w_feast_fairy, coins), "宰肉甚均，陈平见重于父老；戛羹示尽，邱嫂心厌乎汉高。",
     cell(w_books_wine, wine_house), "毕卓为吏部而盗酒，逸兴太豪；越王爱士卒而投醪，战气百倍。"),
])

BANDS[99] = ("惩羹吹齑", "卷三", "课·饮食", [
    (cell(porridge_pot, grass_root), "惩羹吹齑，谓人惩前警后；酒囊饭袋，谓人少学多餐。",
     cell(mountain_steep, pillow_dream), "隐逸之士，漱石枕流；沉湎之夫，藉糟枕麴。"),
    (cell(w_feast_fairy, porridge_pot), "昏庸桀纣，胡为酒池肉林；苦学仲淹，惟有断齑画粥。"),
])

BANDS[100] = ("洪荒之世", "卷三", "课·宫室", [
    (cell(mountain_steep, palace), "洪荒之世，野处穴居；有巢以后，上栋下宇。",
     cell(pine_bamboo, deep_pavilion), "竹苞松茂，谓制度之得宜；鸟革翚飞，谓创造之尽善。"),
    (cell(palace, gate), "朝廷曰紫宸，禁门曰青琐。",
     cell(w_history_brush, tower), "宰相职掌丝纶，内居黄阁；百官具陈章疏，敷奏丹墀。"),
    (cell(library_pavilion, deep_pavilion), "木天署，学士所居，紫薇省，中书所莅。",
     cell(pagoda, stele), "金马玉堂，翰林院宇；柏台乌府，御史衙门。"),
])

from dui_paint import (w_birds_pair, tower, peach_branch, qin, hut_fence, incense_burner, deep_pavilion, brush,
                       moon_tower, hut_tower, blossom, horse_mount, swallow_pin, red_door,
                       guest_bed, pavilion_farewell, book_window, hall_wind, library_pavilion,
                       mountain_steep, w_wall_pass, petals)

BANDS[101] = ("布政司", "卷三", "课·宫室", [
    (cell(stele, gate), "布政司，称为藩府，按察司，系是臬司。",
     cell(peach_branch, qin), "潘岳种桃于满县，人称花县；子贱鸣琴以治邑，故曰琴堂。"),
    (cell(gate, hut_fence), "潭府是仕宦之家，衙门乃隐逸之宅。",
     cell(incense_burner, hut_tower), "贺人有喜，曰门阑蔼瑞；谢人过访，曰蓬荜生辉。"),
    (cell(deep_pavilion, blossom), "美奂美仑，礼称屋宇之高华；肯构肯堂，书言父子之同志。",
     cell(brush, palace), "土木方兴，曰经始；创造已毕，曰落成。"),
])

BANDS[102] = ("楼高摘星", "卷三", "课·宫室", [
    (cell(tower, hut_tower), "楼高可以摘星，屋小仅堪容膝。",
     cell(blossom, horse_mount), "寇莱公庭除之外，只可栽花；李文靖厅事之前，仅容旋马。"),
    (cell(w_birds_pair, hut_fence), "恭贺屋成，曰燕贺；自谦屋小，曰蜗庐。",
     cell(gate, red_door), "民家名曰闾阎，贵族称为阀阅。"),
    (cell(red_door, hut_tower), "朱门乃富豪之第，白屋是布衣之家。",
     cell(guest_bed, pavilion_farewell), "客舍曰逆旅，馆驿曰邮亭。"),
])

BANDS[103] = ("芸窗", "卷三", "课·宫室", [
    (cell(book_window, gate), "书室曰芸窗，朝廷曰魏阙。",
     cell(library_pavilion, hall_wind), "成均辟雍，皆国学之号；黉宫胶序，乃乡学之称。"),
    (cell(hut_tower, red_door), "笑人善忘，曰徙宅忘妻；讥人不谨，曰开门揖盗。",
     cell(mountain_steep, coins), "何楼所市，皆滥恶之物；垄断独登，讥专利之人。"),
    (cell(hut_fence, gate), "荜门圭窦，系贫士之居；瓮牖绳枢，皆窭人之室。",
     cell(gate, w_wall_pass), "宋寇准真是北门锁钥，檀道济不愧万里长城。"),
])

from dui_paint import (w_board_brush, w_chant, w_cane_zheng, qin, deep_pavilion, boatman)
from dui_paint import (inkstone, scroll, brush_rack, fish_boat, boat_wave, w_courier_boat,
                       fan, flute, qin_se, sword_sabre, cart, jade_bi, w_wine_pot_tea_stove, armor, bow,
                       fish, curtain_pillow, w_cap_staff_water, w_bamboo_leaf_cup)

BANDS[104] = ("管城中书", "卷三", "课·器用", [
    (cell(person, w_board_brush), "一人之所需，百工斯为备。",
     cell(brush, scroll), "但用则各适其用，而名则每异其名。"),
    (cell(brush, inkstone), "管城子、中书君，悉为笔号；石虚中、即墨侯，皆为砚称。",
     cell(inkstone, scroll), "墨为松使者，纸号楮先生。"),
    (cell(scroll, inkstone), "纸曰剡藤，又曰玉版；墨曰陈玄，又曰龙脐。",
     cell(brush, w_chant), "共笔砚，同富之谓；付衣钵，传道之称。"),
])

BANDS[105] = ("干将便面", "卷三", "课·器用", [
    (cell(inkstone, sword_sabre), "笃志业儒，曰磨穿铁砚；弃文就武，曰安用毛锥。",
     cell(sword, fan), "剑有干将镆鎁之名，扇有仁风便面之号。"),
    (cell(fan, flute), "何谓箑，亦扇之名；何谓籁，有声之谓。",
     cell(boatman, boat_wave), "小舟名蚱蜢，巨舰曰艨艟。"),
    (cell(cart, jade_bi), "金根是皇后之车，菱花乃妇人之镜。",
     cell(w_wine_pot_tea_stove, flute), "银凿落原是酒器，玉参差乃是箫名。"),
])

BANDS[106] = ("刻舟胶柱", "卷三", "课·器用", [
    (cell(fish_boat, qin), "刻舟求剑，固而不通；胶柱鼓瑟，拘而不化。",
     cell(w_bamboo_leaf_cup, deep_pavilion), "斗筲言其器小，梁栋谓是大材。"),
    (cell(sword, bow), "铅刀无一割之利，强弓有六石之名。",
     cell(w_cane_zheng, fish), "杖以鸠名，因鸠喉之不噎；钥同鱼样，取鱼目之常醒。"),
    (cell(armor, w_wine_pot_tea_stove), "兜鍪系是头盔，叵罗乃为酒器。",
     cell(sword_sabre, curtain_pillow), "短剑名匕首，毡毯曰氍毹。"),
])

from dui_paint import (paixiao, bridge, w_nets, nuan_xi, flag, w_drum_soldiers, hoe_man,
                       w_child_hat_angler_coat, w_stove_lamp, water_clock, jade_gui, lamp)

BANDS[107] = ("宝鸭烛奴", "卷三", "课·器用", [
    (cell(qin, bow), "琴名绿绮焦桐，弓号乌号繁弱。",
     cell(incense_burner, lamp), "香炉曰宝鸭，烛台曰烛奴。"),
    (cell(incense_burner, boat_wave), "龙涎鸡舌，悉是香茗；鹢首鸭头，别为船号。",
     cell(jade_bi, lamp), "寿光客，是妆台无尘之镜；长明公，是梵堂不灭之灯。"),
    (cell(hoe_man, w_child_hat_angler_coat), "桔槔是田家之水车，袯襫是农夫之雨具。",
     cell(porridge_pot, paixiao), "乌金，炭之美誉；忘归，矢之别名。"),
])

BANDS[108] = ("刁斗画图", "卷三", "课·器用", [
    (cell(w_drum_soldiers, scroll), "夜可击，朝可炊，军中刁斗；云汉热，北风寒，刘褒画图。",
     cell(w_cane_zheng, w_nets), "勉人发愤，曰猛着祖鞭；求人宥罪，曰幸开汤网。"),
    (cell(flag, bow), "拔帜立帜，韩信之计甚奇；楚弓楚得，楚王所见未大。",
     cell(qin, nuan_xi), "董安于性缓，常佩弦以自急；西门豹性急，常佩韦以自宽。"),
    (cell(porridge_pot, sword_sabre), "汉孟敏尝堕甑不顾，知其无益；宋太祖谓犯法有剑，正欲立成。",
     cell(fan, w_chant), "王衍清谈，常持麈尾；横渠讲易，每拥皋比。"),
])

BANDS[109] = ("燃犀方镜", "卷三", "课·器用", [
    (cell(bridge, jade_gui), "尾生抱桥而死，固执不通；楚妃守符而亡，贞信可录。",
     cell(lamp, jade_bi), "温桥昔燃犀，照见水族之鬼怪；秦政有方镜，照见世人之邪心。"),
    (cell(cart, coins), "车载斗量之人，不可胜数；南金东箭之品，实是堪奇。",
     cell(scroll, sword_sabre), "传檄可定，极言敌之易破；迎刃而解，甚言事之易为。"),
    (cell(jade_bi, scroll), "以铜为鉴，可整衣冠；以古为鉴，可知兴替。"),
])

from dui_paint import (dragon_pearl, flame, butterfly, thorn_hairpin, earthworm_brick, seal_ribbon, silk_reel, cricket, rolled_sleeve, bird)

BANDS[110] = ("孔方家兄", "卷三", "课·珍宝", [
    (cell(mountain_layers, cloud), "山川之精英，每泄为至宝；乾坤之瑞气，恒结为奇珍。",
     cell(w_sorghum_melon, flame), "故玉足以庇嘉谷，明珠可以御火灾。"),
    (cell(fish, dragon_pearl), "鱼目岂可混珠，碔砆焉能乱玉。",
     cell(stream_curves, coins), "黄金生于丽水，白银出自朱提。"),
    (cell(coins, lambda d, b: coins(d, b, small=False)), "曰孔方，曰家兄，仅为钱号；曰青蚨，曰鹅眼，亦是钱名。",
     cell(dragon_pearl, jade_gui), "可贵者明月夜光之珠，可珍者璠玙琬琰之玉。"),
])

BANDS[111] = ("照乘连城", "卷三", "课·珍宝", [
    (cell(stele, jade_gui), "宋人以燕石为玉，什袭缇巾之中；楚王以璞玉为石，两刖卞和之足。",
     cell(dragon_pearl, cart), "惠王之珠，光能照乘；和氏之壁，价重连城。"),
    (cell(dragon_pearl, scroll), "鲛人泣泪成珠，宋人削玉为楮。",
     cell(jade_bi, nuan_xi), "贤乃国家之宝，儒为席上之珍。"),
    (cell(jade_gui, jade_bi), "王者聘贤，束帛加壁；真儒抱道，怀瑾握瑜。",
     cell(mountain_layers, fish_boat), "雍伯多缘，种玉于蓝田而得美妇；太公奇遇，钓璜于渭水而遇文王。"),
])

BANDS[112] = ("抛砖引玉", "卷三", "课·珍宝", [
    (cell(dragon_pearl, rolled_sleeve), "剖腹藏珠，爱财而不爱命；缠头作锦，助舞而更助娇。",
     cell(dragon_pearl, jade_bi), "孟尝廉洁，克俾合浦还珠；相如忠勇，能使秦廷归璧。"),
    (cell(thorn_hairpin, bird), "玉钗作燕飞，汉宫之异事；金钱成蝶舞，唐库之奇传。",
     cell(coins, incense_burner), "广钱固可以通神，营利乃为鬼所笑。"),
    (cell(earthworm_brick, jade_bi), "以小致大，谓之抛砖引玉；不知所贵，谓之买椟还珠。",
     cell(jade_bi, flame), "贤否罹害，如玉石俱焚；贪得无厌，虽辎珠必算。"),
])

BANDS[113] = ("铜臭阿堵", "卷三", "课·珍宝", [
    (cell(coins, long_robe), "崔烈以钱买官，人皆恶其铜臭；秦嫂不敢视叔，自言畏其多金。",
     cell(rain, coins), "熊衮父亡，天乃雨钱助葬；仲儒家窘，天乃雨金济贫。"),
    (cell(coins, silk_reel), "汉杨震畏四知而辞金，唐太宗因惩贪而赐绢。",
     cell(scroll, coins), "晋鲁褒作钱神论，尝以钱为孔方兄；王夷甫口不言钱，乃谓钱为阿堵物。"),
    (cell(guest_bed, coins), "然而床头金尽，壮士无颜；囊内钱空，阮郎羞涩。",
     cell(jade_bi, coins), "但匹夫不可怀壁，人生孰不爱财。"),
])

BANDS[114] = ("贯朽粟陈", "卷三", "课·贫富", [
    (cell(water_clock, cloud), "命之修短有数，人之富贵在天。",
     cell(hut_fence, long_robe), "惟君子安贫，达人知命。"),
    (cell(coins, w_sorghum_melon), "贯朽粟陈，称羡财多之谓；紫标黄榜，封记钱库之名。",
     cell(coins, hut_tower), "贪爱钱物，谓之钱愚；好置由宅，谓之地癖。"),
    (cell(coins, long_robe), "守钱虏，讥蓄财而不散；落魄夫，谓失业之无依。",
     cell(hut_fence, mountain_layers), "贫者地无立锥，富者田连阡陌。"),
])

BANDS[115] = ("悬磬儋石", "卷三", "课·贫富", [
    (cell(stone_chime, empty_ladle), "室如悬磬，言其甚窘；家无儋石，谓其极贫。",
     cell(empty_ladle, stele), "无米曰在陈，守死曰待毙。"),
    (cell(coins, water_clock), "富足曰殷实，命蹇曰数奇。",
     cell(fish, empty_ladle), "甦涸鲋，乃济人之急；呼庚癸，是乞人之粮。"),
    (cell(hut_fence, flame), "家徒壁立，司马相如之贫；扊扅为炊，秦百里奚之苦。",
     cell(patched_child, flame), "鹄形菜色，皆穷民饥饿之形；炊骨爨骸，谓军中乏粮之惨。"),
])

BANDS[116] = ("剜肉医疮", "卷三", "课·贫富", [
    (cell(patched_child, coins), "饿死留君臣之义，伯夷叔齐；资财敌王公之富，陶朱倚顿。",
     cell(wine_house, coins), "石崇杀妓以侑酒，恃富行凶；何曾一食费万钱，奢侈过甚。"),
    (cell(silk_reel, w_sorghum_melon), "二月卖新丝，五月粜新谷，真是剜肉医疮；三年耕而有一年之食，九年耕而有三年之食，庶几遇荒有备。",
     cell(w_grasses, w_sorghum_melon), "贫士之肠习黎苋，富人之口厌膏梁。"),
    (cell(flame, porridge_pot), "石崇以蜡代薪，王恺以饴沃釜。",
     cell(porridge_pot, patched_child), "范丹土灶生蛙，破甑生尘；曾子捉襟见肘，纳履决踵，贫不胜言；韦庄数米而饮，称薪而爨，俭有可鄙。"),
    (cell(w_chant, scroll), "总之饱德之士，不愿膏梁；闻誉之施，奚图文绣。"),
])

BANDS[117] = ("膏肓无恙", "卷三", "课·疾病死丧", [
    (cell(sun_clear, stele), "福寿康宁，固人之所同欲；死亡疾病，亦人所不能无。",
     cell(w_chant, jade_bi), "惟智者能调，达人自玉。"),
    (cell(guest_bed, w_herb_bath), "问人病曰贵体违和，自谓疾曰偶沾微恙。",
     cell(cloud, incense_burner), "罹病者，甚为造化小儿所苦；患病者，岂是实沈台骀为灾。"),
    (cell(curtain_pillow, sun_clear), "病不可为，曰膏肓；平安无事，曰无恙。",
     cell(w_grasses, fish), "采薪之忧，谦言抱病；河鱼之患，系是腹疾。"),
])

BANDS[118] = ("属纩易篑", "卷三", "课·疾病死丧", [
    (cell(w_herb_bath, guest_bed), "可以勿药，喜其病安；厥疾勿瘳，言其病笃。",
     cell(bird, jade_bi), "疟不病君子，病君子正为疟耳；卜所以决疑，既不疑复何卜哉？谢安梦鸡而疾不起，因太岁之在酉；楚王吞蛭而疾乃痊，因厚德之及人。"),
    (cell(curtain_pillow, stele), "将属纩，将易篑，皆言人之将死；作古人，登鬼箓，皆言人之已亡。",
     cell(stele, scroll), "亲死则丁忧，居丧则读礼。"),
    (cell(guest_bed, stele), "在床谓之尸，在棺谓之柩。",
     cell(scroll, incense_burner), "报孝书曰讣，慰孝子曰唁。"),
])

BANDS[119] = ("寿终正寝", "卷三", "课·疾病死丧", [
    (cell(long_robe, hut_tower), "往吊曰匍匐，庐墓曰倚庐。",
     cell(nuan_xi, w_chant), "寝苫枕块，哀父母之在土；节哀顺变，劝孝子之惜身。"),
    (cell(guest_bed, curtain_pillow), "男子死曰寿终正寝，女人死曰寿终内寝。",
     cell(scroll, stele), "天子死曰崩，诸侯死曰薨，大夫死曰卒，士人死曰不禄，庶人死曰死，童子死曰殇。"),
    (cell(stele, scroll), "自谦父死曰孤子，母死曰哀子，父母俱死曰孤哀子；自言父死曰失怙，母死曰失恃，父母俱死曰失怙恃。",
     cell(long_robe, stele), "父死何谓考，考者成也，已成事业也；母死何谓妣，妣者媲也，克媲父美也。"),
])

BANDS[120] = ("斩衰齐衰", "卷三", "课·疾病死丧", [
    (cell(patched_child, stele), "百日内曰泣血，百日外曰稽颡。",
     cell(incense_burner, stele), "期年曰小祥，两期曰大祥。"),
    (cell(long_robe, scroll), "不缉曰斩衰，缉之曰齐衰，论丧之有轻重；九月为大功，五月为小功，言服之有等伦。",
     cell(silk_reel, incense_burner), "三月之服曰缌麻，三年将满曰禫礼。"),
    (cell(w_cane_zheng, long_robe), "孙承祖服，嫡孙杖期；长子已死，嫡孙承重。",
     cell(incense_burner, w_cane_zheng), "死者之器曰明器，待以神明之道；孝子之杖曰哀杖，为扶哀痛之躯。"),
])

from dui_paint import bamboo_rail

BANDS[121] = ("翁仲铭旌", "卷三", "课·疾病死丧", [
    (cell(bamboo_rail, w_cane_zheng), "父之节在外，故杖取乎竹；母之节在内，故杖取乎桐。",
     cell(coins, jade_bi), "以财物助丧家，谓之赙；以车马助丧家，谓之赗；以衣殓死者之身，谓之禭；以玉实死者之口，谓之琀。"),
    (cell(long_robe, cart), "送丧曰执绋，出柩曰驾輀。",
     cell(stele, w_grasses), "吉地曰牛眠地，筑坟曰马鬣封。"),
    (cell(stele, flag), "墓前石人，原名翁仲；柩前功布，今日铭旌。",
     cell(long_robe, scroll), "挽歌始于田横，墓志创于傅奕。"),
])

BANDS[122] = ("木本水源", "卷三", "课·疾病死丧", [
    (cell(stele, hut_tower), "生坟曰寿藏，死墓曰佳城。",
     cell(stele, cloud), "坟曰夜台，圹曰窀穸。"),
    (cell(jade_bi, w_grasses), "已葬曰瘗玉，致祭曰束刍。",
     cell(incense_burner, w_grasses), "春祭曰禴，夏祭曰禘，秋祭曰尝，冬祭曰烝。"),
    (cell(w_bamboo_leaf_cup, scroll), "饮杯棬而抱痛，母之口泽如存；读父书以增伤，父之手泽未泯。",
     cell(patched_child, stele), "子羔悲亲而泣血，子夏哭子而丧明。"),
])

BANDS[123] = ("慎终追远", "卷三", "课·疾病死丧", [
    (cell(scroll, w_grasses), "王裒哀父之死，门人因废蓼莪诗；王修哭母之亡，邻里遂停桑柘社。",
     cell(w_grasses, w_sorghum_melon), "树欲静而风不息，子欲养而亲不在，皋鱼增感；与其椎牛而祭墓，不如鸡豚之逮存，曾子兴思。"),
    (cell(stele, incense_burner), "故为人子者，当思木本水源，须重慎终追远。"),
])

BANDS[124] = ("才储八斗", "卷四", "课·文事", [
    (cell(scroll, cart), "多才之士，才储八斗；博学之德，学富五车。",
     cell(scroll, bamboo_book), "三坟五典，乃三皇五帝之书；八索九丘，是八泽九州之志。"),
    (cell(scroll, bamboo_book), "书经载上古唐虞三代之事，故曰尚书；易经乃姬周文王周公所系，故曰周易。",
     cell(scroll, long_robe), "二戴曾删礼记，故曰戴礼；二毛曾注诗经，故曰毛诗。"),
    (cell(bird, scroll), "孔子作春秋，因获麟而绝笔，故曰麟经。",
     cell(scroll, sword_sabre), "荣于华衮，乃春秋一字之褒；严于斧铖，乃春秋一字之贬。"),
])

BANDS[125] = ("七步奇才", "卷四", "课·文事", [
    (cell(scroll, bird), "缣缃黄卷，总谓经书；雁帛鸾笺，通称简札。",
     cell(scroll, inkstone), "锦心绣口，李太白之文章；铁画银钩，王羲之之字法。"),
    (cell(scroll, cart), "雕虫小技，自谦文学之卑；倚马可待，羡人作文之速。",
     cell(long_robe, stele), "称人近来进德，曰士别三日，当刮目相看；羡人学业精通，曰面璧九年，始有此神悟。"),
    (cell(hut_tower, long_robe), "五凤楼手，称文字之精奇；七步奇才，羡天才之敏捷。",
     cell(w_chant, scroll), "誉才高，曰今之班马；羡诗工，曰压倒元白。"),
])

BANDS[126] = ("青钱万选", "卷四", "课·文事", [
    (cell(scroll, w_wine_pot_tea_stove), "汉晁错多智，景帝号为智囊；高仁裕多诗，时人谓之诗窖。",
     cell(long_robe, w_chant), "骚客即是诗人，誉髦乃称美士。"),
    (cell(scroll, inkstone), "自古诗称李杜，至今字仰钟王。",
     cell(cloud, coins), "白雪阳春，是难和难赓之韵；青钱万选，乃屡试屡中之文。"),
    (cell(cloud, qin), "惊神泣鬼，皆言词赋之雄豪；遏云绕梁，原是歌音之嘹喨。",
     cell(scroll, w_chant), "涉猎不精，是多学之弊；吚唔呫哔，皆读书之声。"),
])

BANDS[127] = ("文不加点", "卷四", "课·文事", [
    (cell(bamboo_book, scroll), "连篇累牍，总说多文；寸楮尺素，通称简札。",
     cell(w_board_brush, coins), "以物求文，谓之润笔之资；因文得钱，乃曰稽古之力。"),
    (cell(silk_reel, scroll), "文章全美，曰文不加点；文章奇异，曰机杼一家。",
     cell(scroll, bamboo_rail), "应试无文，谓之曳白；书成绣梓，谓之杀青。"),
    (cell(silk_reel, scroll), "袜线之才，自谦才短；记问之学，自愧学肤。",
     cell(long_robe, cart), "裁诗曰推敲，旷学曰作辍。"),
])

BANDS[128] = ("染翰操觚", "卷四", "课·文事", [
    (cell(cloud, hut_tower), "文章浮薄，何殊月露风云；典籍储藏，皆在兰台石室。",
     cell(flame, scroll), "秦始皇无道，焚书坑儒；唐太宗好文，开科取士。"),
    (cell(silk_reel, scroll), "花样不同，乃谓文章之异；燎草塞责，不求辞语之精。",
     cell(long_robe, scroll), "邪说曰异端，又曰左道；读书曰肄业，又曰藏修。"),
    (cell(inkstone, scroll), "作文曰染翰操觚，从师曰执经问难。",
     cell(scroll, hut_tower), "求作文，曰乞挥如椽笔；羡高文，曰才是大方家。"),
])

BANDS[129] = ("洛阳纸贵", "卷四", "课·文事", [
    (cell(scroll, jade_bi), "竞尚佳章，曰洛阳纸贵；不嫌问难，曰明镜不疲。",
     cell(bamboo_book, scroll), "称人书架曰邺架，称人嗜学曰书淫。"),
    (cell(patched_child, scroll), "白居易生七月，便识之无二字；唐李贺才七岁，作高轩过一篇。",
     cell(scroll, stele), "开卷有益，宋太宗之要语；不学无术，汉霍光之为人。"),
    (cell(flame, scroll), "汉刘向校书于天禄，太乙燃藜；赵匡胤代位于后周，陶谷出诏。",
     cell(inkstone, bird), "江淹梦笔生花，文思大进；扬雄梦吐白凤，词赋愈奇。"),
])

BANDS[130] = ("泰山北斗", "卷四", "课·文事", [
    (cell(w_chant, scroll), "李守素通姓氏之学，敬宗名为人物志；虞世南晰古今之理，太宗号为行秘书。",
     cell(scroll, w_grasses), "茹古含今，皆言学博；咀英嚼华，总曰文新。"),
    (cell(hut_tower, jade_bi), "文望尊隆，韩退之若泰山北斗；涵养纯粹，程明道如良玉精金。",
     cell(jade_bi, cloud), "李白才离，咳唾随风生珠玉；孙绰词丽，诗赋掷地作金声。"),
])

BANDS[131] = ("独占鳌头", "卷四", "课·科第", [
    (cell(w_grasses, hut_tower), "士人入学曰游泮，又曰采芹；士人登科曰释褐，又曰得隽。",
     cell(scroll, bamboo_book), "宾兴即大比之年，贤书乃试录之号。"),
    (cell(bird, w_chant), "鹿鸣宴，款文榜之贤；鹰扬宴，待武科之士。",
     cell(long_robe, w_grasses), "文章入式，有朱衣以点头；经术既明，取青紫如拾芥。"),
    (cell(cloud, hut_tower), "其家初中，谓之破天荒；士人超拔，谓之出头地。",
     cell(fish, scroll), "中状元，曰独占鳌头；中解元，曰名魁虎榜。"),
])

BANDS[132] = ("雁塔题名", "卷四", "课·科第", [
    (cell(w_chant, scroll), "琼林赐宴，宋太宗之伊始；临轩问策，宋神宗之开端。",
     cell(long_robe, w_chant), "同榜之人，皆是同年；取中之官，谓之座主。"),
    (cell(fish, bird), "应试见遗，谓之龙门点额；进士及第，谓之雁塔题名。",
     cell(bird, scroll), "贺登科，曰荣膺鹗荐；入贡院，曰鏖战棘闱。"),
    (cell(scroll, w_grasses), "金殿唱名曰传胪，乡会放榜曰撤棘。",
     cell(cloud, silk_reel), "攀仙桂，步青云，皆言荣发；孙山外，红勒帛，总是无名。"),
])

BANDS[133] = ("英雄入彀", "卷四", "课·科第", [
    (cell(bow, w_grasses), "英雄入吾彀，唐太宗喜得佳士；桃李属春官，刘禹锡贺得门生。",
     cell(w_grasses, long_robe), "薪，采也，槱，积也，美文王作人之诗，故考士谓之薪槱之典；汇，类也，征，进也，是连类同进之象，故进贤谓之汇征之途。"),
    (cell(long_robe, hut_tower), "赚了英雄，慰人下第；傍人门户，怜士无依。"),
    (cell(flame, stele), "虽然有志者事竟成，伫看荣华之日；成丹者火候到，何惜烹炼之功。"),
])

BANDS[134] = ("结绳记事", "卷四", "课·制作", [
    (cell(silk_reel, scroll), "上古结绳记事，苍颉制字代绳。",
     cell(dragon, scroll), "龙马负图，伏羲因画八卦；洛龟呈瑞，大禹因列九畴。"),
    (cell(sun_clear, scroll), "历日是神农所为，甲子乃大桡所作。",
     cell(paixiao, scroll), "算数作于隶首，律吕造自伶伦。"),
    (cell(armor, cart), "甲胄舟车，系轩辕之创始；权量衡度，亦轩辕之立规。",
     cell(w_nets, bamboo_book), "伏羲氏造网罟，教佃渔以赡民用；唐太宗造册籍，编里甲以税田粮。"),
])

BANDS[135] = ("钻木取火", "卷四", "课·制作", [
    (cell(hoe_man, qin), "兴贸易，制耒耜，皆由炎帝；造琴瑟，教嫁娶，乃是伏羲。",
     cell(long_robe, silk_reel), "冠冕衣裳，至黄帝而始备；桑麻蚕绩，自元妃而始兴。"),
    (cell(w_grasses, w_sorghum_melon), "神农尝百草，医药有方；后稷播百谷，粒食攸赖。",
     cell(flame, hut_tower), "燧人氏钻木取火，烹饪初兴；有巢氏构木为巢，宫室始创。"),
    (cell(incense_burner, bell), "夏禹欲通神祗，因铸镛钟于郊庙；汉明尊崇佛教，始立寺观于中朝。",
     cell(cart, jade_bi), "周公作指南车，罗盘是其遗制；钱乐作浑天仪，历家始有所宗。"),
])

BANDS[136] = ("万里长城", "卷四", "课·制作", [
    (cell(hut_tower, armor), "育王得疾，因造无量宝塔；秦政防胡，特筑万里长城。",
     cell(long_robe, w_chant), "叔孙通制立朝仪，魏曹丕秩序官品。"),
    (cell(qin, scroll), "周公独制礼乐，萧何造立律条。",
     cell(w_board_brush, scroll), "尧帝作围棋，以教丹朱；武王作象棋，以象战斗。"),
    (cell(scroll, w_chant), "文章取士，兴于赵宋；应制以诗，起于李唐。",
     cell(w_chant, bamboo_book), "梨园子弟，乃唐明皇作始；资治通鉴，乃司马光所编。"),
    (cell(inkstone, bamboo_book), "笔乃蒙恬所造，纸乃蔡伦所为。",
     cell(long_robe, scroll), "凡今人之利用，皆古圣之前民。"),
])

BANDS[137] = ("岐轩之术", "卷四", "课·技艺", [
    (cell(w_herb_bath, hut_tower), "医士业岐轩之术，称曰国手；地师习青乌之书，号曰堪舆。",
     cell(w_herb_bath, scroll), "卢医扁鹊，古之名医；郑虔崔白，古之名画。"),
    (cell(scroll, dragon), "晋郭璞得青囊经，故善卜筮地理；孙思邈得龙宫方，能医虎口龙鳞。",
     cell(w_chant, scroll), "善卜者，是君平詹尹之流；善相者，即唐举子卿之亚。"),
    (cell(sun_clear, silk_reel), "推命之士即星士，绘图之士曰丹青。",
     cell(jade_bi, w_board_brush), "大风鉴，相士之称；大工师，木匠之誉。"),
])

BANDS[138] = ("公输木鸢", "卷四", "课·技艺", [
    (cell(cart, long_robe), "若王良，若造父，皆善御之人；东方朔，淳于髡，系滑稽之辈。",
     cell(cloud, scroll), "称善卜卦者，曰今之鬼谷；称善记怪者，曰古之董狐。"),
    (cell(sun_clear, bamboo_book), "称诹日之人曰太史，称书算之人曰掌文。",
     cell(coins, bow), "掷骰者，喝雉呼卢；善射者，穿杨贯虱。"),
    (cell(w_board_brush, scroll), "樗蒱之戏，乃云双陆；橘中之乐，是说围棋。",
     cell(long_robe, cart), "陈平作傀儡，解汉高白登之围；孔明造木牛，辅刘备运粮之计。"),
    (cell(bird, dragon), "公输子削木鸢，飞天至三日而不下；张僧繇画壁龙，点睛则雷电而飞腾。",
     cell(long_robe, scroll), "然奇技似无益于人，而百艺则有济于用。"),
])

BANDS[139] = ("桁杨雨润", "卷四", "课·讼狱", [
    (cell(long_robe, jade_bi), "世人惟不平则鸣，圣人以无讼为贵。",
     cell(stele, sun_clear), "上有恤刑之主，桁杨雨润；下无冤枉之民，肺石风清。"),
    (cell(hut_tower, w_grasses), "虽囹圄便是福堂，而画地亦可为狱。",
     cell(patched_child, cloud), "与人搆讼，曰鼠牙雀角之争；罪人诉冤，有抢地吁天之惨。"),
    (cell(dragon, w_grasses), "狴犴猛犬而能守，故狱门画狴犴之形；棘木外刺而里直，故听讼在棘木之下。",
     cell(stele, scroll), "乡亭之系有岸，朝廷之系有狱，谁敢作奸犯科；死者不可复生，刑者不可复续，上当原情定罪。"),
])

BANDS[140] = ("请公入瓮", "卷四", "课·讼狱", [
    (cell(hut_tower, stele), "囹圄是周狱，羑里是商牢。",
     cell(silk_reel, scroll), "桎梏之设，乃拘罪人之具；缧绁之中，岂无贤者之冤。"),
    (cell(bird, fish), "两争不放，谓之鹬蚌相持；无辜牵连，谓之池鱼受害。",
     cell(porridge_pot, cart), "请公入瓮，周兴自作其孽；下车泣罪，夏禹深痛其民。"),
    (cell(scroll, w_grasses), "好讼曰健讼，挂告曰株连。",
     cell(w_chant, stele), "为人息讼，谓之释纷；被人栽冤，谓之嫁祸。"),
])

BANDS[141] = ("三尺三木", "卷四", "课·讼狱", [
    (cell(stele, armor), "徒配曰城旦，遣戍是问军。",
     cell(bamboo_book, w_cane_zheng), "三尺乃朝廷之法，三木是罪人之刑。"),
    (cell(scroll, flame), "古之五刑，墨劓剕宫大辟；今之律例，笞杖死罪徒流。",
     cell(long_robe, stele), "上古时削木为吏，今日之淳风安在；唐太宗纵囚归狱，古人之诚信可嘉。"),
    (cell(w_grasses, jade_bi), "花落讼庭间，草生囹圄静，歌何易治民之间；吏从冰上立，人在镜中行，颂卢奂折狱之清。",
     cell(w_herb_bath, w_sorghum_melon), "可见治乱之药石，刑罚为重；兴平之梁肉，德教为先。"),
])

BANDS[142] = ("鹫岭祗园", "卷四", "课·释道鬼神", [
    (cell(lotus, scroll), "如来释迦，即是牟尼，原系成佛之祖；老聃李耳，即是道君，乃是道教之宗。",
     cell(hut_tower, w_sorghum_melon), "鹫岭祗园，皆属佛国；交梨火枣，尽是仙丹。"),
    (cell(long_robe, incense_burner), "沙门称释，始于晋道安；中国有佛，始于汉明帝。",
     cell(long_robe, cloud), "篯铿即是彭祖，八百高年；许逊原宰旌阳，一家超举。"),
    (cell(cloud, hut_tower), "波罗犹云彼岸，紫府即是仙宫。",
     cell(hut_tower, bell), "曰上方，曰梵刹，总是佛场；曰真宇，曰蕊珠，皆称仙境。"),
])

BANDS[143] = ("伊蒲馔", "卷四", "课·释道鬼神", [
    (quad(porridge_pot, lotus, w_sorghum_melon, incense_burner), "伊蒲馔可以斋僧，青精饭亦堪供佛。",
     quad(hut_tower, bell, lambda dr,bx: beast(dr,bx,(196,176,146)), w_sorghum_melon), "香积厨僧家所备，仙麟脯仙子所餐。"),
    (quad(lotus, porridge_pot, w_sorghum_melon, w_ant_bees), "佛图澄显神通，咒莲生钵；葛仙翁作戏术，吐饭成蜂。",
     quad(stream_curves, hemp_shoe, tea_wine, flame), "达摩一苇渡江，栾巴噀酒灭火。"),
    (quad(stream_curves, cloud, melon_fruit, jade_bi), "吴猛画江成路，麻姑掷米成珠。",
     quad(cloud, bell, talisman, cloud), "飞锡挂锡，谓僧人之行止；导引胎息，谓道士之修持。"),
])

BANDS[144] = ("和南稽首", "卷四", "课·释道鬼神", [
    (cell(w_scholar_monk, long_robe), "和尚拜礼曰和南，道士拜礼曰稽首。",
     cell(pagoda, talisman), "曰圆寂，曰荼毗，皆言和尚之死；曰羽化，曰尸解，悉言道士之亡。"),
    (cell(w_chant, talisman), "女道曰巫，男道曰觋，自古攸分；男僧曰僧，女僧曰尼，从来有别。",
     cell(long_robe, lotus), "羽客黄冠，皆称道士；上人比丘，并美僧人。"),
    (cell(w_chant, coins), "檀越檀那，僧家称施主；烧丹炼汞，道士学神仙。",
     cell(cloud, long_robe), "和尚自谦，谓之空桑子；道士诵经，谓之步虚声。"),
])

BANDS[145] = ("龙象庄严", "卷四", "课·释道鬼神", [
    (quad(lotus, jade_bi, dragon, elephant), "菩者普也，萨者济也，尊称神祗，故有菩萨之誉。",
     quad(dragon, elephant, lotus, jade_bi), "水行龙力大，陆行象力大，负荷佛法，故有龙象之称。"),
    (quad(sun_clear, dust_pot, inkstone, talisman), "儒家谓之世，释家谓之劫，道家谓之尘，俱谓俗缘之未脱；儒家曰精一，释家曰三昧，道家曰贞一，总言奥义之无穷。",
     quad(hemp_shoe, cloud, straw_sandal, lambda dr,bx: goose(dr,bx,0.5,0.55)), "达摩死后，手携只履西归；王乔朝君，舄化双凫下降。"),
    (quad(w_grasses, cloud, lotus, lamp), "辟谷绝粒，神仙能服气炼形；不灭不生，释氏惟明心见性。",
     quad(mountain_layers, blossom, tiger, dragon), "梁高僧谈经入妙，可使岩石点头，天花坠地；张虚靖炼丹既成，能令龙虎并伏，鸡犬俱升。"),
])

BANDS[146] = ("载鬼一车", "卷四", "课·释道鬼神", [
    (cell(melon_fruit, gourd_world), "藏世界于一粟，佛法何其大；贮乾坤于一壶，道法何其玄。",
     cell(cart, cloud), "妄诞之言，载鬼一车；高明之家，鬼瞰其室。"),
    (cell(scroll, hut_tower), "无鬼论，作于晋之阮瞻；搜神记，撰于晋之干宝。",
     cell(stele, talisman), "颜子渊，卜子商，死为地下修文郎；韩擒虎，寇莱公，死为阴司阎罗王。"),
    (cell(w_grasses, cloud), "至若土谷之神曰社稷，干旱之鬼曰旱魃。",
     cell(lambda d,b: beast(d,b,(168,160,144)), horn_belt), "魑魅魍魉，山川之祟；神荼郁垒，啖鬼之神。"),
    (cell(cloud, cloud), "仕途偃蹇，鬼神为之揶揄；心地光明，吉神自为之呵护。",),
])

BANDS[147] = ("毛虫之长", "卷四", "课·鸟兽", [
    (cell(lambda d,b: beast(d,b,(196,176,146),horn=(30,40)), tiger), "麟为毛虫之长，虎乃兽中之王。",
     cell(phoenix, tortoise_shell), "麟凤龟龙，谓之四灵；犬豕与鸡，谓之三物。"),
    (cell(horse, horse_mount), "騄駬骅骝，良马之号；太牢大武，乃牛之称。",
     cell(lambda d,b: beast(d,b,(186,170,150),horn=(40,60)), sheep), "羊曰柔毛，又曰长髯主簿；豕名刚鬣，又曰乌喙将军。"),
    (cell(goose_flock, duck_short), "鹅名舒雁，鸭号家凫。",
     cell(hen_pig, goose_flock), "鸡有五德，故称之为德禽；雁性随阳，因名之曰阳鸟。"),
])

BANDS[148] = ("狐假虎威", "卷四", "课·鸟兽", [
    (cell(cat_sit, dog_sit), "家狸乌圆，乃猫之誉；韩卢楚犷，皆犬之名。",
     cell(deer, w_ant_bees), "麒麟驺虞，皆好仁之兽；螟螣蟊贼，皆害苗之虫。"),
    (cell(fish, peacock), "无肠公子，螃蟹之名；绿衣使者，鹦鹉之号。",
     cell(hare_fox, tiger), "狐假虎威，谓借势而为恶；养虎贻患，谓留祸之在身。"),
    (cell(hare_fox, hound), "犹豫多疑，喻人之不决；狼狈相倚，比人之颠连。",
     cell(bird, hut_tower), "胜负未分，不知鹿死谁手；基业易主，正如燕入他家。"),
])

BANDS[149] = ("刻鹄类鹜", "卷四", "课·鸟兽", [
    (cell(goose_flock, two_pheasants), "雁到南方，先至为主，后至为宾；雉名陈宝，得雄则王，得雌则霸。",
     cell(bird, duck_short), "刻鹄类鹜，为学初成；画虎类犬，弄巧成拙。"),
    (cell(seal_ribbon, dragon), "美恶不称，谓之狗尾续貂；贪图不足，谓之蛇欲吞象。",
     cell(gate, tiger), "祸去祸又至，曰前门拒虎，后门进狼；除凶不畏凶，曰不入虎穴，焉得虎子。"),
    (cell(w_ant_bees, ox_plow), "鄙众趋利，曰群蚁附膻；谦己爱儿，曰老牛舐犊。",
     cell(dragon, sheep), "无中生有，曰画蛇添足；进退两难，曰羝羊触藩。"),
])

BANDS[150] = ("杯中蛇影", "卷四", "课·鸟兽", [
    (cell(tea_wine, horse), "杯中蛇影，自起猜疑；塞翁失马，难分祸福。",
     cell(dragon, phoenix), "龙驹凤雏，晋闵鸿夸吴中陆士龙之异；伏龙凤雏，司马徽称孔明庞士元之奇。"),
    (cell(patched_child, lambda d,b: beast(d,b,(150,140,132))), "吕后断戚夫人手足，号曰人彘；胡人腌契丹王尸骸，谓之帝羓。",
     cell(lambda d,b: beast(d,b,(150,140,132)), lambda d,b: beast(d,b,(120,110,104))), "人之狠恶，同于梼杌；人之凶暴，类于穷奇。"),
    (cell(hat_robe, cricket), "王猛见桓温，扪虱而谈当世之务；宁戚遇齐桓，扣角而取卿相之荣。",
     cell(cart, w_two_insects), "楚王轼怒蛙，以昆虫之敢死；丙吉问牛喘，恐阴阳之失时。"),
])

BANDS[151] = ("苛政猛于虎", "卷四", "课·鸟兽", [
    (quad(crowd_door, tiger, hound, rabbit), "以十人而制千虎，比言事之难胜；走韩卢而搏蹇兔，喻言敌之易摧。",
     quad(bird, lambda dr,bx: bird_wing(dr,bx,0.7,0.35), phoenix, crane), "兄弟如鹡鸰之相亲，夫妇如鸾凤之配偶。"),
    (quad(horse, w_cane_zheng, hen_pig, sword), "有势莫能为，曰虽鞭之长，不及马腹；制小不用大，曰割鸡之小，焉用牛刀。",
     quad(sun_crow, lambda dr,bx: beast(dr,bx,(120,110,104)), lambda dr,bx: beast(dr,bx,(120,110,104)), sun_crow), "鸟食母者曰枭，兽食父者曰獍。"),
    (quad(tiger, stele, armor, rainbow), "苛政猛于虎，壮士气如虹。",
     quad(coins, crane, patched_child, horse), "腰缠十万贯，骑鹤上扬州，谓仙人而兼富贵；盲人骑瞎马，夜半临深池，是险语之逼人闻。"),
])

BANDS[152] = ("黔驴之技", "卷四", "课·鸟兽", [
    (quad(lambda dr,bx: beast(dr,bx,(150,142,130)), rabbit, w_two_insects, w_ant_bees), "黔驴之技，技止此耳；鼯鼠之技，技亦穷乎。",
     quad(fish, cloud, dog_sit, coins), "强兼并者曰鲸吞，为小贼者曰狗盗。"),
    (quad(tiger, lambda dr,bx: beast(dr,bx,(196,176,146)), crane, bird), "养恶人如养虎，当饱其肉，不饱则噬；养恶人如养鹰，饥之则附，饱之则飏。",
     quad(jade_bi, bird, w_two_insects, porridge_pot), "随珠弹雀，谓得少而失多；投鼠忌器，恐因甲而害乙。"),
    (quad(w_ant_bees, w_two_insects, w_two_insects, coins), "事多曰猬集，利小曰蝇头。",
     quad(hare_fox, cloud, bird, w_grasses), "心惑似狐疑，人喜如雀跃。"),
])

BANDS[153] = ("爱屋及乌", "卷四", "课·鸟兽", [
    (quad(hut_tower, bird, hen_pig, duck_short), "爱屋及乌，谓因此而惜彼；轻鸡爱鹜，谓舍此而图他。",
     quad(ape, trellis, fish, w_cane_zheng), "唆恶为非，曰教猱升木；受恩不报，曰得鱼忘筌。"),
    (quad(gate, hare_fox, hen_pig, dog_sit), "倚势害人，真似城狐社鼠；空存无用，何殊陶犬瓦鸡。",
     quad(w_two_insects, cart, w_two_insects, cloud), "势弱难敌，谓之螳臂当辙；人生易死，乃曰蜉蝣在世。"),
    (quad(hen_pig, egg_case, bird, phoenix), "小难制大，如越鸡难伏鹄卵；贱反轻贵，似鸴鸠反笑大鹏。",
     quad(bird, goose_flock, tiger, sheep), "小人不知君子之心，曰燕雀焉知鸿鹄志；君子不受小人之侮，曰虎豹岂受犬羊欺。"),
])

BANDS[154] = ("跖犬吠尧", "卷四", "课·鸟兽", [
    (quad(dog_sit, sun_clear, bird, magpie_nest), "跖犬吠尧，吠非其主；鸠居鹊巢，安享其成。",
     quad(pine, fish, scroll, horse), "缘木求鱼，极言难得；按图索骥，甚言失真。"),
    (quad(tiger, mountain_steep, fish, sun_clear), "恶人借势，曰如虎负嵎；穷人无归，曰如鱼失水。",
     quad(hare_fox, sword, dragon, armor), "九尾狐，讥陈彭年素性谄而又奸；独眼龙，夸李克用一目眇而有勇。"),
    (quad(deer, horse, stele, sheep), "指鹿为马，秦赵高之欺主；叱石成羊，黄初平之得仙。",
     quad(tiger, tiger, bow, bird), "卞庄勇能擒两虎，高骈一矢贯双雕。"),
])

BANDS[155] = ("辽东之豕", "卷四", "课·鸟兽", [
    (quad(tiger, armor, dragon, long_robe), "司马懿畏蜀如虎，诸葛亮辅汉如龙。",
     quad(bird, pine, lambda dr,bx: beast(dr,bx,(150,142,130)), stream_curves), "鹪鹩巢林，不过一枝；鼹鼠饮河，不过满腹。"),
    (quad(bird, lambda dr,bx: beast(dr,bx,(150,142,130)), phoenix, dragon), "人弃甚易，曰孤雏腐鼠；文名共抑，曰起凤腾蛟。",
     quad(w_two_insects, gate, bird, deer), "为公乎，为私乎，惠帝问虾蟆；欲左左，欲右右，汤德及禽兽。"),
    (quad(fish, porridge_pot, bird, curtain_pillow), "鱼游于釜中，虽生不久；燕巢于幕上，栖身不安。",
     quad(lambda dr,bx: beast(dr,bx,(150,142,130)), stele, w_two_insects, hut_tower), "妄自称奇，谓之辽东豕；其见甚小，譬如井底蛙。"),
])

BANDS[156] = ("鹤立鸡群", "卷四", "课·鸟兽", [
    (quad(ox_plow, patched_child, hen_pig, dog_sit), "父恶子贤，谓是犁牛之子；父谦子拙，谓是豚犬之儿。",
     quad(crane, hen_pig, two_pheasants, bird), "出人群而独异，如鹤立鸡群；非配偶以相从，如雉求牡匹。"),
    (quad(star_crown, lambda dr,bx: beast(dr,bx,(196,176,146)), horse, long_robe), "天上石麟，夸小儿之迈众；人中骐骥，比君子之超凡。",
     quad(bird, hut_tower, porridge_pot, w_two_insects), "怡堂燕雀，不知后灾；翁里醯鸡，安有广见。"),
    (quad(horse, long_robe, ape, hat), "马牛襟裾，骂人不识礼仪；沐猴而冠，笑人见不恢宏。",
     quad(sheep, tiger, pine, rabbit), "羊质虎皮，讥其有文无实；守株待兔，言其守拙无能。"),
])

BANDS[157] = ("虎生翼", "卷四", "课·鸟兽", [
    (quad(tiger, wings_hair, crane, hut_fence), "恶人如虎生翼，势必择人而食；志士如鹰在笼，自是凌霄有志。",
     quad(fish, cart, dragon, cloud), "鲋鱼困涸辙，难待西江水，比人之甚窘；蛟龙得云雨，终非池中物，比人大有为。"),
    (quad(ox_plow, flag, horse, flag), "执牛耳，谓人主盟；附骥尾，望人引带。",
     quad(goose_flock, w_grasses, rabbit, hut_fence), "鸿雁哀鸣，比小民之失所；狡兔三窟，诮贪人之巧营。"),
    (quad(horse, lambda dr,bx: beast(dr,bx,(186,170,150)), dragon, mountain_steep), "风马牛势不相及，常山蛇首尾相应。",
     quad(w_ant_bees, w_two_insects, tortoise_shell, stele), "百足之虫，死而不僵，以其扶之者众；千岁之龟，死而留甲，因其卜之者灵。"),
])

BANDS[158] = ("鸡口牛后", "卷四", "课·鸟兽", [
    (quad(hen_pig, lambda dr,bx: beast(dr,bx,(186,170,150)), bird, wings_hair), "大丈夫宁为鸡口，毋为牛后；士君子岂甘雌伏，定要雄飞。",
     quad(horse, cart, lambda dr,bx: beast(dr,bx,(186,170,150)), w_grasses), "毋局促如辕下驹，毋委靡如牛马走。"),
    (quad(ape, lambda dr,bx: beast(dr,bx,(150,142,130)), peacock, bird), "猩猩能言，不离走兽；鹦鹉能言，不离飞鸟。",
     quad(stele, w_two_insects, ape, bird), "人惟有礼，庶可免相鼠之刺；若徒能言，夫何异禽兽之心。"),
])

BANDS[159] = ("万卉百谷", "卷四", "课·花木", [
    (quad(w_grasses, blossom, w_sorghum_melon, grass_root), "植物非一，故有万卉之名；谷种甚多，故有百谷之号。",
     quad(w_sorghum_melon, grass_root, trellis, blossom), "如茨如梁，谓禾稼之蕃；惟夭惟乔，谓草木之茂。"),
    (quad(lotus, long_robe, crabapple_bird, cloud), "莲乃花中君子，海棠花内神仙。",
     quad(peony, coins, blossom_willow, jade_bi), "国色天香，乃牡丹之富贵；冰肌玉骨，乃梅萼之清奇。"),
    (quad(w_grasses, incense_burner, chrys, hat_robe), "兰为王者之香，菊同隐逸之士。",
     quad(bamboo, long_robe, pine, hat_robe), "竹称君子，松号大夫。"),
])

BANDS[160] = ("萱草忘忧", "卷四", "课·花木", [
    (quad(spring_grass, cloud, w_grasses, stele), "萱草可忘忧，屈轶能指佞。",
     quad(bamboo, bamboo_rail, cassia_branch, blossom), "筼筜，竹之别号；木樨，桂之别名。"),
    (quad(chrys, sun_clear, pine, bamboo), "明日黄花，过时之物；岁寒松柏，有节之称。",
     quad(thorn_weed, road_end, pine, trellis), "樗栎乃无用之散材，楩楠胜大用之良木。"),
    (quad(bamboo_rail, bamboo, w_sorghum_melon, grass_root), "玉版，笋之异号；蹲鸱，芋之别名。",
     quad(melon_fruit, road_end, chrys, peach_branch), "瓜田李下，事避嫌疑；秋菊春桃，时来尚早。"),
])

BANDS[161] = ("庾岭之梅", "卷四", "课·花木", [
    (quad(blossom_willow, sun_clear, w_grasses, moon_west), "南枝先，北枝后，庾岭之梅；朔而生,望而落,尧阶蓂荚。",
     quad(w_grasses, sun_clear, blossom, autumn_sun), "苾蒭背阴向阳，比僧人之有德；木槿朝开暮落，比荣华之不长。"),
    (quad(thorn_hairpin, patched_child, w_herb_bath, w_grasses), "芒刺在背，言恐惧不安；薰莸异气，犹贤否有别。",
     quad(peach_branch, path_flowers, olive_grape, road_end), "桃李不言，下自成蹊；道旁苦李，为人所弃。"),
    (quad(w_bend_willow, patched_child, w_grasses, grass_root), "老人娶少妇，曰枯杨生稊；国家进多贤，曰拔茅连茹。",
     quad(willow, autumn_sun, w_sorghum_melon, w_herb_bath), "蒲柳之姿，未秋先槁；姜桂之性，愈老愈辛。"),
])

BANDS[162] = ("势如破竹", "卷四", "课·花木", [
    (quad(armor, bamboo, flag, melon_fruit), "王者之兵，势如破竹；七雄之国，地若瓜分。",
     quad(mountain_steep, w_grasses, stele, thorn_weed), "苻坚望阵，疑草木皆是晋兵；索靖知亡，叹铜驼会在荆棘。"),
    (quad(trellis, pine, cassia_branch, blossom), "王祜知子必贵，手植三槐；窦钧五子齐荣，人称五桂。",
     quad(pine, armor, w_herb_bath, sword), "鉏麑触槐，不忍贼民之主；越王尝蓼，必欲复吴之仇。"),
    (quad(w_grasses, patched_child, thorn_weed, sword), "修母画荻以教子，谁不称贤；廉颇负荆以请罪，善能悔过。",
     quad(peach_branch, hat_robe, trellis, stele), "弥子瑕常恃宠，将馀桃以啖君；秦商鞅欲行令，使徙木以立信。"),
])

BANDS[163] = ("二桃杀三士", "卷四", "课·花木", [
    (quad(olive_grape, coins, shears_hair, stele), "王戎卖李钻核，不胜鄙吝；成王剪桐封弟，因无戏言。",
     quad(peach_branch, sword, lotus, powder_rouge), "齐景公以二桃杀三士，杨再思谓莲花似六郎。"),
    (quad(w_sorghum_melon, sun_clear, olive_grape, porridge_pot), "倒啖蔗，渐入佳境；蒸哀梨，大失本真。",
     quad(porridge_pot, flame, bamboo, bamboo_rail), "煮豆燃萁，比兄残弟；砍竹遮笋，弃旧怜新。"),
    (quad(wutong_citrus, cart, cassia_branch, moon_west), "元素致江陵之柑，吴刚伐月中之桂。",
     quad(coins, w_sorghum_melon, w_grasses, celery), "捐资济贫，当效尧夫之助麦；以物申敬，聊效野人之献芹。"),
])

BANDS[164] = ("冒雨剪韭", "卷四", "课·花木", [
    (quad(celery, rain, blossom, snow_door), "冒雨剪韭，郭林宗款友情殷；踏雪寻梅，孟浩然自娱兴雅。",
     quad(sun_clear, trellis, bamboo, w_grasses), "商太戊能修德，详桑自死；寇莱公有深仁，枯竹复生。"),
    (quad(peach_branch, moon_west, pine, mountain_layers), "王母蟠桃，三千年开花，三千年结子，故人借以祝寿诞；上古大椿，八千岁为春，八千岁为秋，故人托以比严君。",
     quad(thorn_weed, w_sorghum_melon, w_grasses, grass_root), "去稂莠正以植嘉禾，沃枝叶不如培根本。"),
    (quad(thorn_weed, road_end, w_grasses, sun_clear), "世路之蓁芜当剔，人心之茅塞须开。",),
])

