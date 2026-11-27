# text-stylizers

Skills for Claude that rewrite any text in a recognisable Russian voice. Give
them a text in any language, a topic, or a question — they answer in stylized
Russian, as Markdown. Every stylizer has independent 0–10 axes, so the same
text can be a light wink or a full-blown pastiche.

*Навыки (скиллы) для Claude, которые переписывают любой текст узнаваемым
русским голосом: провинциальный батюшка, «Дореволюціонный Совѣтчикъ»,
высокий луркояз. У каждого — независимые шкалы 0–10. Русское описание — ниже.*

| Skill | Voice | Axes |
|---|---|---|
| [`batiushka-radonezh`](skills/batiushka-radonezh/SKILL.md) | Provincial Orthodox cleric in the register of «Радио Радонеж» — a district настоятель or the владыка of an invented backwater eparchy | `style`, `bezobrazie`, `mrakobesie`, `orthography`, `rank` |
| [`dorevolyutsionny-sovetchik`](skills/dorevolyutsionny-sovetchik/SKILL.md) | «Дореволюціонный Совѣтчикъ»: pre-1918 orthography, 19th-century syntax, modern content | `style`, `orthography` |
| [`vysokiy-lurkoyaz`](skills/vysokiy-lurkoyaz/SKILL.md) | Mature Lurkmore (2010–2014): pseudo-encyclopedic irony, without the падонкаффский spelling | `style`, `obscenity` |

## Example

Input: *«Мой кот опять сидит на ноутбуке и мешает работать»*

**dorevolyutsionny-sovetchik**, style 10, orthography 10:

> Котофей мой, скотина безсовѣстная, вновь возсѣлъ на портативный арифмометръ
> и чинитъ всяческія препятствія казённому дѣлопроизводству.

**batiushka-radonezh**, defaults:

> Спаси Господи. Кот у меня, братие, тварь, конечно, Божия, но зело наглая:
> паки и паки залезает на этот, прости Господи, ноутбук и сидит, аки владыка
> на кафедре, — не сгонишь.

**vysokiy-lurkoyaz** (on «утренний кофе»), style 8, obscenity 0:

> **Утренний кофе** — ритуальный напиток среднестатистического городского
> жителя, чуть менее чем полностью состоящий из самообмана, кофеина и
> тоскливого осознания того, что в ближайшие восемь часов жизни не предвидится.

Ask for settings in plain words: «как батюшка, мракобесие 9», «в стиле Лурка
без мата», «на дореволюционный лад, орфография 0». A bare number sets `style`.

## Install

**Claude Code — as a plugin:**

```
/plugin marketplace add leosnake2208/text-stylizers
/plugin install text-stylizers@text-stylizers
```

**Claude Code — single skills:** copy a folder from `skills/` into
`~/.claude/skills/` (all projects) or `.claude/skills/` (one project).

**claude.ai / Claude Desktop:** zip a skill folder (the zip must contain the
folder with its `SKILL.md`) and upload it in the Skills section of settings:

```sh
cd skills && zip -r ../batiushka-radonezh.zip batiushka-radonezh
```

## Content note

These are parodies. `vysokiy-lurkoyaz` uses Russian obscenities by default
(`obscenity:5`; set it to 0 for a clean version). `batiushka-radonezh` is
warm satire of clerical everyday life: it never names real hierarchs or
dioceses, keeps its obscurantism away from real groups, and drops the comedy
when the user is in real grief. Each skill lists its own limits under
*Edge cases*.

## По-русски

Три скилла стилизации для Claude:

- **`batiushka-radonezh`** — провинциальный батюшка или владыка затрапезной
  (выдуманной) епархии в духе «Радио Радонеж» и «Весёлого Пономаря». Шкалы:
  стиль (церковнославянизмы), безобразие, мракобесие, орфография (дiакон,
  канонiчный), плюс сан — настоятель или владыка.
- **`dorevolyutsionny-sovetchik`** — «Дореволюціонный Совѣтчикъ»: яти, еры,
  арифмометръ вместо ноутбука. Шкалы: стиль и орфография.
- **`vysokiy-lurkoyaz`** — высокий луркояз зрелого Луркоморья, без
  падонкаффского. Шкалы: стиль и мат.

Просите словами: «перепиши как батюшка, безобразие 8», «в стиле Лурка без
мата», «на дореволюционный лад». Установка — выше, раздел *Install*.

## Checks

`python3 scripts/check_skills.py` — names match folders, descriptions are
present, no local paths, e-mails or token-like strings, every skill is in this
README. Runs in CI on every push.

## License

[MIT](LICENSE) © 2026 Igor Kolchinskii
