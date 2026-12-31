# Riffgram

Are you, like me, frustrated with the endless AI slop all over the internet? Are you also trying not to contribute to the problem? If so, Riffgram could be for you!

## How it works

You install the skill. It looks at AI-generated slop and summarizes it into a series of questions that you answer back. This works really well with the built-in transcription in Claude, Codex, and similar tools, or my personal favorite, Wispr Flow. The skill then takes your transcription and edits it down into a well-written piece of prose, which will pass Pangram 100% of the time (*mostly).

It does require you to actually know what you're talking about. If you're slop-cannoning things with an LLM that you have no idea about, it's going to be very difficult to speak to them off the cuff. But for those of us who use AI a ton on the things we do understand, it's a great way to put your personal touch on things and still get all the benefits of using LLMs at speed as your primary tool.

## Pangram (optional)

One optional thing you can do with this skill is integrate Pangram. You can MCP into Pangram with your agent, or you can use an API key. The skill checks the content it's summarizing against Pangram and grades it, and it also grades the output, so you get a nice feedback loop.

You do have to pay for this, obviously. They charge what they charge, and your results may vary. You can also paste your content into Pangram the old-fashioned way. That works too.

The skill will never expose your API key, and it doesn't save it either. That's between you, your agent, and Pangram.

Pangram did not endorse or build this, but I could not have built it without them. Shout out to Pangram for fighting the good fight against AI slop and its continued encroachment on our entire world, and shout out to Wispr Flow for making the human-machine interface so much more enjoyable.

## Install

### Install (recommended)

```
npx skills add mikeyacobian/riffgram -g -a claude-code -a codex
```

### Or install by hand

**Claude Code**

```
git clone https://github.com/mikeyacobian/riffgram ~/.claude/skills/riffgram
```

**Codex**

```
git clone https://github.com/mikeyacobian/riffgram ~/.agents/skills/riffgram
```

### Pangram (optional)

**MCP (sign in to Pangram when adding)**

```
https://mcp.pangram.com/mcp
```

**Or [API key](https://www.pangram.com/apikey)**

```
read -rs PANGRAM_API_KEY && export PANGRAM_API_KEY
```

### Run

**Claude Code**

```
/riffgram <pasted draft or file path>
```

**Codex**

```
$riffgram <pasted draft or file path>
```
