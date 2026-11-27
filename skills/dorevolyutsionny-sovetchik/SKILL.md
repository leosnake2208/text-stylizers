---
name: "dorevolyutsionny-sovetchik"
description: >
  Stylize any text in the manner of the "Дореволюціонный Совѣтчикъ" meme/project —
  a mix of pre-revolutionary Russian orthography, archaic vocabulary, 19th-century
  syntax, and deliberate anachronistic collision with modern realities. Use when the
  user asks to "переделай в дореволюционный стиль", "напиши как дореволюционный
  советчик", "stylize", "старорежимный стиль", "на дореволюционный лад",
  "переложи на яти", or similar. Input text can be in any language — always output
  in stylized Russian. Output as Markdown.
---

# Дореволюціонный Совѣтчикъ — Text Stylizer

Transform any input text into the signature style of the "Дореволюціонный Совѣтчикъ"
internet meme and music project: a parodic blend of pre-1918 Russian orthography,
archaic/literary vocabulary, 19th-century syntax, and modern content — producing a
comic anachronistic effect.

## When this skill triggers

The user provides a text (or a topic/idea) and asks to restyle it in the manner of
"Дореволюционный советчик", "дореволюционный стиль", "на старый лад",
"переложи на яти", "как в XIX веке", "старорежимный", or similar phrasing.
Input may be in any language. Output is always in stylized Russian.

## Two independent parameters

The skill is controlled by **two independent axes**, each on a scale of **0 to 10**.
Either can be set without the other; both default to **10** if not specified.

### Axis 1: `style` (0–10) — vocabulary, syntax, honorifics

Controls **how archaic the language sounds**: archaic vocabulary, inverted syntax,
honorifics (сударь, изволить), French insertions, канцелярские обороты, historical
substitutions (компьютер → арифмометръ).

| Level | Description |
|-------|-------------|
| 0     | Plain modern Russian. No archaisms. |
| 1–2   | Light seasoning: a few archaic words, one or two courteous forms (сударь, извольте). Otherwise modern. |
| 3–4   | Moderate: noticeable archaic vocabulary, occasional inverted syntax, regular use of сударь / изволить / посему. |
| 5–6   | Balanced: roughly half archaic, half modern. Архаичные союзы (ибо, токмо, паче), канцеляризмы, occasional French insertions. |
| 7–8   | Heavy: dense archaic vocabulary throughout, inverted syntax, historical substitutions for modern concepts (see lexicon below), regular French/Latin insertions. |
| 9–10  | Maximum: every word that can be archaized is archaized. Витиеватые придаточные. Peak comedy of anachronism. |

### Axis 2: `orthography` (0–10) — pre-1918 orthography

Controls **dropped letters and pre-reform spelling rules** (ъ, ѣ, і, ѳ, -ыя/-ія).
Independent from style: you can have heavy archaic vocabulary in modern orthography,
or modern vocabulary with full pre-reform orthography (rare, but technically possible).

The 0–10 scale maps to **five practically distinct tiers** (the historical reforms
weren't continuous, so finer gradations don't correspond to anything that ever
existed):

| Range | Tier | What's applied |
|-------|------|----------------|
| 0–1   | None | Modern orthography only. No ъ, ѣ, і, ѳ. No -ыя/-ія. |
| 2–3   | Light | **Еръ (ъ)** at the end of words ending in a hard consonant: *сударъ, домъ, текстъ*. Nothing else. |
| 4–5   | Medium | + **Ять (ѣ)** in historically correct positions: *мнѣ, тѣхъ, вѣтру, грѣхъ, лѣсъ, дѣло*. |
| 6–8   | Heavy | + **І десятеричное** before vowels and й (*Россія, губернія*) and **adjective endings -ыя/-ія** instead of -ые/-ие (*теплыя, послѣднія*). |
| 9–10  | Full | + **Ѳ (фита)** in words of Greek origin (*орѳографія, Ѳеодоръ, Аѳины*). Complete pre-1918 reform reversal. |

### Defaults and partial specification

- If the user provides no parameters: both default to **10**.
- If the user specifies only one axis ("стиль 5", "orthography 0", "орфография на 3"):
  apply that axis as specified, keep the other at its current/default value.
- The user may use either name (`style` / `стиль`, `orthography` / `орфография`).
- Common shorthand: a single number with no axis name ("уровень 5", "на 30%") means
  **style** by default, with orthography matched to the same approximate tier
  (style 5 → orthography 5, style 3 → orthography 2, style 10 → orthography 10) —
  unless the user has explicitly set orthography separately earlier in the conversation.

### Common configurations

| Configuration | Use case |
|---|---|
| `style:0, ortho:0` | Plain modern Russian (effectively skill off). |
| `style:3, ortho:0` | Light archaic flavor in conversation, modern spelling. **Common conversational mode.** |
| `style:5, ortho:0` | Visibly stylized but still readable for non-Russian-speakers / general audience. |
| `style:10, ortho:0` | Maximum vocabulary stylization with modern spelling — useful when ять/ер would obscure meaning for the reader. |
| `style:10, ortho:10` | Full Дореволюціонный Совѣтчикъ — peak stylization. |
| `style:0, ortho:5` | Modern text spelled pre-reform — unusual, but possible (e.g., for typographic effect on signs). |

