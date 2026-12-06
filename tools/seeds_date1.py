# -*- coding: utf-8 -*-
"""约会 · 第一批（10 条短提示，9:16 / series=date9 / genre=daily / batch=v2）。

口径（与竖屏日常一致）：
- 画面主题重心是人物本身；约会对象**不入画**（K2 母题是单人锚点），
  情绪靠表情、姿态、手里的小物件来写，绝不提画外的人。
- 景别只取全身 / 中景 / 近景，首句写死取景范围。
- 画面外的肢体、地面、鞋一律不写。
- 不写任何媒介词，画风交给用户的 LoRA。
"""

FIRST_MEET = """Create a vertical 9:16 full-length shot featuring one young adult woman waiting on a station platform, one hand holding a small paper bag, the other lifting her hair behind her ear. Frame her from the crown of her head to her shoes.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her right of centre beneath the platform's canopy, the edge of the platform running behind her at an angle and the tracks falling away to the left. She stands with her weight on one leg, the other knee relaxed forward, body turned three-quarters toward the arriving train.

Her expression is bright and slightly nervous, lips parted, eyes lifted toward something approaching along the platform.

Detail what she is holding and wearing: the paper bag with a ribbon handle, a small watch on her wrist, a light cardigan over a dress. Keep every prop at or below her waist.

Her hair lifts a little at the ends where she has just tucked it, one section falling forward over her shoulder. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a soft cardigan over a simple dress, flat shoes, a thin bag at her side. The fabric is pale and fully opaque.

Hold the palette to platform afternoon: warm cream and pale grey on the concrete, cool steel on the tracks, soft blue from the canopy shadow, a small warm note from her skin. Approximately forty-five percent of the image is the platform, forty percent is her figure, and fifteen percent is the tracks.

Light her from the open end of the platform at frame right, so her face and the cardigan take warm light while the canopy behind her stays in cool shadow.

Render the whole frame with clean, controlled separation: crisp at her face, hands and the paper bag, softly graded across the platform and tracks.

No additional characters, no duplicate figures, no second face, no other passengers, no train visible, no readable signage, no watermark.

The final image should feel like the minute before someone arrives: a woman on a platform with a small bag, tucking her hair, watching the line."""

CAFE_WAIT = """Create a vertical 9:16 mid-shot featuring one young adult woman sitting alone at a window table in a small café, both hands around a cup she has not drunk from. Frame her from the crown of her head to mid-thigh.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her left of centre with the window behind her shoulder and the empty chair opposite her just at the frame's edge. She sits turned slightly toward the window, elbows on the table, chin resting on one hand.

Her expression is expectant and a little amused, eyes on the street outside, the small smile of someone rehearsing a greeting.

Detail the table: a cup with a thin ring of foam, a spoon on a saucer, a folded napkin, her phone face-up beside the cup. Keep everything below her chin.

Her hair falls over the shoulder nearest the window and one section rests against the cup's steam. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a soft blouse with the sleeves pushed to the elbow, a neat skirt, a light jacket over the back of her chair.

Hold the palette to café afternoon: warm cream on the wall and her blouse, honey light through the window, cool grey on the empty chair, one muted green note from a plant at the frame's edge. Approximately forty-five percent of the image is her figure and the table, thirty-five percent is the window light, and twenty percent is the room behind.

Light her from the window at frame right, low and soft, so her cheek, hands and the cup take warm light while the room falls into gentle shadow.

Render the whole frame with clean, controlled separation: crisp at her face, hands and the cup's rim, softly graded across the street beyond.

No additional characters, no duplicate figures, no second face, no one seated opposite, no readable menu, no watermark.

The final image should feel like the two minutes before a first date properly starts: a woman at a window table with both hands on a cup, watching the street."""

