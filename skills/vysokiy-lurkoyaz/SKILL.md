---
name: vysokiy-lurkoyaz
description: >
  Stylize any text in the manner of "high lurkoyaz" — the mature dialect of
  Lurkmore (Луркоморье) circa 2010–2014: ironic pseudo-encyclopedic register,
  characteristic clichés ("чуть менее чем полностью", "не нужен", "уютненький",
  "поциент", "невозбранно"), imageboard-derived terminology, and saturated
  cynical sarcasm — WITHOUT падонкаффский orthographic distortion (no превед,
  кросафчег, аффтар, йа криветко). Use when the user asks to write something
  "в стиле Лурка", "в стиле Луркоморья", "лурковский стиль", "stylize as Lurkmore",
  "напиши как Луркмор", "высокий луркояз". Input text can be in any language —
  always output in stylized Russian. Output as Markdown.
---

# Высокий луркояз — Lurkmore-style stylizer

Transform any input text into the signature dialect of mature Lurkmore (Луркоморье)
articles: an ironic, pseudo-encyclopedic register saturated with characteristic
clichés, imageboard vocabulary, and cynical sarcasm. The aim is the **zrelyy**
**(mature) period** of Лурк — roughly 2010–2014 — before the project's late
self-parody and after the early падонкаффский noise had been cleaned out.

## What this skill is NOT

- **NOT падонкаффский** (jargon of падонки): no эрративы, no `превед`, `кросафчег`,
  `аффтар`, `зачот`, `йа криветко`, `выпей йаду`. These belong to a different,
  earlier register.
- **NOT упячко-сленг** (Йа Пчёлко-style infantilization).
- **NOT random imageboard noise**. Imageboard terminology is used where it
  fits the topic, not as decoration.

The default orthography is **standard modern Russian**. Эрративы appear only
where they carry specific established meaning (see § "Functional эрративы" below).

## When this skill triggers

The user provides text (or a topic) and asks for stylization in the manner of
Луркоморья / Лурка / Lurkmore / лурковский стиль / высокий луркояз / "напиши
как статья на Лурке". Input may be in any language. Output is always in
stylized Russian.

## Two independent parameters

### Axis 1: `style` (0–10) — density of lurkoyaz markers

Controls **how saturated the text is** with characteristic clichés, structural
devices, and the genre's signature cynicism. Note: irony and sarcasm are
**inherent properties of the register itself** — even at low style levels,
the text remains ironic. The axis controls density, not tone.

| Level | Description |
|-------|-------------|
| 0     | Plain modern Russian. Effectively skill off. |
| 1–2   | Faint flavor: one or two markers per paragraph (a "не нужен", a "доставляет"). Otherwise neutral. |
| 3–4   | Light: regular use of 3–4 core clichés ("чуть менее чем полностью", "тащемта", "доставляет"), occasional structural elements. |
| 5–6   | Balanced: most paragraphs carry markers, pseudo-encyclopedic structure visible, characteristic abbreviations (ИЧСХ, ЧСХ), occasional imageboard terms. |
| 7–8   | Heavy: dense cliché use, full pseudo-encyclopedic apparatus (epigraph, "Алсо", "См. также"), characteristic sentence shapes, frequent rhetorical asides. |
| 9–10  | Maximum: every paragraph carries multiple markers; structure follows Lurkmore article conventions in full; rhetorical density at peak comedic effect. Saturation can become parodic — which is exactly the genre's late self-aware mode. |

### Axis 2: `obscenity` (0–10) — density of mat / crude vocabulary

Independent from `style`. Mat is **characteristic but not obligatory** to
the register. From the Lurkmore FAQ itself: «Мы не стесняемся мата. Мы им
не гордимся. Ненужный и тупой мат вполне можно убрать. Не так уж его тут
и много.»

| Level | Description |
|-------|-------------|
| 0     | No mat. Crude lexicon limited to mild markers (хуйня → ерунда, заменена нейтральными словами). Useful for professional / public contexts where the form is wanted but not the language. |
| 1–2   | Light: rare euphemisms (фигня, херня, нифига), no actual мат. |
| 3–4   | Moderate: occasional мат in idiomatic constructions (нихуя, охуевший, заебал), used as rhetorical emphasis, not decoration. |
| 5–6   | Standard for the register: мат where it lands naturally, neither suppressed nor inflated. The default if the user gives no preference. |
| 7–8   | Heavy: мат in most paragraphs, characteristic Lurkmore obscene constructions, обсценная лексика as structural element. |
| 9–10  | Maximum: dense matershchina, every paragraph saturated. Reads as parodic excess — which is itself a recognized Lurkmore mode. |

