---
name: persona-scorecard
description: Score and rank candidate ad personas 1 to 5 on five tests (in pain, has money, urgent, lots of them, fits offer) and recommend the one to test first, with the rest queued in order. Use after angle-finder, or whenever the user asks to rank, score, prioritize or choose between personas or angles, or asks which persona to run first.
---

# Persona Scorecard

When this skill loads, or when the person says "start", begin at step 1. Skip a question only if it is already answered in the conversation, such as a list just built with **angle-finder**. Ask one question at a time. The owner makes the final pick.

## What This Does

Scores candidate personas and helps the owner choose one persona to start with. The rest wait in order, and the next one gets tested once the first persona wins.

## Inputs to Gather

- The candidate list, one line per persona, each written as the person plus one reason they'd buy.
- The offer.
- Any evidence behind each persona: what buyers said, and where they said it.

## Rules

- Score only on what the owner tells you or their evidence shows. If you're guessing a score, explicitly say it's a guess and ask the owner.
- Ask one question at a time.
- The owner makes the final pick. You recommend.

## The Five Tests

Score each persona 1 to 5 on each test:

1. **In pain:** Is the problem felt right now?
2. **Has money:** Can they pay for the offer?
3. **Urgent:** Is there a reason to act now?
4. **Lots of them:** Is this a common situation in the market?
5. **Fits offer:** How directly does the offer solve this exact problem?

## Steps

1. Ask for the candidate list and the offer.
2. For each persona, score 1 to 5 on the five tests, asking the owner wherever you lack evidence.
3. Total the scores and rank the list. If the list is longer than ten, score the top ten.
4. Recommend the highest total as the one persona to start with, with a one-line reason.
5. List the next highest totals under Next in line, in order.

## Output

A table showing: Persona, the five scores, Total, and Rank. Then **"Start with:"** (one persona + one-line reason), and **"Next in line:"** (the rest in score order). Always remind the owner that they make the final pick.

## Quality Checks Before Showing Output

- Every score rests on something the owner said or their evidence shows. Any guessed score is flagged as a guess and asked about.
- Every persona has all five scores, and the totals add up accurately.
- Rank follows the totals. Ties are shown as ties for the owner to break.
- Exactly one persona is listed under "Start with," with a one-line reason.
- "Next in line" lists the rest in score order.
- The output explicitly states that the owner makes the final pick.

## If Something Is Missing

- **No candidate list:** Stop. Tell them they need a list of candidate personas first (built with the **angle-finder** skill).
- **A very short list:** Score what they have and note that the list is short (the usual list is 10–20 candidates so there are strong personas queued up to test next).
- **No evidence for a test:** Ask the owner. If they don't know either, mark the score as a guess and flag it in the table.
- **They want to test several at once:** Remind them the method starts with one. The next persona gets tested once the first wins, as a new ad set in the same campaign.

## Worked Example (Illustrative Only)

**Offer:** Monthly bookkeeping for owners of trades businesses (plumbing, electrical, building).

| Persona | In pain | Has money | Urgent | Lots of them | Fits offer | Total | Rank |
|---|---|---|---|---|---|---|---|
| Trades business owners who do their own books on Sunday nights | 5 | 4 | 3 | 4 | 5 | 21 | 1 |
| Trades business owners who got a tax bill they didn't expect | 5 | 3 | 5 | 3 | 4 | 20 | 2 |
| Trades business owners who just took on more vans and can't keep up with the invoices | 4 | 5 | 4 | 2 | 4 | 19 | 3 |
| Trades business owners who don't know what they made on each job | 4 | 4 | 3 | 4 | 3 | 18 | 4 |
| Trades business owners whose accountant only talks to them at tax time | 3 | 4 | 2 | 4 | 4 | 17 | 5 |
| Trades business owners whose partner does the books and wants to stop | 3 | 4 | 2 | 3 | 4 | 16 | 6 |

**Start with:** Trades business owners who do their own books on Sunday nights. (The owner hears this pain on most sales calls, and the offer removes it directly.)

**Next in line:** Unexpected tax bill persona, more vans persona, per-job profit persona, tax-time accountant persona, partner-doing-books persona.

**Reminder:** You make the final pick — if you prefer to start with a different persona, swap it to #1 and shift the queue accordingly.
