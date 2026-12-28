---
name: brand-deck
description: Build or repair PowerPoint decks that follow a company's own template and read as if a colleague made them, not an AI. Asks the user for a reference of what is needed and follows it, learns the brand from the company's .pptx/.potx, writes the story and words first in a human voice, builds with native editable objects on the template's layouts, then checks the file with a script and a fresh pair of eyes. Use for "make a deck in our brand", "on-brand slides", "this deck looks AI-generated", "humanize these slides", "set up our brand for decks". Not for HTML slides or decks with no brand to follow.
argument-hint: <what the deck is for, a deck to repair, or "setup <company>">
---

# Brand deck

Request: $ARGUMENTS

A deck looks machine-made when nobody made choices: the words could belong to any company, every
slide has the same three boxes, and decoration fills the space where evidence should be. So work
in this order: **reference, facts, words, layout, checks.** Each pass removes something.

**The user supplies the reference for what is needed. You don't.** Never show, offer or build a
sample slide, sample title, mock-up, style preview or made-up company to illustrate what you mean.
The only things you show are the outline and the deck for the real request.

When rules conflict, this is the order that wins:
1. What the user says about this deck.
2. The reference they gave.
3. The company's brand: `brand.json`, the template, the written guidelines.
4. This skill.
5. General slide advice, including the design ideas in any `pptx` skill. Use a `pptx` skill for
   file mechanics only. Ignore its palettes, icon circles, dark/light "sandwich", and the rule
   that every slide needs a visual.

If the brand uses something this skill warns about (Arial, gradients, a stripe), the brand is
right. Add the lint code to `rules.allow` in `brand.json` and move on.

## 1. Get the reference, then set up the brand

If the request comes without a reference, say this and stop until they answer:

> Please send me a reference of what you need: a deck, slides or screenshots that look and read the
> way you want this one to. If you have the official template, send that too.

- Ask what they like about it if that isn't clear: the look, the wording, the structure or all three.
- Render it and look at every slide. Note how it handles titles, amount of text, charts, empty space,
  color and pictures. Your deck does the same things. Follow how it's made, and never carry over its
  facts, figures or client names.
- No reference to give? Ask them to name one past deck they were happy with. Don't fill the gap with
  a design of your own unless they tell you to go ahead without one.
- The reference and the official template disagree on color, font or logo? Ask which one wins.

Then look for `brands/<company>/brand.json`. If it is missing, or the reference is new, run this with
the reference decks as the examples (for screenshots or PDFs, leave `--examples` out and note what
you saw in the `voice` and `rules` blocks):

```bash
python3 .claude/skills/brand-deck/scripts/extract_brand.py TEMPLATE --name "Company" \
  --out brands/<company>/brand.json --examples REFERENCE.pptx
```

Read the output to the user as a short summary and settle what a script can't know:
- **Warnings.** A stock Office theme, or colors typed on slides outside the theme. Which are brand?
- `rules.accent_use`: what the strongest accent color is allowed to mean. One meaning only.
- `rules.signature`: the one thing that makes a deck recognisably theirs. Look for it in their
  decks. Don't invent one if they have none.
- `voice.sample_lines`: five to ten real sentences copied from the reference or their emails.
  `voice.sounds_like`, `never_say` and `house_terms` (what they call things).

No template at all: take colors and fonts from the written guidelines, fill in `brand.json` by hand,
and say that the layouts are yours, not the company's. Templates can be confidential, so ask before
committing one to a repository.

## 2. Get the facts

You need the audience, the decision or change the deck should cause, whether it will be
**presented or read alone**, and the raw material. Ask once, in a single message, for what is
missing, including the details only they know: what went wrong last time, who disagrees, what happens
if nobody acts.

Never make up a number, quote, customer or anecdote to sound human. Write `[NEED: what is missing,
and from whom]` on the slide and list the gaps. The lint fails while any are left.

## 3. Write the words before any slide

Read `references/writing.md`. Produce an outline and show it to the user before building:
- one line for the whole deck: *After this, [audience] will [decide/do] [what].*
- the slide titles in order, each a sentence that says something, as they would say it aloud;
- for each slide, the one piece of evidence that proves the title, and its source.

Read the titles alone. They should make the argument. Cut any slide that could be dropped without
the argument breaking. If a `humanizer` skill is installed, run it on the final copy too, but keep
numbers, quotes, commitments and house terms exactly as they are.

## 4. Build on the template

Read `references/layout.md`, then `references/build.md` for the python-pptx starting code.
- Every slide uses one of the template's layouts and fills its placeholders. Logo, footer and page
  number come from the layout.
- Theme colors and theme fonts only, no hex values. Native charts and tables, never pictures of them.
- Choose the layout from the evidence, so slides differ because their content differs.
- When a slide looks empty, make the evidence bigger or leave the space. Don't add decoration.
- Put spoken detail in the notes.

**Repairing an existing deck:** run step 5 first to get the list. Fix the words, then move the
content onto template layouts. Keep the owner's facts and order unless they ask otherwise, and work
on a copy.

## 5. Check

```bash
python3 .claude/skills/brand-deck/scripts/deck_lint.py DECK.pptx --brand brands/<company>/brand.json --mode present
```

- **FAIL**: off-brand, broken or unfinished. Fix all of them. The script decides whether the deck
  passes; you don't get to wave one through.
- **LOOK**: a habit that reads as generated. Fix it, or keep it for a reason you can tell the user.
- A clean lint is the floor. It means no known bad habit was found, not that the deck is good.

Then render every slide to an image and look at each one next to the reference: overlaps, cut-off text, labels sitting on
bars, uneven edges, a title with one word on its last line. Fix, render again, look again.

For a deck that matters, or one over about eight slides, give **only the images** to a fresh agent
that hasn't seen the outline. Ask, for each slide: what is the one claim, what did you notice first,
what couldn't you read? Give it the reference images too and ask where the two decks feel different.
If its claim doesn't match your title, the slide isn't working. Close any difference the user would
notice.

## 6. Hand over

Give the `.pptx`, the LOOK items you kept and why, any `[NEED: ...]` gaps, and fonts the reader must
have installed. Tell the user to change the deck: the presenter's own example or phrasing on two or
three slides does more than another round from you. This skill is for quality. It isn't for hiding AI
use where the company or a client requires it to be disclosed.

When the user corrects something about the look, brand or voice, write it into `brand.json` so the next
deck starts there.
