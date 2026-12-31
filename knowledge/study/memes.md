> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Expression and gesture patterns for MiraZ: anime, game chat, Asian stickers

Date: 2026-12-28. Companion data: `ideas.json` (295 faces, 324 motions).
Purpose: patterns to redraw originally. No artwork, character or catchphrase is copied. Page text was treated as data.

## 0. How to read this

- FETCHED = the page was opened through WebFetch. That tool answers through a small summarising model, so wording is reported, not byte-checked.
- SNIPPET = only a search summary was seen, not the page.
- DESIGN = my own proposal. No source backs it.
- Confidence: high = two or more independent pages, or a plain definition; medium = one page; low = snippet only, or the look is my inference.
- **Every frame count, bpm, percentage and degree in `ideas.json` is DESIGN.** I found no source that measures emote timing. Tune against the measured clips (notes not included in this pack), which are real data.
- No sticker or emote image was viewed. Where a page gives a meaning but no look, the look in `ideas.json` is DESIGN.

`ideas.json` conventions: L and R are MiraZ's own left and right arm (swapping them does not make a new motion). In faces, "one ... other ..." may be mirrored freely. `hands` holds the hand shapes. `face` always points to an existing face id.

## 1. Rules that repeat across regions

1. Eyes carry the emotion; mouth and marks tune it. Reported for kaomoji. https://en.wikipedia.org/wiki/Kaomoji (FETCHED, medium)
2. One mark has several meanings; context decides. A sweat drop can be embarrassment, dismay, confusion or relief. https://en.wikipedia.org/wiki/Manga_iconography , https://whatnerd.com/manga-iconography-explained-common-symbols (FETCHED, high)
3. The best-used stickers are readable at a glance, usable every day, and strong in character. Reported for Japan, Taiwan, Thailand and Indonesia. https://www.linecorp.com/pr/news/global/20260715/ (FETCHED, medium: the publisher sells stickers)
4. Irony comes from mismatch: a smiling mouth with unsmiling eyes. Reported for the WeChat smile. https://kawo.com/en/blog/iphone-has-3633-emojis-bbut-wechat-still-added-40-extra (FETCHED, high with section 3)
5. Rig: expressions can overwrite, add or multiply parameters, and Add/Multiply always stack. So keep eyes, brows, mouth and marks as separate layers. https://github.com/DenchiSoft/VTubeStudio/wiki/Expressions-(a.k.a.-Stickers-or-Emotes) (FETCHED, medium)

## 2. Japan: manpu, eyes, kaomoji, LINE

