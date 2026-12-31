---
name: riffgram
description: Use when someone wants AI-written text (a post, doc, PRD, essay) to become their own human writing, or wants it to pass an AI detector like Pangram. Turns the draft into specific interview questions the person answers out loud, then lightly edits their answers. Pangram scoring is optional.
---
# Riffgram

Riffgram turns an AI draft into questions, the person answers them out loud, and you lightly edit the answers. Their spoken words stay human under light editing.

Follow these steps in order.

## 1. Check the draft (optional)

Pick one scoring path, and tell the person which one you're using. If both the Pangram MCP and an API key are available, use the MCP.

- **Pangram MCP:** if a Pangram MCP server is connected (`check_for_ai` tool), use it. To connect one, the person adds `https://mcp.pangram.com/mcp` to their agent's MCP settings and signs in with their Pangram account. Usage bills to their Pangram API credits.
- **API key:** otherwise, if `PANGRAM_API_KEY` is set, run `python3 <this skill's folder>/scripts/pangram_score.py <file> --max-usd <remaining budget>`. The person gets a key at https://www.pangram.com/apikey. The script saves `FILE.pangram.json` next to the input; delete it or keep it out of their repo unless they want it.
- **No key or MCP:** ask the person whether they want to paste the draft into pangram.com and share the result, or skip scoring. If they skip, treat the whole draft as flagged.

Costs: Pangram API checks cost about $0.05 per 100 words. Before the first paid check in a session, tell the person the estimated cost and ask for an OK and a total budget for the session. Before each later check, tell them its estimated cost and the running total. Stop and ask again before going over the budget. Set `--max-usd` to the budget left; the script checks one call against that limit. Count script and MCP checks together, using the script's reported balance change when available.

Record results exactly: headline, `fraction_ai`, and the label of each window. Any window labeled AI or AI-assisted is flagged. If a check errors, tell the person and don't guess a score. Never claim a pass you didn't see.

If the draft already scores 100% human, stop and hand it back.

## 2. Write the interview questions

Write questions for the flagged parts. Keep any parts Pangram scored as human.

- Follow the draft's own structure: about one question per paragraph or main idea, merging small adjacent ones. Pangram may return the whole draft as one window; still split by the draft's paragraphs.
- Put the draft's facts into each question: names, numbers, tools, results, the specific claim. Facts are fine to repeat. The draft's sentences and phrasing are not.
- Ask for what only the person has: what actually happened, a real example from their own work, what they expected versus what happened, the objection a skeptical friend would raise and their answer.
- Phrase each one as a prompt to talk ("Walk through...", "Tell the story of...", "Explain why..., the way you'd say it to..."), never yes/no.
- Never hand them bullets that carry the draft's phrases, or a paragraph to reword. People repeat that wording, and it gets flagged.
- If the piece has a sign-off or ending, add one question for it.

**Tell the person:** answer out loud, without looking at the draft. Dictation tools (built-in voice input in Claude or Codex, Wispr Flow, phone voice memos) all work. If they need to see the draft, read it once, close it, then talk.

**For you:** if they can't answer a question, that's a gap in what they know. Point it out instead of filling it in.

## 3. Light edit

Edit their answers into the finished piece. Leave sections that already scored human exactly as they were. Allowed:

- Cut filler and verbal tics ("just", "sort of", "kind of", "right?", repeated "I think", false starts).
- Fix punctuation, add commas, and join or split clauses at natural breaks.
- Fix tense and agreement, obvious mis-transcriptions, and proper names.
- Drop whole sentences or paragraphs to shorten. Add headings or paragraph breaks.

Not allowed:

- Rewriting a sentence from scratch, merging sentences into new summary sentences, or adding transitions, intros, or conclusions.
- Swapping in nicer vocabulary or "polishing for flow."
- Compressing several of their sentences into one tidy line. Heavy compression of real human words gets flagged as AI.

## 4. Recheck

Score the edited piece with the same path and cost rules from step 1 (skip this if they chose no scoring). If a section flags, roll that section back toward their raw words, or ask them to re-record just that part. Don't rewrite it.

## 5. Hand back

Give them:
- the finished piece
- the before and after scores
- a diff of their raw answers against the final version (struck = cut, bold = added)
- a list of every edit that changes meaning, such as a guessed mis-transcription, for them to confirm
