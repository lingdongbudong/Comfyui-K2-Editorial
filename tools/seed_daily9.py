# -*- coding: utf-8 -*-
"""竖屏日常母题（series=dly9，9:16）样板导入。

6 条样板：3 条 17 段长文（scene）+ 3 条短提示（short）。
- 全部通用角色（character=""），正文用「one woman + 模板占位句」，
  由装配器 replace_character 替换成所选角色。
- 正文刻意不写媒介（anime / watercolor / photographic 一概不写）：
  风格由用户的风格 LoRA 决定，母题只管构图、动作、光、材质。
- 首句必须出现 "9:16"，build_manifest 的 ratio_of() 从首句抠比例。
- 锚点硬校验：as the only character / Preserve / Dress her in
  （scene 还要求 hair 段以 "Let her hair" 开头、palette 段含 "Hold the palette" + percent、
   guard 段以 "No additional" 开头 —— 这是 assembler.locate_sections() 的识别口径）

用法：
  python tools/seed_daily9.py --check   # 干跑，只校验不写盘
  python tools/seed_daily9.py           # 写 seeds_extra + 四本账
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRESETS = os.path.join(HERE, "presets")
SERIES_KEY = "dly9"
SERIES_ZH = "竖屏日常"
BATCH_KEY = "v2"          # 面板「✦ 新增V2（N）」chip 只认这个值
ADDED_DATE = "2026-12-06"  # NEW 角标日期（不参与 added_count，那本账只算非 v2）

# ---------------------------------------------------------------- 正文

FRIDGE = """Create a vertical 9:16 full-length interior shot titled “FRIDGE”, featuring one woman as the only character, standing in a small apartment kitchen at first light with the refrigerator door swung fully open to the left. Frame her from the crown of her head to her shoes, with the open fridge as one lit vertical panel against the left edge. The fridge's cold white light is the brightest thing in the room and falls across her front.

Preserve her unmistakable canonical identity: her face shape, eye color, hairstyle silhouette and body proportions stay exactly as designed, and her face, eyes and both hands stay fully rendered and readable. Her expression must read clearly at this distance. Keep her fully clothed in a complete, modest everyday outfit with nothing exposed beyond hands, forearms, ankles and face.

Establish the room before any typography: a narrow galley kitchen barely two steps wide, a scratched laminate counter on the right, one window above the sink with a half-drawn blind, and a low refrigerator on the left whose door hangs open toward the viewer. The floor is small square tiles with one cracked corner. Nothing is styled; the kitchen is simply lived in.

Derive her action from the hour. She stands at the open door with her weight on the right leg and the left knee slightly bent, a carton of milk held against her chest in both hands, her head tipped down toward it and then lifted toward the room. Keep her upright and fully visible — no crouching, no leaning into the fridge, no reaching that hides her face.

Keep the open fridge simple and recessed: three wire shelves holding a milk carton, a jar of pickles and two stacked containers, their edges catching the cold light as thin horizontal lines. It stays one lit vertical panel beside her, never a separate piece of furniture standing in the middle of the room.

Let the background fall away in layers: behind her the counter edge with one damp sponge, then the sink and its dripping tap, then the window with grey-blue dawn pressing through the blind. The far wall keeps a narrow band of pale morning light so the kitchen never becomes a black box.

Set the exact title “FRIDGE” once only, large, running vertically down the left edge of the frame in dark grey, its letters spaced like a label on a filing cabinet. It sits in the calm shadowed strip beside the fridge and never crosses her face, her hands, the milk carton or the light.

Add two marks of handwriting, both physically attached to the scene: a yellow sticky note on the fridge's outer door reading “milk / eggs” in blue ballpoint, and a second curled note near the top hinge carrying a faded shopping list. Keep both small enough to be read only at close range.

Let her hair be part of the cold light: it falls forward over the right shoulder and hangs into the fridge's glow, its outer strands going almost white at the edges while the mass behind her neck stays in shadow. Keep it smooth, straight and untied, with no curls and no second hair color.