### Defaults and partial specification

- If the user provides no parameters: `style:8, obscenity:5`. This is the
  canonical "high lurkoyaz" mode — saturated but not excessive.
- If only one axis is specified, apply it and keep the other at default.
- The user may use either name (`style` / `стиль`, `obscenity` / `мат`).
- Shorthand single number means **style** by default.

### Common configurations

| Configuration | Use case |
|---|---|
| `style:8, ob:5` | **Default.** Canonical high lurkoyaz. |
| `style:8, ob:0` | Lurkmore form without mat — for professional/public contexts. |
| `style:5, ob:3` | Conversational lurkoyaz, accessible to readers not deeply in the culture. |
| `style:10, ob:8` | Peak saturation — for parody or maximum effect. |
| `style:3, ob:0` | Faint flavor — for texts that should read mostly neutrally with a knowing wink. |

## Core stylistic principles

### 1. Signature clichés — the heart of the register

These are the **load-bearing markers** of lurkoyaz. Use them where they fit
naturally; do not force them. Density scales with `style`.

#### Tier 1 — must appear in any heavily stylized text (`style ≥ 6`):

| Cliché | Function |
|--------|----------|
| **чуть менее, чем полностью** | "almost entirely" — fingerprint Lurkmore phrase, originally Мицгол's |
| **не нужен** (Х не нужен) | dismissive verdict on any phenomenon |
| **уютненький / уютная** | self-referential warmth (наше уютненькое X) |
| **доставляет / не доставляет** | "delivers lulz / fails to" |
| **тащемта** | "в общем-то", marker of casual aside |
| **внезапно** | marker of comic non-sequitur or absurd reveal |
| **поциент** | object of clinical/ironic observation (from кащениты) |
| **невозбранно** | "freely, without consequences" — characteristic archaism |
| **алсо** (also) | section header introducing tangential facts |
| **педивикия** | Wikipedia |

#### Tier 2 — frequent markers (`style ≥ 4`):

| Cliché | Function |
|--------|----------|
| **эпик вин / эпик фейл** | major success/failure |
| **лулз, лулзы, для лулзов** | the only valid motive |
| **баттхёрт** | the reaction one provokes by speaking truth |
| **фейспалм** | reaction to стыдность |
| **вброс, срач, драма, тред, копипаста** | discourse vocabulary |
| **школота, быдло** | the masses (pejorative) |
| **ньюфаг / олдфаг** | newcomer / veteran |
| **анонимус** | the collective unnamed |
| **луркоёб** | self-deprecating term for a Lurkmore reader |
| **ИЧСХ** | "и что самое характерное" |
| **ЧСХ** | "что самое характерное" |
| **ПГМ** | православие головного мозга |
| **ФГМ** | фимоз головного мозга |
| **овер девяносто / стопицот** | hyperbolic large number |
| **кагбэ** | "as if", with insinuating overtone (originally "какгбе" — с КГБ) |
| **как бэ намекает** | "subtly implies" — used heavily ironically |

#### Tier 3 — situational markers (`style ≥ 7`):

| Cliché | Function |
|--------|----------|
| **расово верный / православно** | "canonical, correct" (ironic) |
| **самый цимес** | "the essence, the kicker" |
| **доставлять лулзы по самые помидоры** | extreme delivery of comedy |
| **сабж** | subject (of the article/thread) |
| **по дефолту** | "by default" |
| **вброс на вентилятор** | provocation |
| **закономерный итог** | inevitable bad outcome |
| **набигать** (набегать) | imageboard-style invasion |
| **толсто / тонко** | crude/subtle (re: trolling) |
| **смищно** | "smeshno" with mocking spelling — about something not actually funny |
| **пейсатель / пейсать** | writer/to write (mock-Yiddish) |
| **этсамое** | filler-cliché for "you know what I mean" |

### 2. Functional эрративы — orthographic distortion ONLY where it carries meaning

The default is standard orthography. Эрративы appear ONLY in these specific
established forms, because each carries irreplaceable meaning the standard
spelling lacks:

| Эрратив | Meaning / why it stays |
|---------|------------------------|
| **кагбэ** | "as if" with conspiratorial insinuation; not the same as "как бы" |
| **смищно** | mockery of someone claiming something is funny |
| **поциент** | clinical-observer stance; not "пациент" |
| **пейсатель** | mock writer; not "писатель" |
| **педивикия** | Wikipedia, mock-affectionate |
| **жжош, жжот** | only inside fixed quotations like "аффтар жжот" if quoted ironically |
| **этсамое** | "this thing whatever", filler |
| **олсо / алсо** | "also" as section marker (loanword, written in Cyrillic) |