RAMEN = """Create a vertical 9:16 mid-shot featuring one young adult woman sitting at the counter of a small ramen shop, lifting noodles with chopsticks and laughing. Frame her from the crown of her head to mid-thigh.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her right of centre at the counter, body turned three-quarters toward the camera, the bowl in front of her and the shop's narrow kitchen behind her shoulder. She holds the chopsticks up with noodles halfway to her mouth.

Her expression is openly happy, eyes curved with a laugh, cheeks slightly flushed from the steam.

Detail the counter: a bowl with a soft-boiled egg, a spoon resting on the rim, a glass of water beaded with condensation, a paper napkin, the counter's worn wood. Keep the props close to her.

Her hair is tied back loosely and a few strands have escaped at the temple, the tail over one shoulder. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a simple blouse with the sleeves rolled, a skirt, a jacket hung on the stool behind her.

Hold the palette to ramen-shop warmth: deep amber broth, warm wood, the red of a lacquered bowl, pale cream on her blouse, and her flushed skin as the brightest note. Approximately forty percent of the image is the counter and bowl, forty-five percent is her figure, and fifteen percent is the kitchen behind.

Light her from the shop's hanging lamp above the counter, warm and close, so her face and the noodles take the light while the kitchen behind falls into amber shadow.

Render the whole frame with clean, controlled separation: crisp at her face, the chopsticks and the noodles, softly graded across the counter and the kitchen.

No additional characters, no duplicate figures, no second face, no other customers, no cook visible, no readable signage, no watermark.

The final image should feel like the best minute of a cheap dinner: a woman laughing with noodles in the air, steam curling past her face."""

SWEETS = """Create a vertical 9:16 mid-shot featuring one young adult woman at a small dessert shop, holding a spoon with a bite of cake and leaning in toward the plate. Frame her from the crown of her head to mid-thigh.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her left of centre with the table running diagonally and the shop's pastel wall behind her. She sits with one elbow on the table, the spoon lifted, her head tipped down toward the cake.

Her expression is delighted and slightly guilty, eyes on the spoon, lips just parting.

Detail the table: a slice of cake with a fork beside it, a small glass of iced tea, a paper doily, a receipt folded twice. Keep the setting soft and small.

Her hair falls forward over the shoulder and one strand crosses her cheek as she leans. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a soft blouse with a round collar, a light cardigan over it, a simple skirt.

Hold the palette to dessert-shop pastel: pale pink and cream on the wall and the cake, mint green from the tea, warm peach on her skin, one deep berry note from the jam. Approximately forty-five percent of the image is her figure and the table, thirty-five percent is the pastel wall, and twenty percent is the cake.

Light her from a window at frame right, soft and diffused, so her face is evenly lit with a gentle highlight on the spoon.

Render the whole frame with clean, controlled separation: crisp at her face, the spoon and the cake's edge, softly graded across the wall.

No additional characters, no duplicate figures, no second face, no staff, no readable menu, no watermark.

The final image should feel like a small shared indulgence: a woman leaning toward a slice of cake with a spoon, trying not to eat it too fast."""

STREET_WALK = """Create a vertical 9:16 full-length shot featuring one young adult woman walking along a covered shopping street in the late afternoon, a paper cup in one hand, her other hand swinging loose. Frame her from the crown of her head to her shoes.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her centre-left walking toward the camera at a slight angle, the arcade's shopfronts receding behind her and the tiled floor running under her feet. She is mid-step with her weight on the front leg.

Her expression is easy and bright, eyes on something just off to the side, mouth curved.

Detail the arcade: hanging signs, a display window, a paper lantern, the tiled floor with a wet patch, a bicycle parked against a pillar. Keep the shopfronts soft and unreadable.

Her hair moves with the walk, one section over the shoulder and the ends lifting. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a light trench coat open over a dress, flat shoes, a small shoulder bag. The coat's hem swings with her stride.

Hold the palette to arcade afternoon: warm amber from the lanterns, cool grey on the tiles, pale cream on her coat, one red note from a shop awning. Approximately forty-five percent of the image is the arcade, forty percent is her figure, and fifteen percent is the floor.

Light her from the open end of the arcade behind her, so a warm rim runs along her hair and coat while her face takes soft reflected light.

Render the whole frame with clean, controlled separation: crisp at her face, hands and the cup, softly graded down the arcade.

No additional characters, no duplicate figures, no second face, no other shoppers, no readable signs, no watermark.

The final image should feel like the middle of a good afternoon: a woman walking an arcade with a paper cup, mid-step, almost laughing."""