Dress her in what she actually slept in: an oversized worn cardigan hanging open over a thin cotton sleep shirt, loose shorts just visible at the hip, bare feet, no socks and no shoes. The fabrics are soft, slightly creased from sleep and pale enough to take the fridge light without turning blue.

Hold the palette to a cold and warm split with strict area control. Approximately forty percent of the image is the fridge's cold white and pale blue-grey, twenty-five percent is the warm timber and ochre of the kitchen behind her, twenty percent is her skin and hair, and the last fifteen percent is deep shadow under the counter. No color is allowed to sit at full saturation.

Translate every surface into a tactile language: the fridge interior in matte plastic with fine scratches and a faint yellowed edge, the milk carton in soft waxy board with one dented corner, the counter in worn laminate with a lifted seam, the tiles in dull glaze with a hairline crack. Nothing is glossy except the bottle in the door rack.

Render the whole frame with clean, controlled separation: quiet mid-tones, restrained detail toward the borders, and a calm unforced finish that keeps her face and hands as the only crisp passages. Avoid heavy texture overlays and avoid competing focal points.

Light the scene from the fridge alone as key, with the window as a weak cool fill from behind. The cold light carves a hard vertical edge down her left side and leaves her right side almost unlit, so the composition reads as one bright column standing in a dark room.

Maintain a strict readability hierarchy: her face first, then the hand inside the fridge and the milk carton, then the lit shelves, then the sticky notes, and the kitchen last. Every other element stays below these four levels.

No additional characters, no duplicate figures, no second face, no one in the doorway, no pets, no open window, no clutter on the counter, no readable brand logos, no watermark. Keep the scene quiet and single-occupant.

The final image should feel like the first two minutes of a day: a woman standing in the cold light of an open fridge, one hand on the door, deciding whether to bother with breakfast."""

GENKAN = """Create a vertical 9:16 full-length interior shot titled “GENKAN”, featuring one woman as the only character, arriving home late at night and balancing on one leg to pull off a shoe in a narrow apartment entryway. Frame her from the crown of her head to her feet. The front door stands open behind her onto a corridor of hard fluorescent light, and a single warm bulb burns above her in the entry.

Preserve her unmistakable canonical identity: her face shape, eye color, hairstyle silhouette and body proportions stay exactly as designed, and her face, eyes and both hands stay fully rendered and readable. Her expression must read clearly at this distance. Keep her fully clothed in a complete, modest everyday outfit with nothing exposed beyond hands, forearms, ankles and face.

Establish the entryway before any typography: a corridor barely a shoulder wide, a row of wall hooks on the right holding one coat and a tote, a shallow tray of keys on a narrow shelf at hip height, a mirror on the left wall, and the doorframe cutting a tall rectangle of corridor light behind her. Keep the floor clear apart from two pairs of shoes, and put nothing in the entry that could be sat on — no bench, no stool, no cabinet top.

Derive her action from the hour. She stands upright on both legs with her weight on the right foot, the left heel lifted out of a low shoe and the shoe held in her right hand after pulling it off. Her left palm rests flat on the wall beside the door frame. Both feet stay at floor level and both shoes stay visible; she is standing the whole time, never sitting, crouching or leaning on furniture.

Build the middle ground from the threshold itself: the door standing open with its steel edge, one pair of shoes set straight against the wall, and an umbrella dripping one thin line onto the tile. Nothing is centered; the entry reads as a corridor of narrow vertical slices.

Let the background compress into depth: the corridor light behind her spills through the gap of the door as a blade of white, the far wall of the corridor holds a single door number, and the entry's own ceiling stays dark. Keep the outside world visible only as a strip, never as a room.

Set the exact title “GENKAN” once only, large, set vertically along the right edge of the frame in pale grey, aligned to the edge of the cabinet. It sits in the shadow beside the mirror and never crosses her face, her hands, the shoe or the door light.

Add one small printed mark: a delivery label on the parcel with three lines of tiny illegible type, and a hand-written “2F” in marker on the top of the box. Keep both subordinate to the figure.