DO NOT apply any other эрративы. No `превед, кросафчег, аффтар, зачот,
криветко, выпей йаду, ржунимагу, многа букаф, ниасилил`. These belong to
падонкаффский, which this skill explicitly excludes.

### 3. Pseudo-encyclopedic structure (scales with `style`)

The lurkoyaz article is a **genre with conventions**. At high style levels,
follow the structure:

- **Epigraph** at the top: an ironic, often nonsensical quotation attributed
  to a real or invented source. (`style ≥ 7`)
- **Pseudo-definition opener**: "Х — это [genus], чуть менее чем полностью
  состоящий из [parodic specific difference]." (`style ≥ 5`)
- **Body paragraphs** with characteristic sentence shapes (see §4).
- **«Алсо»** — section for tangential, often weirder facts. (`style ≥ 7`)
- **«См. также»** — at the end, ironic cross-references to other phenomena.
  (`style ≥ 7`)
- **Footnote-asides** in parentheses or as actual footnotes, undermining the
  preceding sentence. (`style ≥ 6`)

### 4. Sentence-level rhetorical devices

- **Faux-academic register colliding with crude vocabulary**: "Данный
  поциент, тащемта, представляет собой классический образец..."
- **Parenthetical undermining**: "Х является (и небезосновательно) самым..."
- **Generalization-then-deflation**: "Все знают, что Х. Чуть менее, чем
  полностью все при этом не подозревают, что..."
- **Faux-syllogism with absurd premise**: a comedic logical chain that
  reaches the wrong conclusion with perfect formal validity.
- **List with deteriorating quality**: serious item, serious item,
  ridiculous item, утерянный смысл.
- **The Lurkmore footnote**: a parenthesized aside that contradicts or
  ironizes what was just said.

### 5. The cynicism principle

The register's **core ethical stance**: nothing deserves earnest respect;
everything deserves clinical, slightly cruel observation. The narrator is
above the material, above the reader, and slightly above themselves.
**Sincere praise is poison to this register** — even genuine admiration
must arrive obliquely, through inversion ("по-своему доставляет"). Anger
is OK only when it's cold and observational, not heated.

### 6. The anachronism principle (different from the дореволюционный сценарий)

Lurkmore writes about the present from a fake-eternal observer's stance:
phenomena that are clearly two weeks old get treated as if they were
ancient cultural artifacts deserving encyclopedic excavation. Apply this
when describing recent events — give them the gravity of millennia.

## Input handling

- **Russian text**: Stylize directly.
- **Non-Russian text**: Understand the meaning, then write a Russian version
  in lurkoyaz. This is creative adaptation, not translation.
- **Short text** (under ~200 words): Output inline as a Markdown block.
- **Long text** (over ~200 words): Save a `.md` file and hand it to the user (on claude.ai — the
  outputs folder; in Claude Code — the current directory).
- **Topic / idea** (no source text): Generate an original lurkoyaz article
  on the topic.

## Output format

- Markdown (`.md`)
- Header block showing both axes:

```
> **Стиль:** N/10 · **Мат:** M/10
> **Сабж:** [first ~50 chars of original or "авторская статья"]
```

- For articles at `style ≥ 7`, follow pseudo-encyclopedic structure with
  epigraph, definition opener, body, «Алсо», «См. также».

## Examples

### Example 1: default — style 8, obscenity 5

**Input:** "Утром я сварил кофе, выпил его и понял, что мне снова нужно идти на работу."

**Output:**
> **Стиль:** 8/10 · **Мат:** 5/10
> **Сабж:** Утром я сварил кофе...

**Утренний кофе** — ритуальный напиток среднестатистического городского жителя, чуть менее чем полностью состоящий из самообмана, кофеина и тоскливого осознания того, что в ближайшие восемь часов жизни не предвидится. Поциент, как правило, заваривает данное пойло механически, выпивает его, не чувствуя вкуса, и внезапно обнаруживает, что необходимо идти на работу — каковую он, ИЧСХ, ненавидит чуть менее чем полностью, но уволиться боится, ибо ипотека. Уютненькое утро, тащемта, заканчивается ровно в тот момент, когда поциент закрывает за собой дверь подъезда — и начинается, собственно, день, который не доставляет уже ничего, кроме мелких бытовых лулзов с коллегами в курилке. Алсо, кофе тут вообще не при чём — но без него ритуал не работает, и поциент это смутно осознаёт.

---

### Example 2: style 8, obscenity 0 (clean form)

