# Layout

Tells collected from [anti-slop-design-skills](https://github.com/jhuse25/anti-slop-design-skills),
[slides_maker](https://github.com/addsumtech/slides_maker) and
[power-design](https://github.com/ItsssssJack/power-design); chart and gate ideas from
[Mck-ppt-design-skill](https://github.com/likaku/Mck-ppt-design-skill). The user's reference and
the brand override all of it.

## Pick the form from the evidence

If the reference already shows this kind of evidence, do it the way the reference does.

| The title claims | Show |
|---|---|
| Something changed over time | Line chart, last point labelled |
| One is bigger than the rest | Sorted bars, that bar in the accent color, the others grey |
| Two parts make a total or a gap | Stacked columns or a waterfall |
| One option is better | Plain table, options in rows, the pick in bold |
| Things happen in an order that matters | Dated list or simple timeline, real dates |
| Something looks or works a certain way | A real photo, screenshot or drawing of that thing |
| One number matters | The number, large, with what it's compared to |
| We should do this | The sentence itself, large. Nothing else |

If the evidence is only words, two good sentences at a readable size beat three boxes.

## Tells, and what to do instead

| Tell (lint code) | Instead |
|---|---|
| Row of identical boxes (`card-rows`) | A table if compared, a sentence if not. Once in a deck is fine |
| Icons or numbers in circles (`icon-circles`) | Delete. Keep an icon only if it's faster to read than the word |
| Colored stripe on a box, line under the title (`accent-stripe`, `title-rule`) | Delete. Use space and alignment |
| Small label over each title (`eyebrows`) | Delete, unless the template has one |
| Takeaway bar on each slide (`takeaway-strips`) | The title already says it |
| Same construction three times running (`same-slide`) | Merge them, or give the key one the full width |
| Gradients, shadows, glow (`gradient`, `effects`) | Flat theme color |
| Everything centered (`centered-text`) | Left-align to the title's edge |
| Every color used on every slide | One neutral, one brand color, and the accent only for what the title points at |
| Generic stock photo or AI picture | The company's own photo, or none |

## Things to get right
- **Edges line up.** Title, chart, table text and source share the template's left edge. Placeholders
  have about 0.1 in of inner padding, so offset text boxes and table cells to match.
- **Same place every time.** Title, source and page number never move between slides.
- **Label data directly.** Put values on the bars, and drop the legend, gridlines and value axis if
  the labels do the job. Bars start at zero.
- **Uneven on purpose.** One thing on the slide is clearly biggest. A half-empty slide is fine.
- **Accent means one thing,** and the same thing on every slide.
- **Readable.** Nothing under the brand's floor, contrast of at least 4.5:1 for text, and never
  meaning by color alone. Alt text on pictures and charts.
