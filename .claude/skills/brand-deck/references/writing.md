# Words on slides

Adapted for slides from [blader/humanizer](https://github.com/blader/humanizer) (MIT), with the
sentence-title rule from [academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill) (MIT).

**The test for every line:** would the person presenting say this, to these people, out loud?

## The reference is the model
Read the user's reference, plus `voice.sample_lines` and `house_style.sample_titles` in `brand.json`.
Copy their sentence length, bluntness, contractions and what they call things. Their habits beat the
rules below, including short label titles if that's what they use. Take style from it, never facts.
This file has no sample slides or titles on purpose. Don't write your own to show the user.

## Titles
- A title states what the slide proves, unless the reference uses labels.
- Two lines at most.
- Vary the sentence shape. Titles that all follow one pattern look generated even when each is good.

## What gives slides away

| Habit | What to do |
|---|---|
| Stock words (the lint has the list) | Say what happens. If you can't, a fact is missing, so ask for it |
| "Not X but Y" framing | Say Y. Keep the contrast only if someone in the room believes X |
| Bold label, then a sentence, repeated down the slide | One sentence, or a table if the items really are compared |
| Three of everything | Use the number you have |
| A sentence that trails into an "-ing" phrase of significance | Stop at the fact, or state the consequence as its own claim |
| A takeaway box that repeats the title | Delete it |
| A question answered with a dramatic fragment | One plain sentence |
| Listing both sides without choosing | Take a position and give the reason |
| Dashes joining everything | Full stops and commas |
| Unnamed studies, experts or best practice | Name the source, or cut |
| A thank-you or questions slide at the end | End on the decision, with the owner and date |

## What makes it sound like a person
- **Details only an insider has**, taken from what the user told you.
- **Plain admission** of what isn't known or which estimate is weakest, if the user said so.
- **Uneven weight:** more slides on the hard part, one line on the easy part.
- **A view, with its cost.** Say what the recommended option is worse at.

Don't fake it. No planted typos, forced jokes, invented anecdotes or slang the company doesn't use.
Leave numbers, quotes, legal wording and commitments exactly as given, including how certain they are.