| Pattern | What it does | When used | Face ids | Source, status, confidence |
|---|---|---|---|---|
| Popping vein | hollow cross of 3-4 curves, on head, fist or in the air; bigger or more throbs = angrier | anger, also fighting spirit | angry_smile, angry_grit | Manga_iconography + https://www.japanesewithanime.com/2020/03/line-effects.html?m=1 FETCHED, high |
| Sweat drop | one large drop at brow or behind head; a stream when hiding something | awkward, exasperated, pressured | laugh_dry, fear_sweat_river | Manga_iconography + whatnerd FETCHED, high |
| Vertical gloom lines | lines hang from the top of head or panel, blue-grey face | dismay, fatigue, horror | fear_pale, sad_gloom | line-effects page + Manga_iconography FETCHED, high |
| Shadowed eyes | dark band hides the eyes; a grin turns it sly | deep anger, hurt, scheming | haughty_glint, laugh_evil | whatnerd + Manga_iconography FETCHED, high |
| Blank white eyes | pupils vanish; with blush = embarrassment, with lines = fear | shock | shy_white, shock_bolt | whatnerd FETCHED, medium |
| Tiny pupils | small pupil in a widened eye | shock, rage, fright | fear_shiver, shock_jaw | whatnerd FETCHED, medium |
| Spiral eyes | spirals replace irises | dizzy, overloaded | confused_swirl, shy_boil | Manga_iconography + whatnerd FETCHED, high |
| > < eyes | squeezed chevrons | nervous, embarrassed, excited | laugh_belly, pain_bump | Manga_iconography FETCHED, medium |
| Star and heart eyes | symbols fill the iris | awe at treasure; infatuation | smile_star, smile_heart | both pages FETCHED, high |
| Waterfall tears | bands or fountains from the eyes | extreme joy or sorrow, comic | sad_waterfall | both pages FETCHED, high |
| Cat mouth | w-like closed mouth, bigger eyes | mischief, false innocence | smile_catmouth, naughty_plot | both pages FETCHED, high |
| Fang at the corner | one fang breaks the lip line | feisty, mischievous | smile_fang, naughty_smirk_fang | Manga_iconography FETCHED, medium |
| Puffed cheeks with small pushed lips | cheeks round, lips a small 3 | frustration, sulk | angry_pout, shy_puff | Manga_iconography FETCHED, medium |
| Ghost from mouth | small wisp leaves the mouth | mortified, comic death | shock_soul | Manga_iconography FETCHED, medium |
| Sleep bubble | nose bubble swells with breath | asleep | sleepy_bubble | Manga_iconography + https://www.tofugu.com/japan/manga-tropes/ FETCHED, high |
| Falling over | body topples at an absurd line | punchline | motions faint_back, desk_flop | Manga_iconography + tofugu FETCHED, high |
| Jito stare | half-lidded fixed stare, sometimes one brow up; plain half lids without a target are only sleepy | judging, pouting, knowing | haughty_judge, confused_doubt | https://japanesewithanime.com/2020/01/jito-me.html FETCHED, medium |
| Looks-at-trash stare | the scornful end of the same family | contempt | haughty_trash | same page FETCHED, medium |
| Self-satisfied face | the common reading of "smug" tags | boasting | haughty_doya | https://dic.pixiv.net/a/smug SNIPPET, low |
| Upper-class laugh | hand near mouth, chin or cheek without covering it (a fan may cover), head back, one long high opening then short falling beats; free hand on hip | condescension, victory | laugh_ohoho; motion ohoho_backhand | https://remyfool.wordpress.com/2017/11/06/a-guide-on-the-noblewomans-laugh-or-how-to-ohoho/ FETCHED, medium |
| Text faces | T eyes cry, - eyes flat, ^ eyes happy, slashes blush, bow = apology, spread arms = shrug, droopy vs perky brow marks = snubbed vs confident | chat | meme_kaomoji_flat, _t, _gt, sad_droop | https://en.wikipedia.org/wiki/List_of_emoticons FETCHED, medium |
| Kaomoji themes | emotions, greetings, actions such as dancing, fighting, running; cat and "strange" sets | chat | motion groups | https://www.tofugu.com/japanese/kaomoji/ FETCHED, medium |

LINE demand:
- Agreement/OK is the most used across ages. Under 20s use crying, shock and awe. Male teens like strong anger. Thanks and requests rise from 30s, laughter in 40s, goodnight from 50s. https://creator.line.me/ja/stickermaker/tips/expression/ (FETCHED, medium)
- Japan favours small mixed feelings: slightly amused, slightly embarrassed, slightly in trouble. https://www.lycorp.co.jp/ja/story/20260717/line15th_stamp.html (FETCHED, medium). Used for smile_bitter, laugh_dry, shy_ear_red, meme_side_mouth_worry.

## 3. China: WeChat, QQ, Bilibili, panda-head stickers

| Pattern | Meaning in chat | Face ids | Source, status, confidence |
|---|---|---|---|
| Plain smile, eyes not smiling | younger users: cold, sarcastic, ends the chat. Older users: sincere | meme_polite_smile | kawo; https://flexiclasses.com/wechat-emojis/ ; https://www.travelofchina.com/wechat-stickers-emojis-2025-guide/ FETCHED, high |
| Hand over laughing face | self-mockery, embarrassed laugh, bad luck, no words | meme_facepalm | same three pages, high. "Most popular in 2019" is kawo only, medium |
| Eating melon, watching aside | enjoying drama from the sidelines | meme_melon, meme_popcorn | kawo + flexiclasses FETCHED, high |
| Side-eye dog | irony tag, just kidding | meme_doge | flexiclasses + travelofchina FETCHED, high for meaning |
| Face cracks | shock, overload, comic heartbreak | meme_crack, shock_glasses | kawo + flexiclasses FETCHED, high |
| Smile through bitterness | accepting something unwelcome | smile_bitter, meme_melting | kawo FETCHED, medium |
| Sweat smile | began as a wry smile, now awkward or passive irony | meme_sweat_smile | https://zh.moegirl.org.cn/Template:%E8%A1%A8%E6%83%85 result SNIPPET, low; travelofchina FETCHED for "awkward", medium |
| Toothy grin | warm to some, forced to others; reported most-sent QQ face for five years, 2018 data | smile_grin_wide, laugh_forced | https://news.pedaily.cn/202104/469636.shtml + travelofchina FETCHED, medium: sources differ |
| Nose pick | unimpressed | meme_nosepick (changed to a bored ear flick) | kawo + https://www.thechairmansbao.com/blog/what-do-wechat-emojis-really-mean FETCHED, high |
| Eye roll | exasperation; older users may read surprise | haughty_eyeroll | travelofchina + flexiclasses FETCHED, high |
| Slow or fake applause | sarcastic for younger users | haughty_applaud; motion slow_clap | travelofchina FETCHED, medium |
| Goodbye wave | can mean "done with you" | motion bye_backwards | kawo + flexiclasses + thechairmansbao FETCHED, high |
| Dark circles, heavy eyes | exhausted, overworked | sleepy_eyebags | kawo FETCHED, medium |
| Shy face | favour, humblebrag, deflecting praise | shy_proud, shy_poke_fingers | kawo + travelofchina FETCHED, high |
| Sly raised-brow smile (huaji) | teasing double meaning, from forum culture | meme_huaji | SNIPPET only; moegirl page returned no text. Look is DESIGN, low |
| Panda head | a simple animal head with a pasted exaggerated face plus caption | principle only | https://knowyourmeme.com/memes/chinese-panda-reaction-images-biaoqing-panda-head-熊猫人表情包 SNIPPET (403), low. Many use real people's faces, so do not trace |
| Slumped-on-sofa and mushroom-head packs | body pose and drawn-face formats | motion lie_flat (principle) | https://zh.wikipedia.org/wiki/表情包 FETCHED, medium |