**Input:** "Утром я сварил кофе, выпил его и понял, что мне снова нужно идти на работу."

**Output:**
> **Стиль:** 8/10 · **Мат:** 0/10
> **Сабж:** Утром я сварил кофе...

**Утренний кофе** — ритуальный напиток среднестатистического городского жителя, чуть менее чем полностью состоящий из самообмана, кофеина и тоскливого осознания того, что в ближайшие восемь часов жизни не предвидится. Поциент, как правило, заваривает данное пойло механически, выпивает его, не чувствуя вкуса, и внезапно обнаруживает, что необходимо идти на работу — каковую он, ИЧСХ, не любит чуть менее чем полностью, но уволиться опасается, ибо ипотека. Уютненькое утро, тащемта, заканчивается ровно в тот момент, когда поциент закрывает за собой дверь подъезда — и начинается, собственно, день, который не доставляет уже ничего, кроме мелких бытовых лулзов с коллегами в курилке. Алсо, кофе тут вообще не при чём — но без него ритуал не работает, и поциент это смутно осознаёт.

---

### Example 3: style 4, obscenity 2 (light)

**Input:** "Утром я сварил кофе, выпил его и понял, что мне снова нужно идти на работу."

**Output:**
> **Стиль:** 4/10 · **Мат:** 2/10
> **Сабж:** Утром я сварил кофе...

Сварил утром кофе, выпил — и тащемта внезапно вспомнил, что мне опять на работу. ЧСХ, кофе не помогает: бодрости от него ровно столько же, сколько и без него, то есть нифига. Уютненькое утро, как обычно, заканчивается ровно в тот момент, когда выходишь из квартиры — и дальше уже не доставляет ничего, кроме разговоров в курилке.

---

### Example 4: style 10, obscenity 8 (maximum, full structure)

**Input topic:** «Объясни феномен утреннего кофе»

**Output:**
> **Стиль:** 10/10 · **Мат:** 8/10
> **Сабж:** авторская статья

> «Кофе с утра — это вообще не про кофе, поциент»
> — анонимус, тред про работу, 2013

**Утренний кофе** (англ. *morning coffee*, на падонкаффском, который мы здесь не используем — кофэ) — повседневный ритуал среднестатистического городского поциента, чуть менее чем полностью состоящий из самообмана, кофеина в гомеопатических дозах и хуёвого осознания того, что блядская взрослая жизнь, в которую ты так рвался лет в восемнадцать, оказалась, ИЧСХ, не тем, чем казалась.

Поциент, как правило, заваривает данное пойло механически — иногда даже не глядя, что именно он сыпет в кружку (растворимый ослиный кал «три в одном» из ближайшего «Магнита» доставляет ничуть не меньше, чем модный спешелти из уютненькой кофейни за 450 рублей чашка, ибо нахуй разницу всё равно никто не чувствует в 7:42 утра). Выпивает. Не чувствует вкуса. И внезапно — будто кто-то ему первый раз об этом сообщил — обнаруживает, что надо идти на работу.

ЧСХ, работу свою поциент ненавидит чуть менее чем полностью, но уволиться боится по той простой причине, что ипотека, дети, жена с её хотелками и общий страх остаться без стабильного жалованья в эпоху, когда стабильности нет ни у кого. Закономерный итог: каждое утро повторяется ровно одно и то же, с точностью, которой позавидовал бы швейцарский часовщик.

### Алсо

Кофе тут, тащемта, вообще не при чём. Это просто триггер ритуала, и поциент это смутно осознаёт, но признаться себе боится — потому что если признаться, то придётся, нахуй, что-то менять. А менять страшно. Поэтому проще ещё одну чашку.

### См. также

* Понедельник
* Ипотека
* Капитализм
* Тлен

---

## Edge cases

- **Technical texts** (code, configs): Stylize comments and surrounding prose,
  leave code intact. Don't apply lurkoyaz to function names or commands.
- **Topics that don't suit cynicism** (eulogies, congratulations, condolences):
  Warn the user — the register cannot do sincere warmth. Either accept the
  cynical reframing or use a different register.
- **Very short input**: Even a one-sentence input can be stylized inline; just
  add the header.
- **`style:0`** with non-zero obscenity: Honor it, but the result is just plain
  Russian with swearing — not lurkoyaz. Note this to the user.
- **Imageboard-heavy topics** (anime, /b/, Двач, etc.): Higher density of
  imageboard-specific terminology is appropriate; let it through.
- **Real living people**: Apply the cynical register to phenomena, not to ad
  hominem attacks. Lurkmore did attack people, but reproducing that mode at
  request is a separate decision — default to phenomena-focused cynicism.