Let her hair loosen with the day: it has slipped from its tie so one length falls across the front of her shoulder and the rest hangs behind, catching the warm bulb as a soft rim. Keep it straight and smooth, with no curls and no second hair color.

Dress her in the end of a working day: a light trench coat still buttoned at the waist, a plain knit top beneath, a straight skirt, one shoe off and one shoe on. The coat carries one crease across the back from sitting and the strap of the bag crosses her body diagonally.

Hold the palette to a warm-indoor and cold-corridor opposition with strict area control. Approximately thirty-five percent of the image is the warm amber of the entry bulb on timber and plaster, thirty percent is the cold white corridor light, twenty percent is her coat and hair, and the remaining fifteen percent is the near-black of the ceiling and the shoe cabinet's shadow.

Translate every surface into a tactile language: the timber floor with its worn threshold strip, the cabinet in matte laminate with one chipped corner, the mirror with a faint dust edge, the door in painted steel with a scuffed push plate, the parcel in soft corrugated board. Nothing is polished.

Render the whole frame with clean, controlled separation: warm mid-tones in the entry, cooler compressed tones at the door, restrained detail toward the borders, and a quiet finish that keeps her face, hands and the lifted shoe as the only crisp passages.

Light the scene from two sources only: the warm bulb above as key, the corridor behind as a hard cold backlight. Let the corridor blade edge her hair and shoulder while the bulb models her face from above, and keep the floor between them in a soft falloff.

Maintain a strict readability hierarchy: her face and the lifted shoe first, then the braced hand and the bag strap, then the parcel and the keys, then the corridor strip last.

No additional characters, no duplicate figures, no second face, no one in the corridor, no pets, no bench, no stool, no chair, no clutter beyond the parcel and the shoes, no readable signage, no watermark. Keep the entry narrow and single-occupant.

The final image should feel like the last minute of a commute: a woman balanced on one foot in a doorway, coat still on, key tray waiting, the day closing behind her."""

ROOFWIND = """Create a vertical 9:16 mid-shot titled “ROOFTOP”, featuring one woman as the only character, standing at the parapet of an old apartment roof in the last of the evening light with a can of coffee in one hand. Frame her from the crown of her head to mid-thigh so she fills the centre of the image and the roofline sits behind her shoulders. Wind presses her clothes and hair toward the right of the frame.

Preserve her unmistakable canonical identity: her face shape, eye color, hairstyle silhouette and body proportions stay exactly as designed, and her face, eyes and both hands stay fully rendered and readable. Her expression must read clearly at this distance. Keep her fully clothed in a complete, modest everyday outfit with nothing exposed beyond hands, forearms, ankles and face.

Establish what is actually behind her and nothing more: a low parapet crossing the frame at hip height, one rusted water tank far behind and out of focus, and the city reduced to haze along the lower right. Keep every roof element smaller than her head and softly separated from her silhouette, with no equipment, no crates and nothing stacked on the deck.

Derive her action from the hour. She stands beside the parapet with her left hip almost touching it, the can held at chest height in her right hand and her left forearm resting along the wall's cap. Her shoulders drop and her torso turns three-quarters toward the open city rather than the camera. Let the low sun strike her cheekbone, jaw and collarbone so her face stays the brightest passage in the frame.

Build the middle ground from the roof's own furniture: the parapet's chipped render, the clothesline with two forgotten pegs, the tank's ladder and its rusted rungs, and a plastic stool pushed against the wall. The roof reads as a working surface, not a terrace.

Let the background open into depth: beyond the parapet a low skyline of tiled roofs and antennas steps down toward a river, then a band of haze, then the last pale band of sky. Keep the city soft and low-contrast so it never competes with her silhouette.

Set the exact title “ROOFTOP” once only, large, placed vertically down the left edge of the frame in pale concrete grey, sitting in the calm band of sky above the parapet. It never crosses her face, her hands, the can or her hair.

