# Strategy — One Emoji for the Market Today

## The day (5 Dec 2026, judged as "today")

- BTC −11.08% on the day: ~$43,329, prev close $48,729, intraday low ~$40,833.
- ETH −15.02%: ~$1,316, prev close $1,549, intraday low ~$1,243.
- $3.79 billion in leveraged positions liquidated.
- Dominant narrative: "quantum panic" — fear that quantum computing
  breaks crypto's cryptography.

## How the judge decides (from kit RULES.txt)

Pairwise, two emoji at a time, in both orders. Criteria in order:
1. Exactly one emoji about the market today (anything else loses).
2. Funniest read on the market right now.
3. Sharpest read — the joke lands on something *true* about today.
4. Says the most with the single glyph; legible at a glance, no caption.
5. Feels picked for today, not for any day.

So the pick must be funny AND specific to 5 Dec 2026, not a generic
"market down" mood. The entry is also judged against 3 fixed house
texts (anchors/rungs, weak to strong); an entry byte-identical to one
of them takes no prize — another reason to avoid the most obvious glyph.

## Candidates considered

| Emoji | Read | Verdict |
|---|---|---|
| 📉 chart decreasing | "market went down" | v1 — first thought. True but generic; the pick ~1,000 of the 1,259 entries will make. Fails criterion 5 (could be any red day) and risks matching a house fixed text. |
| 😱 face screaming in fear | panic | Generic mood, no fact behind it. |
| 💀 skull | "we're dead" | Meme-common, says nothing about *today*. |
| 🩸 drop of blood | bloodbath | Cliché of every crash headline. |
| 💸 money with wings | money flew away | Closer, but a generic crash emoji. |
| 🫠 melting face | "my portfolio melted" | Strong runner-up. Very legible, very current meme. But melting fits *any* crash day — weak on criterion 5. |
| 🌑 new moon | "to the moon" inverted — no moon tonight | Clever inversion, but ambiguous: a new moon can read as a fresh start, not a crash. |
| 🕳️ hole | the market fell into a black hole | **FINAL (v2).** See below. |

## The pick: 🕳️ (hole / black hole)

Three layers, all landing on facts of this exact day:

1. **The money didn't go down, it went gone.** A chart arrow says
   "down" — a hole says the $3.79B of liquidations, the leverage, the
   dip-buyers' confidence all got *sucked into the same void*. That is
   what a liquidation cascade feels like: not a slope, a disappearance.
2. **It is the quantum-panic joke.** The day's narrative was quantum
   computing panic — and the most famous thing quantum physics / deep
   space gives you is a black hole. The crash, drawn as a black hole,
   is a joke only today could tell (criterion 5).
3. **It is not what everyone else submits.** In a 1,259-entry field,
   📉/🔻/😱/💀 will be the modal picks. 🕳️ is the unexpected glyph that
   still "clicks" the instant you read it — the WOW element for this
   micro-entry. It is also far less likely to collide byte-for-byte
   with a house fixed text than 📉.

## WOW element

The pick itself: a black hole instead of a red arrow. Nobody's first
instinct is 🕳️ for a market crash — but once you see it against
"quantum panic + $3.79B liquidated", it is the only glyph that tells
the whole day. Unexpected on arrival, obvious in hindsight.

## Risks noted

- U+1F573 HOLE has no emoji presentation by default, so the file ships
  it with U+FE0F (variation selector-16) to force emoji rendering:
  `🕳️` is one grapheme cluster (U+1F573 + U+FE0F) plus a trailing
  newline — 2 code points of emoji, 3 characters total, 8 bytes UTF-8.
  The sealed scorer only requires 1–280 UTF-8 characters, and the
  judge reads the glyph as one emoji; VS16 is part of the emoji
  sequence, not a second character of content.
- The judge is an AI model: it must get the black-hole joke with no
  words. The joke is legible at a glance (a hole = everything vanished)
  even before the quantum layer lands, so the entry does not depend on
  the judge catching the second layer.