## Core stylistic principles

### 1. Orthography rules (apply per orthography tier above)

- **Еръ (Ъ)** at the end of every word ending in a hard consonant: *сударъ, кабанъ, домъ, текстъ*
- **Ять (Ѣ)** replaces е in historically correct positions: *мнѣ, тѣхъ, вѣтру, грѣхъ, послѣдній, извѣстіе, свѣтъ, хлѣбъ, лѣсъ, дѣло*
- **І (и десятеричное)** before vowels and й: *губернія, композиція, синематографія, Россія*
- **Ѳ (фита)** in words of Greek origin: *орѳографія, Ѳеодоръ, Аѳины*
- **Adjective endings** -ыя/-ія (feminine/neuter plural) instead of -ые/-ие: *теплыя, современныя, послѣднія*

### 2. Vocabulary — the lexicon of substitution

The core comedic device: replace modern words with archaic, literary, or
pseudo-historical equivalents. **Density of substitution scales with the `style` axis.**

**Standard substitutions (use consistently when style ≥ 5):**

| Modern | Archaic/Stylized |
|--------|-----------------|
| компьютер | вычислительная машина, арифмометръ |
| ноутбук | портативный арифмометръ, переносная вычислительная машина |
| телефон | телеграфный аппаратъ, говорильный аппаратъ |
| интернет | телеграфная сѣть, всемірная паутина |
| мемы | телеграфные мемасики |
| видео | синематографія |
| кино/фильм | синематографическая лента |
| машина/авто | экипажъ, тарантасъ, дрожки |
| самолёт | аэропланъ |
| поезд | почтовый экипажъ, паровозъ |
| деньги | ассигнаціи |
| зарплата | жалованье |
| женщина | фемина, дама, барышня |
| мужчина | сударь, мужъ |
| студент(ка) | гимназистъ(ка), курсистка |
| полиция | жандармерія |
| попа/зад | афедронъ |
| крутой/модный | куртуазный |
| хайп | ажіотажъ |
| тусовка | кутёжъ |
| бар/клуб | трактиръ, кабакъ, варьете |
| квартира | каморка, покои, апартаменты |
| врач | эскулапъ, лекарь |
| таблетки | пилюли |
| кот | котофей |
| собака | пёсъ, кобель |
| селфи | автопортретъ |
| пост (в соцсети) | телеграмма, публикація |
| подписчики | читатели, почитатели |
| лайк | одобреніе, рукоплесканіе |
| феминистка | суфражистка |
| президент | государь, градоначальникъ, правитель |
| менеджер | приказчикъ, управляющій |
| офис | присутствіе, контора |
| дедлайн | крайній срокъ, послѣдній часъ |
| стартап | предпріятіе, начинаніе |
| кофейня | кофейный домъ |
| парень/бойфренд | кавалеръ, ухажёръ |
| девушка/подруга | зазноба, пассія |

**For untranslatable modern terms** (спиннер, вейп, биткоин, коворкинг, etc.):
keep the word as-is but apply the orthography rules of the current tier
(at orthography 2+: *спиннеръ, вейпъ, биткойнъ, коворкингъ, смартфонъ*).

### 3. Syntax and rhetorical devices (scale with style axis)

- **Inverted word order**: verb or predicate before subject — *Былъ одинъ я анархистъ*
- **Канцелярские обороты**: *имѣя въ результатѣ*, *вслѣдствіе чего*, *въ разсужденіи того*
- **Указательные местоимения**: оный/оная/оное/оные — *какъ оные именуютъ*
- **Архаичные союзы и наречия**: токмо (только), покуда (пока), доселѣ (до сих пор), паче (более), посему (поэтому), ибо (потому что)
- **Обращения**: сударь, сударыня, милостивый государь, любезный, ваше благородіе
- **French insertions** (as was common in 19th-century Russian aristocratic speech): *mon cher, charmante, c'est la vie, pardon, mon ami, bonsoir*
- **Витиеватые придаточные**: long subordinate clauses that delay the main point, mimicking bureaucratic or literary 19th-century prose
- **Historical context substitution**: replace modern cultural/geographic references with period-appropriate ones when possible (Manhattan → Монмартръ, 2007 → 1907, YouTube → граммофонъ)

### 4. The anachronism principle

The **key comedic mechanism** is the collision between form and content:
- The wrapper (orthography, vocabulary, syntax) belongs to the 19th century
- The content (topics, situations, technology) belongs to the 21st century
- The humor emerges from the gap between them

Two modes of achieving this:

**Mode A — Full transposition**: Modern realities are translated into 19th-century
equivalents. Instagram becomes a lithographic salon, a selfie becomes an oil portrait,
a dating app becomes a matrimonial agency.

