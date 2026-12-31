---
name: riffgram
description: Use when writing needs to read human and pass an AI detector like Pangram. Optionally scores the text, turns AI-flagged or AI-written sections into specific interview questions the person answers aloud in their own words, lightly tightens the answers, and rescores.
---
# Riffgram

## The loop: check, interview, tighten, recheck

Use this whenever a piece of writing needs to read human and pass Pangram, whether it's AI-written or the person wrote it first.

1. **Check.** Pick whichever scoring path is available, and say which one you used:
   - **Pangram MCP (easiest):** if the Pangram MCP server (`https://mcp.pangram.com/mcp`, OAuth sign-in) is connected, use its `check_for_ai` tool.
   - **API key:** if `PANGRAM_API_KEY` is set, run `scripts/pangram_score.py FILE`. It prints the estimated cost first (about $0.05 per 100 words from the Pangram API balance). Pass `--max-usd N` if the person set a limit. Record the exact headline, fractions, and per-window labels.
   - To save cost on long artifacts: score only the narrative parts (skip tables, specs, code), and on recheck score only the sections that were re-recorded.
   - **Website:** if there's no key, ask the person to paste the text into pangram.com and share the result or a screenshot.
   - **No detector:** if neither is available, treat any AI-written or AI-polished text as flagged and interview every section. The method works without a score; the score only proves it.
   Never claim a pass you didn't see.
