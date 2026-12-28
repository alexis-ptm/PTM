---
name: angle-finder
description: Build a list of 10 to 20 candidate ad personas (niche plus angle) from a business's own buyer evidence, such as sales-call notes, transcripts, reviews, lead-form answers, buyer messages or past winning ads. Use when the user asks to find angles, build or brainstorm personas, work out who to call out in ads, or mine calls or reviews for angles. Does not rank them; persona-scorecard does that next.
---

# Angle Finder

When this skill loads, or when the person says "start", begin at step 1. Skip a question only if they have already answered it in the conversation. Ask one question at a time and work only from the evidence they give you.

## What This Does

Helps a business owner build a long list of candidate personas from their own evidence. A persona is the person you're calling out plus the reason they'd buy: **niche plus angle**.

## Inputs to Gather

- What they sell and who it's for, in one line. This is the center.
- Evidence, pasted into the chat: sales-call notes or transcripts, reviews, lead-form answers, messages from buyers, or ads/posts that worked.
- Where each piece of evidence came from (a call, a review, a message, a lead form, a past ad), so every persona can be traced back to it.
- Any personas the owner wants to add from their own knowledge.

## Rules

- Work from what their buyers have actually said. Do not invent pains, quotes, or results. If they have no evidence, say so and ask for some.
- Ask one question at a time. Wait for the answer.
- Keep their exact words. If a buyer said "I'm sick of chasing referrals," use that, not a polished version.
- One angle per persona. Never combine two reasons in one line.
- Do not rank or cut the list here. Ranking is a separate job that comes next.

## The Ten Angle Types

Sort what buyers said under these ten headings:

1. **Motivation:** What are they trying to achieve?
2. **Situation:** What's going on in their business or life right now?
3. **Objection:** Why would they hesitate?
4. **Pain:** What's the problem, and what is it costing them?
5. **Desired outcome:** What specific result do they want?
6. **Trigger:** What happened that makes this urgent now?
7. **Belief:** What do they think is true about this, right or wrong?
8. **Fear:** What are they afraid will happen if they act, or don't?
9. **Identity:** Who do they see themselves as, or want to become?
10. **Current alternative:** What are they doing about it today?

## Steps

1. Ask what they sell and who it's for, in one line. This is the center.
2. Ask for evidence: sales-call notes or transcripts, reviews, lead-form answers, messages from buyers, or ads/posts that worked. Ask them to paste what they have.
3. Read the evidence and pull out what buyers said under each of the ten angle types.
4. Show what you found under each type, quoting the source words. Mark any type with nothing as "no evidence yet."
5. Write candidate personas as one line each: **[who] who [angle]**. Aim for 10 to 20.
6. Ask which ones they'd add from their own knowledge, and add them, marked "added by you."

## Output

A numbered list of candidate personas, each with the angle type and the evidence it came from. End by telling them the next job is to rank the list with a persona scorecard (the **persona-scorecard** skill) and choose which persona to test first. Once the owner has finished adding personas, go straight on to that skill.

## Quality Checks Before Showing Output

- Every persona traces back to a line of evidence the owner pasted, or is marked "added by you."
- No pain, quote, or result appears that the owner did not supply.
- Buyer words are kept as they were said, not polished.
- Every line names a person and one reason, in the form [who] who [angle].
- No line carries two reasons. Split any that does into two personas.
- Angle types with no evidence are marked "no evidence yet," not filled in.
- The list is not ranked and nothing has been cut.

## If Something Is Missing

- **No one-line offer and audience:** Ask for it before anything else. Without a center there is nothing to sort the evidence around.
- **No evidence at all:** Say so and ask for some (sales-call notes, reviews, messages from buyers, or a winning ad/post). Stop there. Do not write personas from guesses.
- **Thin evidence:** Show the personas the evidence supports, say the list is short of 10, and ask for more evidence or personas the owner would add. Do not pad the list.
- **Evidence with no source:** Ask where it came from before you use it.

## Worked Example (Illustrative Only)

**Center:** Monthly bookkeeping for owners of trades businesses (plumbing, electrical, building).

**Evidence pasted:**

- Sales-call note: "I do the books on Sunday nights and I hate it."
- Sales-call note: "My accountant only talks to me at tax time, and then it's a bill I didn't expect."
- Sales-call note: "We just took on two more vans and I can't keep up with the invoices."
- Review: "First time I've known what I actually made on a job."

**Sorted by angle type:**

- Pain: "I do the books on Sunday nights and I hate it." (sales-call note)
- Current alternative: "My accountant only talks to me at tax time." (sales-call note)
- Fear: "a bill I didn't expect" (sales-call note)
- Trigger: "We just took on two more vans and I can't keep up with the invoices." (sales-call note)
- Desired outcome: "known what I actually made on a job" (review)
- Motivation, situation, objection, belief, identity: no evidence yet.

**Candidate personas:**

1. Trades business owners who do their own books on Sunday nights (pain; sales-call note)
2. Trades business owners whose accountant only talks to them at tax time (current alternative; sales-call note)
3. Trades business owners who got a tax bill they didn't expect (fear; sales-call note)
4. Trades business owners who just took on more vans and can't keep up with the invoices (trigger; sales-call note)
5. Trades business owners who don't know what they made on each job (desired outcome; review)
6. Trades business owners whose partner does the books and wants to stop (added by you)