PARK_BENCH = """Create a vertical 9:16 mid-shot featuring one young adult woman sitting on a park bench in the late afternoon, one knee drawn up on the seat and an ice cream cone in her hand. Frame her from the crown of her head to mid-thigh.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her right of centre on the bench with the park's trees behind her in soft green depth and the bench's slats visible beside her hip. She sits turned slightly toward the camera, elbow on the bench's back, cone held up.

Her expression is content and a little sly, eyes on the camera for the first time, one eyebrow lifted.

Detail the bench and the moment: a canvas tote beside her, a folded jacket, the cone with a drip starting, a leaf on the seat. Keep everything at or below her shoulder.

Her hair is caught by the breeze and lifted off one shoulder, the ends bright against the trees. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a soft knit top and a light skirt, a cardigan tied around her shoulders, flat shoes.

Hold the palette to park afternoon: deep green from the trees, warm gold on her lit side, pale cream on her top, one pink note from the ice cream. Approximately forty-five percent of the image is the park behind her, forty percent is her figure, and fifteen percent is the bench.

Light her from the low sun at frame left, so her face and the cone take warm light while the trees behind hold a cool green shade.

Render the whole frame with clean, controlled separation: crisp at her face, the cone and her hand, softly blurred across the trees.

No additional characters, no duplicate figures, no second face, no other visitors, no readable signs, no watermark.

The final image should feel like being looked at and enjoying it: a woman on a bench with an ice cream, one knee up, one eyebrow raised."""

CROSSING = """Create a vertical 9:16 full-length shot featuring one young adult woman stepping off a crossing in the evening, one arm extended slightly behind her as if her hand has just been let go. Frame her from the crown of her head to her shoes.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her centre-right mid-stride with the crossing's stripes running behind her and the far pavement rising at the frame's edge. Her body is turned three-quarters, one foot forward, the trailing arm relaxed.

Her expression is laughing and turned back over her shoulder, hair swinging with the movement.

Detail the crossing: white stripes on dark asphalt, a signal post at the frame's edge, a scattering of leaves, the wet sheen of the road. Keep the background soft and the signals unreadable.

Her hair swings across her shoulder with the turn, the ends catching the street light. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a light coat open over a dress, low boots, a small bag bouncing at her hip.

Hold the palette to evening street: warm amber from the street lamps, cool blue in the asphalt's wet sheen, pale cream on her coat, one red note from the signal. Approximately forty-five percent of the image is the crossing, forty percent is her figure, and fifteen percent is the far pavement.

Light her from the street lamps behind at frame left, so a warm rim catches her hair and shoulder while her face takes soft reflected light.

Render the whole frame with clean, controlled separation: crisp at her face, hands and the coat's edge, softly graded across the crossing.

No additional characters, no duplicate figures, no second face, no other pedestrians, no readable signals, no watermark.

The final image should feel like the second after a hand slips free: a woman mid-stride on a crossing, laughing back over her shoulder."""

BOOKSTORE_DATE = """Create a vertical 9:16 mid-shot featuring one young adult woman standing in a bookstore aisle, holding a book open and turning it toward the light. Frame her from the crown of her head to mid-thigh.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her left of centre with the shelves rising behind her in soft rows and the aisle receding to the right. She stands with her weight on one leg, the book held up at chest height with both hands.

Her expression is amused and caught out, eyes lifted over the top of the book toward the camera.

Detail the aisle: tightly packed spines, a step stool, a paper bookmark on the floor, a stack of books on a low table. Keep the spines unreadable and the aisle soft.

Her hair falls over the shoulder nearest the camera and one strand rests against the book's page. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a long cardigan over a plain dress, flat shoes, a tote bag hanging from one shoulder.

Hold the palette to bookshop warmth: warm brown and oxblood spines, dusty cream on her cardigan, cool shadow between shelves, one pale window note far behind. Approximately forty-five percent of the image is the shelving, forty percent is her figure, and fifteen percent is the aisle.

Light her from a window at the far end of the aisle, so her face and the book's page take a soft rim while the shelves behind hold warm shadow.

Render the whole frame with clean, controlled separation: crisp at her face, hands and the book's edge, softly graded into the aisle.

No additional characters, no duplicate figures, no second face, no other readers, no readable titles, no watermark.

The final image should feel like being caught reading something embarrassing: a woman with a book held up, eyes just lifting over the page."""

