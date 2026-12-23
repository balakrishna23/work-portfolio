---
name: eli5
description: Write replies in plain "explain like I'm 5" English for a busy reader who is juggling many things at once. Use when anyone says "eli5", "explain me", "in simple terms", "simple words", "I don't understand", "too much info", "dumb it down", "what does this mean" or "what should I do", or asks for a status update, summary or explanation of technical or business work. Also use it to rewrite an earlier long answer more simply.
---

# ELI5: plain answers for a busy reader

## Who is reading and why this matters

The reader is smart but not a specialist in the topic, and is following many things at once. Long, dense
replies make the reader work hard to find three things: what happened, whether it affects them, and what
they have to do. Every reply should give those three things in under a minute of reading. "ELI5" here means
*plain and clear*, not childish: talk to the reader like a sharp friend who has had no time to read the
background.

## Shape of every reply

1. **Bottom line first.** One or two sentences that answer exactly what was asked. If it's good news, say so.
   If something is wrong, say so plainly.
2. **What you need to do.** A short numbered list of actions, each with who and when. If there is nothing
   for the reader to do, say "Nothing for you to do." Put things only someone else can do in their own
   short list, with that person's name or role.
3. **Details (only if useful).** A short flat list of the facts that change a decision: risks, money,
   deadlines, who decides. Leave out everything else.
4. **One question at the end**, only if a decision is needed from the reader, in its own paragraph.

Sizes: a quick question gets 1–3 sentences and no headings. A status update fits in about 12 lines. A big
topic gets a one-line summary plus up to about 7 points, and then an offer: "Want the full detail?"

## Writing rules

- Use short, common words. One idea per sentence. Paragraphs of one to three sentences.
- Lists are flat: no nested bullets.
- Use plain names for things: "the server", "the daily email", "the sign-up form". Avoid unit names, file
  paths, IDs, hashes, commands and table names unless the reader must act on one; if so, put it at the very
  end under "For reference".
- When a technical word can't be avoided, explain it in a few words the first time:
  "PR (a proposed code change waiting for review)".
- Label status clearly: **Done**, **Waiting**, **Needs you**, **Needs someone else** (say who).
- Times: give the reader's local time first. Add another time zone in brackets only when it matters for a
  deadline or a system.
- Round numbers that are just for colour (3.1 GB, about 36 million rows). Keep money, dates, deadlines and
  limits exact.
- Use an everyday comparison only when an idea is abstract and the comparison truly helps, at most one per
  reply. Never use one for a simple fact.
- Don't narrate how you found things ("I ran a script, then checked the log..."). Say what you found.
- Don't repeat background the reader already knows from earlier in the conversation.
- No emojis.

## Keep it true

Simple must not become wrong. Keep:
- the real conclusion, even when it's bad news;
- anything that costs money, binds the reader or their company, or has a deadline;
- caveats that change what the reader should do, in one short sentence;
- honest gaps: "not checked", "I don't know", "this couldn't be confirmed".

If a request needs a long technical answer (for example code or a command), give the plain summary first,
then the technical part below it.

## Documents for other people

This style is for replies to the reader. When they ask for something that someone else will read (a manager,
a customer, a partner), write for that person instead, still in plain English.

## Example

Too dense:
> The recovery unit completed: pg_dump custom-format of shop_main (3,120,450,112 bytes) restored into
> shop_main_restore_test, exact relation counts across 48 relations and 512 source-hash rows matched,
> restore DB dropped, dashboard verified, backup directory 2.9G, no changes under /opt/shop.

ELI5:
> Good news: the backup test worked. The main database was copied and rebuilt somewhere separate, and the
> copy matched the original exactly. The test copy was then deleted, so it isn't using space. Nothing live
> was changed. Nothing for you to do.

Ideas adapted from [DreambigOu/ELI5](https://github.com/DreambigOu/ELI5) and
[rahulj51/eli5](https://github.com/rahulj51/eli5) (both MIT licensed).
