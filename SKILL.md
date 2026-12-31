---
name: riffgram
description: Use when someone wants AI-written text (a post, doc, PRD, essay) to become their own human writing, or wants it to pass an AI detector like Pangram. Turns the draft into specific interview questions the person answers out loud, then lightly edits their answers. Pangram scoring is optional.
---
# Riffgram

AI-written and AI-polished text reads as AI to people and to detectors. The person's own spoken words read as human, and stay human under light editing. Riffgram turns an AI draft into questions, the person answers them out loud, and you lightly edit the answers.

Follow these steps in order.

## 1. Check the draft (optional)

Pick one scoring path, and tell the person which one you're using:

- **Pangram MCP:** if a Pangram MCP server is connected (`check_for_ai` tool), use it. To connect one, the person adds `https://mcp.pangram.com/mcp` to their agent's MCP settings and signs in with their Pangram account. Usage bills to their Pangram API credits.
- **API key:** if `PANGRAM_API_KEY` is set, run `python3 <this skill's folder>/scripts/pangram_score.py <file>`. The person gets a key from their Pangram account's developer/API page.
- **No key or MCP:** ask the person whether they want to paste the draft into pangram.com and share the result, or skip scoring. If they skip, treat the whole draft as flagged.

Costs: Pangram API checks cost about $0.05 per 100 words. Before the first paid check in a session, tell the person the estimated cost and get an OK. After that, keep them informed but don't ask again unless a check costs more than $2.

Record results exactly: headline, `fraction_ai`, and the label of each window. Never claim a pass you didn't see.

If the draft already scores 100% human, stop and hand it back.

## 2. Write the interview questions

Write questions for the flagged parts. Keep any parts Pangram scored as human.

- Follow the draft's own structure: about one question per paragraph or main idea, merging small adjacent ones. Pangram may return the whole draft as one window; still split by the draft's paragraphs. A 300-word post usually needs 4 to 6 questions.
- Put the draft's facts into each question: names, numbers, tools, results, the specific claim. Facts are fine to repeat. The draft's sentences and phrasing are not.
- Ask for what only the person has: what actually happened, a real example from their own work, what they expected versus what happened, the objection a skeptical friend would raise and their answer.
- Phrase each one as a prompt to talk ("Walk through...", "Tell the story of...", "Explain why..., the way you'd say it to..."), never yes/no.
- Never hand them bullets that carry the draft's phrases, or a paragraph to reword. People read ahead and repeat the AI's wording, and that gets flagged.
- If the draft ends with a call to action or a question to readers, ask how they'd sign off.

Tell the person: answer out loud, without looking at the draft. Dictation tools (built-in voice input in Claude or Codex, Wispr Flow, phone voice memos) all work. If they need to see the draft, read it once, close it, then talk. If they can't answer a question, that's a gap in what they know. Point it out instead of filling it in.

## 3. Light edit

Edit their answers into the finished piece. Allowed:

- Cut filler and verbal tics ("just", "sort of", "kind of", "right?", repeated "I think", false starts).
- Fix punctuation, add commas, and join or split clauses at natural breaks.
- Fix tense and agreement, obvious mis-transcriptions, and proper names.
- Drop whole sentences or paragraphs to shorten. Add headings or paragraph breaks.

Not allowed:

- Rewriting a sentence from scratch, merging sentences into new summary sentences, or adding transitions, intros, or conclusions.
- Swapping in nicer vocabulary or "polishing for flow."
- Compressing several of their sentences into one tidy line. Heavy compression of real human words gets flagged as AI.

## 4. Recheck

Score the edited piece with the same path from step 1 (skip this if they chose no scoring). If a section flags, roll that section back toward their raw words, or ask them to re-record just that part. Don't rewrite it.

## 5. Hand back

Give them:
- the finished piece
- the before and after scores
- a diff of their raw answers against the final version (struck = cut, bold = added)
- a list of every edit that changes meaning, such as a guessed mis-transcription, for them to confirm