NIGHT_MARKET = """Create a vertical 9:16 full-length shot featuring one young adult woman walking through a night market, a skewer in one hand and her other hand tucked into her coat pocket. Frame her from the crown of her head to her shoes.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her centre-left walking toward the camera, the stalls' warm lights strung behind her and the crowd reduced to soft bokeh at the frame's edges. She is mid-step, the skewer lifted near her chin.

Her expression is happy and a little dazzled, eyes narrowed against the lights, mouth open in a smile.

Detail the market: paper lanterns, a steam tray, a hanging cloth banner, a string of bulbs, the wet ground catching colour. Keep the stalls abstract, no readable prices.

Her hair reflects the lanterns as a warm sheen along its length, one section over the shoulder. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a light coat over a knit top, a skirt, flat boots, a small bag across her body.

Hold the palette to night market: warm amber and red from the lanterns, deep blue-black in the gaps, pale cream on her coat, her skin lit warm from below. Approximately forty-five percent of the image is the market lights, forty percent is her figure, and fifteen percent is the ground.

Light her from the stalls on both sides, warm and close, so her face is lit from below and her hair holds two rims of amber.

Render the whole frame with clean, controlled separation: crisp at her face, the skewer and her hand, softly scattered across the market lights.

No additional characters, no duplicate figures, no second face, no faces in the crowd, no readable signs, no watermark.

The final image should feel like the loudest, warmest part of a night out: a woman walking through lantern light with a skewer, almost laughing."""

FLOWER_GIFT = """Create a vertical 9:16 mid-shot featuring one young adult woman holding a small bunch of flowers against her chest, her face half hidden behind the blooms. Frame her from the crown of her head to mid-thigh.

The woman has waist-length, long silky very long hair, eyes, a slender figure, a flat chest and a light, airy and fully opaque simple spaghetti-strap dress. Preserve these defining features precisely.

Place her right of centre with a plain wall behind her and the flowers filling the lower left of the frame. She holds the bunch with both hands close to her collarbone, chin dipped toward the petals.

Her expression is surprised and softening, eyes just above the flowers, lips parted.

Detail the bouquet: pale peach and cream blooms, brown paper wrapping, a ribbon, a few loose petals on her sleeve. Keep the wrap's text unreadable.

Her hair falls behind the flowers and over one shoulder, a few strands catching the petals. Keep it straight and smooth, with no curls and no second hair color.

Dress her in a soft blouse with a rounded collar, a light skirt, a cardigan slipping off one shoulder.

Hold the palette to soft daylight: pale peach and cream from the blooms, warm skin tones, cool grey on the wall, one sage green note from the stems. Approximately forty-five percent of the image is her figure and the flowers, thirty-five percent is the wall, and twenty percent is her hair.

Light her from a window at frame left, soft and even, so the petals and her face hold the same gentle highlight.

Render the whole frame with clean, controlled separation: crisp at her eyes, hands and the petals' edges, softly graded across the wall.

No additional characters, no duplicate figures, no second face, no readable card text, no watermark.

The final image should feel like the second a gift is understood: a woman holding flowers to her chest, chin dipped, eyes just above the petals."""

SPECS = [
    dict(id="k2dt_first_meet", zh="站台·初见", title="", branch="short", raw=FIRST_MEET, series="date9"),
    dict(id="k2dt_cafe_wait", zh="咖啡馆·等人", title="", branch="short", raw=CAFE_WAIT, series="date9"),
    dict(id="k2dt_ramen", zh="拉面店·笑", title="", branch="short", raw=RAMEN, series="date9"),
    dict(id="k2dt_sweets", zh="甜品店·一勺", title="", branch="short", raw=SWEETS, series="date9"),
    dict(id="k2dt_street_walk", zh="商店街·并肩", title="", branch="short", raw=STREET_WALK, series="date9"),
    dict(id="k2dt_park_bench", zh="公园长椅·回头", title="", branch="short", raw=PARK_BENCH, series="date9"),
    dict(id="k2dt_crossing", zh="路口·过街", title="", branch="short", raw=CROSSING, series="date9"),
    dict(id="k2dt_bookstore_date", zh="书店·抬头", title="", branch="short", raw=BOOKSTORE_DATE, series="date9"),
    dict(id="k2dt_night_market", zh="夜市·灯下", title="", branch="short", raw=NIGHT_MARKET, series="date9"),
    dict(id="k2dt_flower_gift", zh="收花·低头", title="", branch="short", raw=FLOWER_GIFT, series="date9"),
]