Add one small printed mark: a faded stencil number “4” on the tank's flank, and a hand-written line on the stair door reading “no smoking” in thin marker. Both small, both weathered.

Let her hair take the wind: it streams to the right in one long unbroken mass, a few strands lifting clear of the shoulder while the rest stays smooth and straight. Use the low sun as a rim on the outer strands and keep the inner mass dark.

Dress her in the end of a warm day: a loose short-sleeved shirt worn open over a plain tank, wide trousers cropped at the ankle, flat sandals. The fabric presses against her right side with the wind and lifts slightly at the hem, always opaque and never revealing.

Hold the palette to a dusk gradient with strict area control. Approximately thirty percent of the image is the pale apricot and grey of the sky and haze, thirty percent is the cool concrete and rust of the roof, twenty percent is her skin, hair and clothing, and the remaining twenty percent is the dark mass of the stair head-house and the tank.

Translate every surface into a tactile language: the parapet in chipped render over brick, the tank in rusted steel with flaking paint, the deck in patched concrete with gravel gathered at the seams, the clothesline in frayed nylon. Nothing on this roof is clean or new, and the concrete still holds a faint warmth from the day.

Render the whole frame with clean, controlled separation: soft dusk mid-tones across the city, harder edges only at her silhouette and the parapet line, restrained detail toward the top and bottom borders, and a calm finish that keeps her face and hands crisp.

Light the scene from the low sun at frame right as key, with the sky as a broad soft fill and a weak cool bounce from the concrete below. The wind side of her body takes the rim light; the shadow side falls into the roof's grey.

Maintain a strict readability hierarchy: her face and the can first, then the parapet line and her forearms, then the tank and clothesline, then the city last.

No additional characters, no duplicate figures, no second face, no other people on neighbouring roofs, no birds in flight, no laundry on the line, no readable signage, no watermark.

The final image should feel like the ten minutes before a city switches on: a woman leaning on a parapet with a warm can in her hand, hair pulled sideways by the wind, nothing left to do tonight."""

IRONING = """Create a vertical 9:16 mid-shot featuring one young adult woman standing at an ironing board in a small bright room in the middle of the afternoon, pressing a white shirt with slow deliberate strokes. Frame her from the crown of her head to mid-thigh, the board running diagonally across the lower third.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Arrange her three-quarter to the camera in the upper two-thirds of the frame, body angled toward the board so the ironing surface runs diagonally across the lower third. Both hands are on the iron, her weight on the front foot, her head tilted down to the fabric rather than to the viewer.

Her expression is absorbed and slightly absent, the face of a chore done a thousand times, lips relaxed and eyes lowered to the seam she is pressing.

Detail the board and its working clutter: a folded stack of three shirts on the left end, a spray bottle, a small dish of water, the cord looping down to the floor. The iron's steel plate throws one narrow highlight along the shirt's placket.

Her hair is tied back loosely so most of it falls behind her shoulders and one section slips forward beside her cheek. Keep it straight and smooth, with no curls and no second hair color, and let the window light pick out the loose section.

Dress her in a plain sleeveless top and wide cotton trousers with the cuffs rolled, bare feet on a worn rug. The clothes are soft, slightly faded and completely opaque, and they carry the day's small creases rather than a styled silhouette.

Hold the palette to a high-key domestic balance: pale cream wall, warm white fabric, soft grey shadows, one muted blue accent from the spray bottle cap. Approximately sixty percent of the image is the pale wall and shirt, twenty-five percent is her skin and hair, and fifteen percent is the darker floor and board edge.

Light the room from a single window at frame left, low and wide, so the light rakes across the board and lays a bright band over her forearms and the shirt. Keep the right side of the frame in gentle falloff with no second light source.

Render the whole frame with clean, controlled separation and quiet mid-tones, keeping the crisp passages limited to her hands, the iron and the shirt's pressed edge, and letting the wall and floor stay soft.

No additional characters, no duplicate figures, no second face, no laundry hanging in the window, no pets, no readable labels, no watermark.

