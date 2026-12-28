---
name: brand-deck
description: Build or repair PowerPoint decks that follow a company's own template and read as if a colleague made them, not an AI. Learns the brand from the company's .pptx/.potx and from decks its people made, writes the story and words first in a human voice, builds with native editable objects on the template's layouts, then checks the file with a script and a fresh pair of eyes. Use for "make a deck in our brand", "on-brand slides", "this deck looks AI-generated", "humanize these slides", "set up our brand for decks". Not for HTML slides or decks with no brand to follow.
argument-hint: <what the deck is for, a deck to repair, or "setup <company>">
---

# Brand deck

Request: $ARGUMENTS

A deck looks machine-made when nobody made choices: the words could belong to any company, every
slide has the same three boxes, and decoration fills the space where evidence should be. So work
in this order: **facts, words, brand, layout, checks.** Each pass removes something.

When rules conflict, this is the order that wins:
1. What the user says about this deck.
2. The company's brand: `brand.json`, the template, the written guidelines.
3. This skill.
4. General slide advice, including the design ideas in any `pptx` skill. Use a `pptx` skill for
   file mechanics only. Ignore its palettes, icon circles, dark/light "sandwich", and the rule
   that every slide needs a visual.

If the brand uses something this skill warns about (Arial, gradients, a stripe), the brand is
right. Add the lint code to `rules.allow` in `brand.json` and move on.

## 1. Set up the brand (once per company)

Look for `brands/<company>/brand.json`. If it is missing, ask for the official template and one to
three decks that **people** at the company made and like. Then run:

```bash
python3 .claude/skills/brand-deck/scripts/extract_brand.py TEMPLATE --name "Company" \
  --out brands/<company>/brand.json --examples DECK1.pptx DECK2.pptx
```

Read the output to the user as a short summary and settle what a script can't know:
- **Warnings.** A stock Office theme, or colors typed on slides outside the theme. Which are brand?
- `rules.accent_use`: what the strongest accent color is allowed to mean. One meaning only.
- `rules.signature`: the one thing that makes a deck recognisably theirs. Look for it in their
  decks. Don't invent one if they have none.
- `voice.sample_lines`: five to ten real sentences from their decks or emails.
  `voice.sounds_like`, `never_say` and `house_terms` (what they call customers, sites, products).

No template at all: take colors and fonts from the written guidelines, fill in `brand.json` by hand,
and say that the layouts are yours, not the company's. Templates can be confidential, so ask before
committing one to a repository.

## 2. Get the facts

You need the audience, the decision or change the deck should cause, whether it will be
**presented or read alone**, and the raw material. Ask once, in a single message, for what is
missing. Good questions get the details a template can't have: which site, which customer, what
went wrong last time, who disagrees, what happens if nobody acts.

Never make up a number, quote, customer or anecdote to sound human. Write `[NEED: Q3 churn from
finance]` on the slide and list the gaps. The lint fails while any are left.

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

Then render every slide to an image and look at each one: overlaps, cut-off text, labels sitting on
bars, uneven edges, a title with one word on its last line. Fix, render again, look again.

For a deck that matters, or one over about eight slides, give **only the images** to a fresh agent
that hasn't seen the outline. Ask, for each slide: what is the one claim, what did you notice first,
what couldn't you read, and what would you guess this company does? If its claim doesn't match your
title, the slide isn't working. If the last answer is "could be anyone", go back to step 3.

## 6. Hand over

Give the `.pptx`, the LOOK items you kept and why, any `[NEED: ...]` gaps, and fonts the reader must
have installed. Tell the user to change the deck: the presenter's own example or phrasing on two or
three slides does more than another round from you. This skill is for quality. It isn't for hiding AI
use where the company or a client requires it to be disclosed.

When the user corrects something about the brand or voice, write it into `brand.json` so the next
deck starts there.