Other: fist in palm = respect or thanks (travelofchina), motion fist_palm. Hand fan and long-sleeve moves: light flow = grace, force = tension, https://en.wikipedia.org/wiki/Water_sleeves (SNIPPET, low), motions sleeve_dance, fan_dance.

## 4. Thailand

| Pattern | Finding | Ids | Source, status, confidence |
|---|---|---|---|
| อิหยังวะ | Isan "what" plus a casual ending: confusion, surprise, disbelief at something odd; informal, not for elders | confused_ihyang; motion point_self_who | https://www.maneedee.com/living/what-is-i-yang-wa-slang/ + https://esan108.com/dict/view/อิหยังวะ FETCHED, high for meaning. **No page describes the face**: uneven eyes, crooked mouth and pushed-out neck are DESIGN, low |
| 555 | five reads "ha"; more fives = bigger laugh | laugh_555 | https://thesmartlocal.co.th/thai-slang-word-guide/ FETCHED + https://slang.net/meaning/555 SNIPPET, high |
| Fin, lamyai, ai-tao, pang | bliss; annoyed at slowness; gushing at cuteness; stunning | food_bliss; haughty_bored_queen; smile_tender; smile_star | thesmartlocal FETCHED, medium |
| Work stress and tiredness humour | relatable office fatigue sells in Thailand | meme_dead_inside, sleepy_dead, sleepy_coffee; motion crawl_in_frame | lycorp + linecorp FETCHED, medium (same company) |
| The more outrageous the face, the better | said by a LINE Thailand representative, 2017 | whole มีม group | https://nationthailand.com/life/30324906 FETCHED, medium, old |
| Wai | palms together with a bow | motion wai_thai | https://en.wikipedia.org/wiki/List_of_gestures FETCHED, high |
| มองบน (eye roll) | no Thai source found | haughty_eyeroll | general knowledge, low |
| Thai dance hands, Songkran water and powder | no usable description found | thai_dance, water_spray, powder_dab | general knowledge, low. Have a Thai dance reference checked before drawing thai_dance |

## 5. Korea

- Finger heart (thumb crossed with index), cheek heart (bent fingers on cheeks), fists twisting beside cheeks, chin resting on open palms with wrists touching, puffed cheeks, head tilt, pout, eye-smile. https://lingopie.com/blog/korean-aegyo/ (FETCHED, medium); finger heart also in List_of_gestures (high). Motions finger_heart, cheek_heart, bbuing, flower_chin.
- Kakao added 96 redrawn default emoticons in August 2026 after studying emotions in detail. https://www.insight.co.kr/news/182135 (SNIPPET, low)
- Dccon and "annoying-face" packs: nothing usable found. Gap.

## 6. Taiwan, Indonesia, Philippines, Vietnam

