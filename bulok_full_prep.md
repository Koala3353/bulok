# BULOK: Full Script
### Read this straight through, out loud, while `bulok.py` runs behind you.

**Format:** Live, `bulok.py` running as the visual behind you. Loop is title card (10s, skippable) → Act 1 (15s) → Act 2 (20s) → Act 3 (20s) → Act 4 (20s) → Act 5 (15s) → 15s pause → repeats, ~105s a cycle. You'll go through it 3-4 times over the talk. Bracketed notes are stage directions, not lines. Everything else is meant to be read as-is. Target runtime: **6:00–6:30**.

---

**[Let the title card sit for a beat before you speak. Don't talk over your own text.]**

Bulok. That's the word. It's Filipino for rotten. You use it for food that's gone bad, and you use it, just as easily, for a system that's gone bad. Same word, both meanings. That's the whole piece in one syllable, and everything I say for the next six minutes is really just unpacking it.

Quick context on how this is actually built, since it matters for what's coming. This runs on Python, written in VS Code, through a library called curses that lets you draw and color individual characters straight inside a plain terminal. No game engine, no drawing software, no pre-rendered video. Every shape, color, and act you're about to watch gets generated live by that code, while I'm standing here talking to you.

**[Act 1 should be up now, full-color apple.]**

So here's the concept. When food gets run through a system built to maximize profit, it gets stripped down to whatever that system can price: shelf life, bruise tolerance, how uniform it looks in a bin. Nutritional value, cultural weight, taste. None of that shows up on a spreadsheet, so none of it survives the trip. That's not a villain doing this on purpose. It's just what the math optimizes for. And that's what drives the waste and the quality drop-off you see across the whole food system.

This piece doesn't want to just tell you that. It wants to do it in front of you. Over the next ninety seconds, on a loop, you're going to watch a fruit turn into numbers.

**[Should still be early Act 1 or rolling into Act 2.]**

I used an apple because it's the oldest temptation symbol we've got. The forbidden fruit, greed dressed up as the original sin. If this piece is about capitalism's original sin, the apple already comes loaded with that story. I did consider a Philippine staple, something like mango, but the apple's myth carries the argument further than a local fruit would have. I kept the local grounding anyway. You'll see it show up later, in the smallest detail on screen.

**[Act 2 should be decaying now, ticker running.]**

Now, why code, specifically. This isn't a drawing of a rotten apple. It's a simulation. It runs on rules, and two of those rules are doing the real work. First: decay probability accelerates over time. In the code it's literally phase squared, so rot doesn't creep in a straight line, it snowballs. Systemic decay doesn't erode evenly either, it tips over. Second: watch the color before you watch the shape. Cells start turning gray, or this steel blue the code actually comments as "corporate blue," and that color shift happens before the character itself changes. The cooling gets felt before it gets seen. That's usually how price and quality erosion actually work too, you don't notice it until it's already happened.

I'm a second-year Management Engineering student, and I've been coding since I was a kid. This piece is that tension, running live in front of you: the systems I'm being trained to optimize, and the organic thing those systems are supposed to be serving.

**[Act 3 now, deeper decay, ticker's talking shelf-life and cultivar lock-in.]**

Why a terminal, why ASCII. A terminal is the visual language of spreadsheets and trading floors. Cold, monospace, analytical, by default. But go one level deeper. ASCII art works by quantization: it takes a rich image and squeezes it down into a limited alphabet of characters. That's formally the exact same move as commodification: taking something infinitely varied, like taste or texture, and flattening it into standardized, discrete units. Act 5 makes that literal. The apple gets fully replaced by a grid of numbers. The medium was a spreadsheet in disguise this whole time.

**[Act 4 territory now, or looping back into a fresh Act 2. This is your longest section.]**

A few details to call out directly. The fresh apple is bright red, green leaf, brown stem. That's not arbitrary. Those are the actual color-grading standards used to sort produce for market. As decay spreads, a cell's color turns gray or steel blue before its symbol does. Decline registers before it's named. And that steel blue is doing two jobs at once: it reads corporate, but it's also standing in for the black and white static of an old TV that's lost signal. A terminal only gives you so many colors to pull from, so steel blue was the closest match I could get to that dead-signal look without losing the rest of the palette. So there are two layers of distance happening here: a financial one, because the fruit is now a ledger entry, and a quieter one, because you're not looking at an apple anymore, you're looking at a transmission of one.

The decay characters themselves are financial: dollar signs, percent signs, slashes, an X like a reject stamp, and a peso sign. That's the signature. It's saying this is happening here, not somewhere abstract. And the ticker scrolling at the bottom isn't something I wrote, it's real supply-chain language: post-harvest loss percentages, monoculture lock-in, spoilage tonnage, "nutritional value non-factor."

**[Act 5 or the loop's pause screen should be close by now.]**

Structurally, this runs in five acts, from freshness to total abstraction. That's closer to a classical tragedy than to noise. And it loops forever. There's no resolution built in, only reset. The only thing that stops it is someone deciding to quit. Same as the systems this is about. They don't correct themselves. Someone has to step in.

So I'll leave you with the line the piece leaves itself, right there on screen: the spreadsheet cannot taste sweetness.