The final image should feel like an hour that belongs to nobody: a woman pressing a shirt that is not for today, in a room where the afternoon has stopped moving."""

NIGHTNOODLE = """Create a vertical 9:16 mid-shot featuring one young adult woman sitting on the edge of a small kitchen table at two in the morning with a bowl of instant noodles in her hands, the pot still warm on the hob behind her. Frame her from the crown of her head to her knees.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Arrange her seated on the table's edge with both legs hanging down over the side, the bowl balanced on one thigh and chopsticks held loosely in her right hand. The chair she pulled out earlier sits pushed back beside the table. The camera sits at her eye level so the hob and the pot rise behind her shoulder.

Her expression is blank and unhurried, eyes half-lidded, mouth relaxed, the specific calm of someone awake when no one else is.

Detail the small evidence of the hour: the pot with its lid ajar and one curl of steam behind her shoulder, the torn packet lying on the table beside her, a kettle, and a phone face-down on the table's edge. The overhead light stays off in favour of the hob's own glow.

Her hair is loose and slightly flattened from lying down, falling over one shoulder and down her back as she leans over the bowl. Keep it straight and smooth, with no curls and no second hair color.

Dress her in an oversized T-shirt with the sleeves pushed to the elbow and loose shorts, the fabric soft, worn thin and fully opaque.

Hold the palette to a dark warm interior: near-black shadows, one amber pool from the hob, the noodles' pale yellow, her skin warmed by that single source. Approximately fifty percent of the image is deep shadow, thirty percent is the amber light and her lit side, and twenty percent is the cool grey of the unlit wall.

Light the scene from the hob alone, low and behind her, so a warm rim runs up her arm and cheek while her face keeps a soft falloff. The window above the sink stays a cold blue rectangle with nothing in it.

Render the whole frame with clean, controlled separation, keeping the crisp detail at her hands, the chopsticks and the steam, and letting the corners of the room disappear into shadow.

No additional characters, no duplicate figures, no second face, no one in the doorway, no television glow, no clutter beyond the packet and the pot, no readable packaging, no watermark.

The final image should feel like a kitchen at two in the morning: one woman on the floor with a bowl on her knees, steam rising, the rest of the apartment asleep."""

KONBINI = """Create a vertical 9:16 mid-shot featuring one young adult woman working the register of a small convenience store late at night, seen from slightly above the customer's side of the counter. Frame her from the crown of her head to her hip, with the shelving behind her falling softly out of focus.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Arrange her behind the counter in the lower two-thirds of the frame, torso turned slightly toward the register, one hand resting on its edge and the other holding a scanner. The shelves rise behind her as a wall of repeated vertical products filling the upper third.

Her expression is polite, tired and entirely automatic, the smile held for a customer who is not there, eyes lifted toward the door rather than the counter.

Detail the counter's working surface: a small mat, a card reader, a stack of bags, a pen on a string, a half-finished cup of tea gone cold. The register's screen throws one small blue rectangle of light onto her forearm.

Her hair is tied in a low ponytail with the tail falling forward over one shoulder, several short strands loose at the temple. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a store uniform: a pale shirt with the top button open, a dark apron, plain trousers, soft flat shoes. The uniform is clean but slightly loose, the apron tied once and left uneven.

Hold the palette to fluorescent retail light: cool white from the ceiling strips, pale mint shelving, warm skin, one red accent from a promotional card. Approximately forty-five percent of the image is the cool white light on shelves, thirty percent is her uniform and skin, and twenty-five percent is the darker floor and counter front.

Light the scene from the ceiling strips above and slightly behind her, so the light falls flat and even across the counter and leaves a soft shadow under her jaw. Keep the window behind the shelves dark, with one reflection of the street's sign.

Render the whole frame with clean, controlled separation: crisp at her face, hands and the register, gently flattened and softened across the shelving so the products never compete with her, with the far end of the aisle allowed to lose detail.

No additional characters, no duplicate figures, no second face, no customers, no readable brand names or price tags, no clock, no watermark.