- Taiwan: clear, easy-to-read emotions; local creators about 80 % of sales; a haughty cat set is a long favourite. lycorp FETCHED, medium; https://www.taipeitimes.com/News/lang/archives/2016/07/06/2003650421 SNIPPET, low. Supports the smug cat direction (meme_smug_cat).
- Indonesia: warm, light humour for friends and family. lycorp + linecorp FETCHED, medium. smile_reassure, motion umbrella_share.
- Philippines: pointing with the lips; quick brow lift = yes or hello. https://ling-app.com/blog/filipino-gestures/ , https://www.vice.com/en/article/why-filipinos-point-mouth-explained SNIPPET, medium (several agree). Motion brow_flick_yes.
- Vietnam: no pattern found. Gap.

## 7. Streaming, VTuber, game chat

- Common emote roles: hype, laughter, sarcasm, anxiety, anime cheer. https://pcgamer.com/twitch-emotes-meanings , https://dotesports.com/culture/news/twitch-emotes-meaning-guide , https://www.streamscheme.com/resources/ayaya-meaning/ SNIPPET, medium. Several originals are photos of real people: only the role was used.
- Game sticker packs: a shocked, drooling mascot face is reported as one of the most used in one large game. https://mzh.moegirl.org.cn/en/%E6%B4%BE%E8%92%99(%E5%8E%9F%E7%A5%9E) SNIPPET, low. Only the principle "food + shock" was used.
- Melting smile: features slide down while the smile stays; heat, shame, dread, sarcasm. https://emojipedia.org/en/melting-face SNIPPET, medium. meme_melting, motion melt_floor.
- Idles: start and end variants on the same pose, and keep strong gestures rare so they do not feel robotic. https://hackmd.io/@E7FS0KeNSDGvcFXm6RDfyQ/SyKuv_HSn , https://gamesradar.com/deceptively-complex-art-doing-nothing-standing-around SNIPPET, low.
- No page listed VTuber toggle faces. The toggle set in `ideas.json` is DESIGN from the manga patterns.

## 8. Gestures

- Arms: ring overhead = correct, X = wrong, hand waving at nose = no, palm-down beckon, index horns = angry, hand behind head = bashful, pinky link = promise, palms pressing down = calm down, one clap before the face = thanks or sorry. https://www.fluentu.com/blog/japanese/japanese-gestures/ + https://skdesu.com/en/japan-communication-gestures/ FETCHED, high.
- Palm-down beckon can look like "go away" to visitors (skdesu, medium). Pair beckon_down with a clear face.
- Pointing at people reads as aggressive in Japan (fluentu, medium). Keep point_accuse and fan_point for drama or comedy.
- Tag vocabularies used to look for missing hand shapes: https://huggingface.co/toynya/wildcards/blob/main/posture.txt , https://huggingface.co/datasets/Drditone/Dynamic_prompt/blob/main/hand_gesture.txt FETCHED. Sexual and insulting entries were dropped.

## 9. Real cat signals (for ears, tail, แมว group)

Slow blink = trust. Ears sideways or back = fear, usually brief. Flat ears = defensive. Tail high with a curl = friendly; flicking = agitated or about to pounce; fluffed = warning. Kneading = content. https://en.wikipedia.org/wiki/Cat_behavior FETCHED, high. Ids cat_slowblink, cat_airplane, cat_hiss, cat_hunt; motions tail_question, knead, back_arch.

## 10. The 15 strongest meme faces to build first (my ranking)

1 confused_ihyang, 2 meme_melon, 3 meme_facepalm, 4 meme_polite_smile, 5 meme_doge, 6 meme_crack, 7 meme_melting, 8 meme_dead_inside, 9 meme_smug_cat, 10 meme_huaji, 11 haughty_judge, 12 angry_smile, 13 shock_soul, 14 laugh_ohoho, 15 haughty_applaud.

Reason: they need few new parts, read at small size, and most suit a haughty character. This is judgement, not a popularity measurement.

## 11. Gaps and failed sources

- Blocked (403) and not bypassed: umich.edu anime guide, dic.pixiv.net, knowyourmeme.com, tvtropes.org, artstation, khaosodenglish.com, fptshop.com.vn, wikiwand.com.
- Loaded without article text: zh.moegirl.org.cn, toutiao.com, bilibili.com/read, 36kr.com.
- So missing: Bilibili emote sets, QQ's own list, Dccon, Vietnamese packs, VTuber toggle lists, Thai sticker faces as pictures.
- Next best step: look at public sticker store previews by eye and note only brows, lids, mouth and timing.
- Distinctness: exact text comparison finds no pair sharing three of the four face fields. A loose keyword comparison flags about 125 pairs; I read them, changed the real near-twins and judged the rest different. That is a judgement on descriptions. Only drawn faces can prove it.