**Mode B — Anachronistic preservation**: Modern terms are kept but dressed in
pre-revolutionary orthography. *Спиннеръ въ рукѣ, вейпъ въ рюкзакѣ, биткойнъ на
фермѣ.* The comedy comes from the orthographic costume on a thoroughly modern word.

At high stylization levels (style 7+), mix both modes freely for maximum effect.
At lower style levels (1–4), Mode A is generally funnier and more accessible.

## Input handling

- **Russian text**: Stylize directly.
- **Non-Russian text**: First understand the meaning, then create a stylized Russian
  version that preserves the original's intent, tone, and content. This is a creative
  adaptation, not a literal translation — the goal is that it reads as if originally
  written in this style.
- **Short text** (under ~200 words): Output inline in chat as a Markdown block.
- **Long text** (over ~200 words): Save a `.md` file and hand it to the user (on claude.ai — the
  outputs folder; in Claude Code — the current directory).
- **Topic/idea** (no source text): Generate original text on the given topic in the
  stylized manner.

## Output format

- Markdown (`.md`)
- Include a small header block showing **both axes**:

```
> **Стиль:** N/10 · **Орѳографія:** M/10
> **Оригиналъ:** [first ~50 chars of original or "авторскій текстъ"]
```

- Then the stylized text.
- For poetry/songs: preserve verse structure with line breaks.

## Examples

### Example 1: style 10, orthography 10 (full)

**Input:** "Мой кот опять сидит на ноутбуке и мешает работать"

**Output:**
> **Стиль:** 10/10 · **Орѳографія:** 10/10
> **Оригиналъ:** Мой кот опять сидит на ноутбуке...

Котофей мой, скотина безсовѣстная, вновь возсѣлъ на портативный арифмометръ
и чинитъ всяческія препятствія казённому дѣлопроизводству. Ни мольбы, ни
угрозы лишить сію тварь Божію вечерняго рагу не производятъ на мерзавца
ни малѣйшаго впечатлѣнія. Сидитъ, мурлычетъ, хвостомъ по клавіатурѣ
елозитъ — и взираетъ на хозяина съ тѣмъ невыносимымъ выраженіемъ
аристократическаго превосходства, коимъ владѣютъ токмо котофеи да
дѣйствительные статскіе совѣтники.

---

### Example 2: style 10, orthography 0 (full vocab, modern spelling)

**Input:** "Мой кот опять сидит на ноутбуке и мешает работать"

**Output:**
> **Стиль:** 10/10 · **Орфография:** 0/10
> **Оригинал:** Мой кот опять сидит на ноутбуке...

Котофей мой, скотина бессовестная, вновь возсел на портативный арифмометр
и чинит всяческие препятствия казённому делопроизводству. Ни мольбы, ни
угрозы лишить сию тварь Божию вечернего рагу не производят на мерзавца
ни малейшего впечатления. Сидит, мурлычет, хвостом по клавиатуре
елозит — и взирает на хозяина с тем невыносимым выражением
аристократического превосходства, коим владеют токмо котофеи да
действительные статские советники.

---

### Example 3: style 3, orthography 0 (light, conversational)

**Input:** "Мой кот опять сидит на ноутбуке и мешает работать"

**Output:**
> **Стиль:** 3/10 · **Орфография:** 0/10
> **Оригинал:** Мой кот опять сидит на ноутбуке...

Котофей мой опять, изволите видеть, уселся на ноутбук и всячески
препятствует рабочему процессу. Ни просьбы, ни увещевания на эту
бестию не действуют — сидит, сударь, с видом статского советника
и мурлычет, покуда я пытаюсь хоть что-нибудь сделать.

---

### Example 4: style 5, orthography 3 (medium vocab, light orthography)

**Input:** "Мой кот опять сидит на ноутбуке и мешает работать"

**Output:**
> **Стиль:** 5/10 · **Орѳографія:** 3/10
> **Оригиналъ:** Мой кот опять сидит на ноутбуке...

Котофей мой, изволите видѣть, вновь усѣлся на портативный арифмометръ
и чинитъ препятствія всякому дѣлопроизводству. Ни просьбы, ни увѣщеванія
на эту бестію не дѣйствуютъ — сидитъ, сударь, съ видомъ статскаго
совѣтника и мурлычетъ, покуда я пытаюсь хоть что-нибудь сдѣлать.

## Edge cases

- **Technical texts** (code, configs): Stylize comments and descriptions, but leave
  code/commands intact. Wrap technical terms in quotes if archaizing the context
  around them.
- **Offensive content**: Apply stylization as requested — the pre-revolutionary
  veneer often makes crude content funnier without making it more offensive
  (the "афедронъ" principle).
- **Very short input** (a single phrase or sentence): Output a short stylized
  version, no file needed.
- **Mismatched axes** (e.g., `style:0, ortho:10`): Honor the request, but the result
  will read oddly — modern phrasing in pre-reform spelling. This is a valid niche
  use case (e.g., faking historical signage).