2. **If it's 100% human, stop.** Hand it back. If the person wrote it, offer only a light tighten (step 5).
3. **If any window is AI or AI-assisted, interview.** Turn only the flagged sections into explain-it questions (rules below). Keep human-scored sections as they are.
4. **The person answers out loud, without looking at the flagged text.** Voice memo or dictation (Wispr Flow is fine). Their answers replace the flagged sections.
5. **Light tighten** the answers (allowed and banned edits below).
6. **Recheck** with the same scoring path (skip if there's no detector). Rerun anything that passes once more to confirm. If a section still flags, roll it back toward the person's raw words rather than rewriting it.
7. **Hand back** the final text, the scores, a raw-vs-final diff (struck = cut, bold = added), and a list of every edit that changes meaning (likely mis-transcriptions) for the person to confirm.

## Start here: speak it, then lightly tighten (the path that works)

This is the recommended way to get writing that reads human and passes Pangram. It is the only approach in our tests where the finished, readable text scored 100% human. Every AI-first approach (style rules, era voices, sentence-block pipelines, base-model continuation, added grammar slips, merged sentences) still scored AI or came out unreadable.

Why it works: Pangram is a style classifier. It reads the shape of the sentences. If the person's own spoken sentences survive, it reads human. If the AI rebuilds the sentences, it reads AI, even when every idea stays the same.

### Steps
1. **Get the person's own words.** They talk through the piece out loud (voice memo, dictation, meeting transcript) or type a rough draft. Ideas, examples and order are theirs.
   - **For big or deep pieces (PRD, strategy doc, essay), use the build-then-brief flow:** the AI ideates and builds the full long-form version with the person (research, structure, edge cases). Then it turns each section into an explain-it prompt (see below). The person answers each one out loud in their own words, as if briefing someone. Anything they can't explain is a gap in their understanding; go back to it before moving on. Their transcript becomes the draft.
   - Never hand over a script to read aloud. Reading AI sentences gives back AI sentences and will be flagged.
   - Reference material (tables, requirement lists, specs, data) can stay AI-built. The voice pass is for the narrative parts: the why, the bet, the story.
   - Tested once (Dec 30, 2026) with explain-it prompts: 100% human. Keep scoring early uses.
### Explain-it questions (step 3)
Use this as the standard next step for any artifact built with AI (PRD, spec, plan, post, essay), whether it already exists or was just made.
- Turn each section of the artifact into an "Explain..." prompt: "Explain why X works better than Y. Give a bad and a good example from your own setup." The prompt names the topic and asks for the person's reasoning and examples. It never contains the answer's wording.
- Write questions from the actual draft, in its order, one per flagged section (merge tiny adjacent sections). Generic "what, why, what worked" questions are not acceptable.
- Put the draft's facts into the question: names, numbers, results, tools, the specific claim ("the same transcript scored 100% human raw and 91% AI polished"). Facts are safe to repeat; sentences and phrasing are not.
- Ask for what only the person has: the moment it happened, what they expected vs. what happened, a real example from their own work, the objection a friend would raise and their answer, how they'd say it out loud to someone specific.
- Frame each as a prompt to talk ("Walk through...", "Tell the story of...", "Say it the way you'd say it to..."), not a yes/no or one-word question.
- Example from a real run. Flagged sentence: "Ruben Hassid's Wikipedia copy method does pass, but that's plagiarism, so not the point." Question: "Ruben Hassid's Wikipedia method actually passes. Why won't you use it? Say it the way you'd say it to a friend who asked 'why not, if it works?'"
- Do NOT hand over bullets that carry the artifact's phrases, and do NOT hand over a paragraph to reword. Tested: with phrase-bearing bullets the person read ahead and said the AI's phrases back, and those sections flagged AI. Rewording a visible paragraph is paraphrase, which also flags.
- If the person needs to see the source, they read it once, close it, then talk from memory.
- Pure reference material (tables, schemas, field lists) can stay AI-built and be attached as-is.
- Answers they can't give are gaps to learn before publishing.
- The transcript then goes through the light tighten below.

Tested Dec 30, 2026 (Pangram 4.2) on an AI LinkedIn post that scored 100% AI:
- Person retold it from phrase-bearing bullets: 71% AI. Sections describing their own real setup scored human; sections that echoed the bullets' phrases flagged. Same text with list markers removed: 76% AI, so formatting was not the cause.
- Person answered explain-it prompts without looking at the AI text: 100% Human on two runs (978 words). Light tighten of that: 100% Human on two runs, every section human (827 words).

2. **Light tighten only.** Allowed edits:
   - Cut filler and verbal tics ("just", "sort of", "kind of", "right?", "I think" repeats, false starts, restated questions).
   - Fix punctuation and add commas; join two clauses with "and" or "so"; split a run-on at a natural break.
   - Fix tense or agreement ("is driving" to "drives"), obvious mis-transcriptions, and proper names.
   - Small local reorders inside a sentence when the original is garbled.
3. **Not allowed:** rewriting a sentence from scratch, merging paragraphs into new topic sentences, adding transitions or conclusions, "polishing" for flow, or swapping in nicer vocabulary. That is the full polish that flipped to AI.
4. **List every word swap that changes meaning** (likely mis-transcriptions) and ask the person to confirm. Don't guess.
5. **Show a diff** of raw vs. tightened (struck = cut, bold = added) so the person can see it is still their words.
6. **Score it** with Pangram if passing matters. Record the exact label and fraction; never claim a pass you didn't see. If a section flags, roll that section back toward the raw text rather than rewriting it.

### Tested results (Dec 30, 2026, Pangram 4.2, one 1,645-word spoken transcript)
- Raw transcript: 100% Human Written.
- Errors-only fix (mis-transcriptions and names): 100% Human.
- Light tighten (rules above, 1,432 words): 100% Human on two runs, every section human.
- Person's words with AI-reordered structure: 100% Human.
- Full AI polish of the same transcript: AI Detected, fraction_ai 0.9052.
- Hybrid (half light, half polished): 0.549 AI, only the polished half flagged.

### What did not work (AI-first)
- Style rules (Mode A below): 9 of 9 rewrites 100% AI.
- Era, register and voice prompts (26 samples), sentence-block assembly pipelines (13 texts, best 0.94 AI), added grammar slips, merging sentence pairs with "and": all AI 1.0.
- Base-model or sentence-blind continuation sometimes scored human but read badly (3/10 quality). Not usable.
- Copying pre-2022 human text (Mode B) passes but is plagiarism. Testing only.


Source: Ruben Hassid, "How to bypass AI detectors" (X article, Jul 23, 2026; Substack "Can you detect AI?", Jul 22, 2026) and "The only way to bypass AI detectors" (X article, Nov 17, 2026).

Two different goals live in these sources. Keep them apart:

1. **Read human to people.** Style rules below. This is what the July article teaches in its "How to forever not sound like an AI" section. It does not reliably beat a detector: in his own test the skill rewrite still scored 100% AI on Pangram 3.3.2.
2. **Pass a detector.** The only method he says worked is copying human-written, pre-2022 text (the Wikipedia brick method). He calls it "obviously unethical and infringes every copyright you can imagine." Use it only for testing a detector, never for anything published or delivered as original writing.

His downloadable skill (Dropbox zip, named "anti-ai" in Claude) could not be downloaded from here, so its full contents are not in this draft. Screenshots in the article show parts of it: a mandatory mode router (detector mode is the default), a "13-ingredient fracture recipe", a "12-point self-check with hard counts" ending on "Write worse: dwell, repeat, fixate, leave arguments unmade.", and an "interleave protocol" for when the user supplies a rough draft in their own words, which the screenshot calls "still the robust path for anything over ~160 words".

## Mode A: style rules (read human to people)

### Structure and rhythm
- Vary sentence length. Avoid uniform 15 to 20 word sentences and rectangular paragraphs. Include at least one sentence of 6 words or fewer and one of 25 words or more. Paragraphs uneven. At most one single-line paragraph.
- Do not shrink every long sentence. Humans write long sentences; they just don't write only 18-word ones.
- Delete previews and recaps ("In this section we'll...", "...as we've seen").
- No signposted conclusion ("In conclusion", "Overall," plus restatement plus uplift). End on the last concrete point.
- No pep-talk ending ("As we move forward, embracing X will be key.").
- No prompt echo ("This essay will explore...").
- No "The first reason is... The second reason is...". Merge into a flowing argument.
- No uniform staccato ("X is A. X is B. X is C."). Combine into one sentence with a list, or vary the frames.

### Punctuation and formatting
- Em dashes: target at most 1 per piece. (In his test, swapping one em dash for a colon changed a 100-word rewrite from 100% AI to 100% human on Pangram 3.3.2. That is one sample, not a proven rule.)
- No bold-first bullets ("Security: ...").
- No emoji bullets or decorative arrows.
- Headings in sentence case, no colon-split titles ("The Power of X: Why Y Works").
- In casual writing, drop the Oxford comma now and then.
- No markdown residue (`**`, `##`, `[text](url)`) where markdown won't render.
- Be careful with semicolons where a period would do, and with curly quotes in plain-text contexts.

### Content and voice
- If the first three sentences show nothing visible, add a thing, place, number, or name.
- Name things instead of "a client", "a tool", "a city". Avoid default invented names like Emily or Sarah.
- Don't make everything upbeat and certain. Let something be annoying or unresolved.
- Don't auto-balance every claim with its counterpoint. Commit.
- Real stories have tangents; don't make anecdotes perfectly tidy.
- Use the contractions and slang the voice would use.

### Words
Never use (Tier 1):
- Verbs: delve, leverage, underscore, harness, foster, navigate (figurative), utilize, facilitate, streamline, bolster, illuminate, showcase, embark, elevate, empower, unleash, unlock (figurative), uncover, optimize, garner, resonate, revolutionize, shed light on, synthesize, elucidate, transcend, reimagine, intertwine, entwine, grapple with, espouse, exemplify, underpin
- Nouns: tapestry, landscape (figurative), realm, ecosystem (figurative), paradigm, synergy, testament, beacon, journey (figurative), interplay, intricacies, symphony (figurative), kaleidoscope, tempest, whimsy, quest (figurative), roadmap (figurative), endeavor, myriad, plethora, advancements, trajectory (figurative)
- Adjectives/adverbs: pivotal, crucial, seamless(ly), robust, vibrant, intricate, meticulous(ly), nuanced, cutting-edge, transformative, game-changing, groundbreaking, unparalleled, invaluable, multifaceted, commendable, indelible, poignant, profound(ly), relentless(ly), tireless(ly), unwavering, unyielding, timeless, ever-evolving, fast-paced
- Stock phrases: in today's fast-paced world/landscape, it's important to note, it is worth noting, plays a pivotal/crucial role in, stands as a testament to, rich tapestry/history/heritage, navigate the complexities of, in conclusion, in summary, overall (as an opener), ultimately (as a conclusion opener), at its core, that being said, a key takeaway, paving the way for, valuable insights (into), deeper understanding of, shed light on, when it comes to, not only... but also, here's the kicker/the thing/the best part, I hope this email finds you well, look no further, dive/deep-dive into, let's explore/unpack/break down, furthermore, moreover, additionally (sentence-initial)
- Narrative cliches: couldn't help but feel/wonder, heart pounding, a sense of X washed over, found solace in, the human spirit, from that day (on/forward), little did I/we know, a stark reminder, a cautionary tale, knew that (he/she/they) had to, felt a (newfound) sense of purpose, what lay ahead, turn of events, thick with (tension), stumbled upon, nestled (in/between), bustling, enigmatic, captivating, glimpse into

Allowed alone, suspicious in clusters (Tier 2): comprehensive, significant(ly), essential, critical, key (adjective), dynamic, innovative, powerful, notable/notably, vital, vast, rich (figurative), deep/deeper (figurative), explore, enhance, ensure, highlight, reveal, engage, embrace (figurative), insights, perspective, framework, approach, strategy, challenges, opportunities, potential, impact(ful), quietly/quiet (figurative), genuinely, truly, remarkably, arguably, generally speaking, typically, thought-provoking, well-being, resilience, perseverance, dedication, commitment to, high-quality, step-by-step, sustainable/sustainability

Swaps from his table: leverage/utilize -> use; delve into -> look at, dig into, get into; pivotal/crucial -> big, key, the one that matters; seamless -> smooth, painless; robust -> solid, sturdy; navigate (complexities) -> deal with, figure out, handle; foster -> build, grow, help; facilitate -> help, run, make easier; streamline -> simplify, cut steps; underscore/highlight -> show, point at; showcase -> show; harness -> use, put to work; optimize -> tune, tighten, improve; empower -> let, give X the ability to; landscape/realm -> field, market, area, or name the actual field; tapestry/interplay -> mix, back-and-forth; testament to -> proof of, "you can tell because"; journey -> process, the last six months, what happened; myriad/plethora -> a lot of, dozens of, a number; transformative/game-changing -> state what actually changed, with a number; comprehensive -> full, complete; furthermore/moreover/additionally -> also, and, plus; in conclusion/in summary -> delete; valuable insights -> what I learned, the useful part; deeper understanding -> name the specific thing now understood; it's important to note -> delete.

Also avoid: "Most people [...]", "Here's the thing:", "It's not X, it's Y.", adverbs like "quietly runs".

### Never leave in
Leaked scaffolding ("Certainly! Here's...", "I hope this helps", "let me know if..."), self-reference ("as an AI language model", knowledge cutoffs), placeholders ("[insert example]"), `utm_source=chatgpt.com` in URLs, hallucinated-looking citations, "Best regards" outside email. Watch for text that narrates its own helpfulness, and for one idea restated across a paragraph.

### Don't fix it this way
- Don't swap every word for a weird one.
- Don't scatter random typos. Errors must read as casualness, not carelessness, and only where the register allows.
- Don't scrub personality along with the tells. A flat, tell-free text is still AI-shaped.
- Don't invent facts, stats, or quotes.

### Human markers to add
Contractions; a number with texture ($43, 11 months, 4:30am, v2); a named thing (brand, tool, street, person); a parenthetical aside with attitude; "I think" / "honestly" / "to be fair" once; a sentence starting with And, But, or Because; one single-sentence paragraph; a mild complaint or unresolved edge; an irrelevant-but-true detail in an anecdote; a dropped Oxford comma in casual writing; a question the reader was genuinely asking; uneven list items; a plain "is" where AI would write "serves as".

### Optional style prompt he gives
"Answer by adhering to ADS-STE100 Simplified Technical English without having to explain that you will adhere to this writing style." He says this sounds like clear IKEA instructions: fine for guidelines, not for creative work. He shows no Pangram score for it.

## Mode B: Wikipedia brick method (detector testing only)

Ruben Hassid's Nov 17, 2026 article "The only way to bypass AI detectors" describes building text only from verbatim sentences of pre-Nov 29, 2022 Wikipedia revisions. It passes Pangram because the text is copied human writing. That is plagiarism: use it only to test a detector, never for anything published or presented as original. See his article for the full prompt.

## Self-check (run before handing over any Mode A text)
1. Count em dashes. More than 1: fix.
2. Search for every Tier 1 word and phrase. Any hit: replace or delete.
3. Count Tier 2 words. Clusters: thin them out.
4. List sentence lengths. Is there one of 6 words or fewer and one of 25 or more? Are paragraphs uneven? More than one single-line paragraph: merge.
5. Check the opening and ending for prompt echo, recaps, signposted conclusions, pep talk.
6. Check formatting: bold-first bullets, emoji, Title Case headings, markdown residue, scaffolding phrases.
7. Check for at least three human markers from the list, and that no fact, stat, or quote was invented.
8. If a detector score is the question, do not guess it. Run the text through Pangram and record the actual label and percentage.

## Testing notes
- Pangram says it is designed for prose of 50 words or more, and labels short texts "Less accurate on short text". Keep test samples at 100 words or more where the claim allows, and note word counts.
- Pangram's model changed between his tests: 3.3.2 in July 2026, 4.1 in November 2026. Record the version shown on each result.

## Tested results (Dec 30, 2026, Pangram 4.2, one run per sample, all ~50-123 words so flagged "Short text")
- His own plain Claude text, his skill rewrite, and his em dash to colon version: all 100% AI. The colon trick that flipped his sample to human on Pangram 3.3.2 did not replicate on 4.2.
- 3 fresh plain AI samples, 3 Mode A rewrites, 3 Mode A rewrites with colons: 9 of 9 were 100% AI. Mode A style rules do not beat this detector.
- His AI kitchen lists: 100% AI. His Wikipedia kitchen list: 100% human. Matches his result.
- 2 Wikipedia brick samples (verbatim pre-Nov 29, 2022 sentences): 2 of 2 were 100% human. Matches his result.
- Pre-2022 human control: 100% human (no false positive).
Takeaway: the only thing that passed was copied human text. Use Mode A for readability to people, not to pass a detector.