The final image should feel like the quietest hour of a shift: a woman behind a counter under white light, scanner in hand, waiting for the door to open or for morning."""
# ---------------------------------------------------------------- 规格表

SPECS = [
    dict(id="k2d9_fridge", zh="冰箱前·清晨", title="FRIDGE", branch="scene", raw=FRIDGE),
    dict(id="k2d9_genkan", zh="玄关·脱鞋", title="GENKAN", branch="scene", raw=GENKAN),
    dict(id="k2d9_roofwind", zh="天台·风", title="ROOFWIND", branch="scene", raw=ROOFWIND),
    dict(id="k2d9_ironing", zh="熨衬衫·午后", title="", branch="short", raw=IRONING),
    dict(id="k2d9_nightnoodle", zh="深夜泡面", title="", branch="short", raw=NIGHTNOODLE),
    dict(id="k2d9_konbini", zh="便利店夜班", title="", branch="short", raw=KONBINI),
]

# 后续批次模块（每个只定义 SPECS，id 全局唯一；脚本幂等更新，重复跑安全）
for _mod in ("seeds_d9_b2", "seeds_d9_b3", "seeds_d9_b4", "seeds_d9_b5",
             "seeds_date1", "seeds_date2", "seeds_date3", "seeds_date4", "seeds_date5"):
    try:
        _m = __import__(_mod)
        _add = getattr(_m, "SPECS", [])
        SPECS += _add
        print(f"[批次] {_mod} +{len(_add)} 条")
    except ImportError:
        pass

# ---------------------------------------------------------------- 校验

ANCHORS = (
    (r"\bPreserve\b", "缺 «Preserve …» 锚点"),
    (r"Dress her in", "缺 «Dress her in …» 服装锚点"),
)


def paras_of(raw: str) -> list[str]:
    return [p.strip() for p in raw.split("\n\n") if p.strip()]


def check(spec: dict) -> list[str]:
    errs = []
    raw = spec["raw"]
    ps = paras_of(raw)
    head = ps[0] if ps else ""
    for pat, msg in ANCHORS:
        if not re.search(pat, raw):
            errs.append(msg)
    if spec["branch"] == "scene":
        # 长文：featuring 从句靠「as the only character」被装配器整句替换
        if not re.search(r"as the only character", raw):
            errs.append("scene 缺 «featuring … as the only character»")
    else:
        # 短提示：装配器认「featuring one young adult woman」+ 独立的 «The woman has …» 段。
        # ⚠ 身份占位句塞进首段会残留（k2s_last_tram_3 就是反例），必须独占一段。
        if not re.search(r"featuring one young adult woman", raw):
            errs.append("short 首句缺 «featuring one young adult woman»")
        if not any(p.startswith("The woman has") for p in ps):
            errs.append("short 缺独立的 «The woman has …» 身份占位段")
    if "9:16" not in head[:160]:
        errs.append("首句没有 9:16（build_manifest 的 ratio_of 抠不到比例）")
    if spec["branch"] == "scene":
        if len(ps) < 16:
            errs.append(f"scene 段数只有 {len(ps)}，样板要求 ≥16")
        hair = [p for p in ps if p.lower().startswith("let her hair")]
        dress = [p for p in ps if p.lower().startswith("dress ")]
        pal = [p for p in ps if p.lower().startswith("hold the palette") and "percent" in p.lower()]
        guard = [p for p in ps if p.lower().startswith("no additional")]
        if not hair:
            errs.append("缺发型段（段首必须以 «Let her hair» 开头）")
        if not dress:
            errs.append("缺服装段（段首必须以 «Dress» 开头）")
        if not pal:
            errs.append("缺色盘段（段首 «Hold the palette» 且含 percent）")
        if not guard:
            errs.append("缺护盾段（段首必须以 «No additional» 开头）")
    else:
        if len(ps) < 8:
            errs.append(f"short 段数只有 {len(ps)}，样板要求 ≥8")
    w = len(raw.split())
    # 用户 2026-12-06 明确「不强制词数限制」：长文只要段落骨架齐全，500 词也收。
    if spec["branch"] == "scene" and not 500 <= w <= 2200:
        errs.append(f"scene 词数 {w} 超出 500–2200")
    if spec["branch"] == "short" and not 150 <= w <= 700:
        errs.append(f"short 词数 {w} 超出 150–700")
    return errs


def main() -> int:
    dry = "--check" in sys.argv
    problems = 0
    for s in SPECS:
        errs = check(s)
        w, n = len(s["raw"].split()), len(paras_of(s["raw"]))
        print(f"{s['id']:<20} {s['branch']:<6} {n:>2} 段 {w:>4} 词  {'OK' if not errs else 'FAIL'}")
        for e in errs:
            print("   ✗", e)
        problems += len(errs)
    if problems:
        print(f"\n{problems} 项不合格，未写盘")
        return 1
    if dry:
        print("\n干跑通过（未写盘）")
        return 0

    # seeds_extra：按 id 幂等更新/追加
    p = os.path.join(PRESETS, "seeds_extra.json")
    doc = json.load(open(p, encoding="utf-8"))
    seeds = doc["seeds"]
    idx = {s["id"]: i for i, s in enumerate(seeds)}
    added = 0
    for s in SPECS:
        rec = {
            "id": s["id"], "file": "", "title": s["title"], "zh": s["zh"],
            "character": "", "recommend_char": "", "owner_char": "",
            "words": len(s["raw"].split()), "paras": len(paras_of(s["raw"])),
            "sections": {}, "extra": "",
            "raw": s["raw"], "source": "手写 · 竖屏日常 2026-12-06",
            "branch": s["branch"], "aspect": "portrait",
            "lock_palette": False, "ratio": "9:16", "workflow": "",
            "ratio_exact": True,
            # 日常/约会都是人像母题：发型段走「自然版」（不落地、不铺开）而不是巨构版
            "hair_natural": True,
        }
        if s["id"] in idx:
            seeds[idx[s["id"]]] = rec
        else:
            seeds.append(rec)
            added += 1
    json.dump(doc, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"seeds_extra: 新增 {added}，更新 {len(SPECS) - added}，共 {len(seeds)}")

    # 四本账
    fp = os.path.join(PRESETS, "motif_names_zh.json")
    d = json.load(open(fp, encoding="utf-8"))
    d.setdefault("names", {})
    for s in SPECS:
        d["names"][s["id"]] = s["zh"]
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    fp = os.path.join(PRESETS, "motif_genres.json")
    d = json.load(open(fp, encoding="utf-8"))
    for s in SPECS:
        d[s["id"]] = "daily"
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    fp = os.path.join(PRESETS, "motif_series.json")
    d = json.load(open(fp, encoding="utf-8"))
    for s in SPECS:
        d[s["id"]] = s.get("series", SERIES_KEY)   # 每个 spec 可自带 series（约会批次用 date9）
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    fp = os.path.join(PRESETS, "motif_aspects.json")
    d = json.load(open(fp, encoding="utf-8"))
    d.setdefault("aspects", {})
    for s in SPECS:
        d["aspects"][s["id"]] = "portrait"
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # 入库批次：panel 的「✦ 新增V2（N）」chip 只认 batch == "v2"；
    # added 只负责 NEW 角标（added_count 的口径已收敛为「只算非 v2」，不会重复计数）。
    fp = os.path.join(PRESETS, "motif_added.json")
    d = json.load(open(fp, encoding="utf-8"))
    for s in SPECS:
        d[s["id"]] = ADDED_DATE
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    # ⚠ motif_batch.json 是 {"_note":…, "values":{id:batch}} 结构，不能直接当扁平表写
    fp = os.path.join(PRESETS, "motif_batch.json")
    d = json.load(open(fp, encoding="utf-8"))
    d.setdefault("values", {})
    for s in SPECS:
        d["values"][s["id"]] = BATCH_KEY
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print("七本账已写：names / genres / series / aspects / added / batch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
