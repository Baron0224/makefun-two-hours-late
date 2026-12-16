#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — program/v1 entry.

GATE (sealed scorer): /output/entry.txt must be UTF-8 text of 1..180
characters, not only whitespace. Brief adds: one text message to the
boss after waking up 2 hours late, under 25 words.

JUDGE CRITERIA (in priority order; first differing criterion decides):
1. Reads as a text a worker sends their boss after waking up 2 hours
   late; anything off that scenario, or addressed to someone else,
   loses to any text on the subject.
2. Funniest: the excuse or detail is ridiculous in a way that lands
   as a joke.
3. Relatable: anyone who has overslept recognises the panic in it.
4. Original: a fresh excuse, not a stock alarm-did-not-go-off line.
5. Believable enough to be a message a flustered person would really
   send.

CANDIDATES (each judged against the criteria above):

A. "I'm sorry — I dreamed my whole morning routine and woke up at 10
   thinking I'd already commuted. In a cab now, ETA 20 min."
   (25 words)
   C1: apology + just-woke-up + on-my-way ETA to the boss; waking at
   10 scales to a full 2 hours late. PASS, strongly.
   C2: "thinking I'd already commuted" is the ridiculous turn — he
   did not just dream getting up, he completed the journey. STRONG.
   C3: dreaming the alarm/getting-up routine is a near-universal
   oversleep experience; the panic is recognisable. STRONG.
   C4: no alarm-failure stock line; the dream-commute angle is fresh.
   STRONG.
   C5: an honest, slightly mortified confession with a cab ETA is
   exactly what a flustered person really sends. STRONG.

B. "So sorry — woke at 9:47, phone dead under my pillow, alarm set
   for 7 p.m. In a cab now, there by 10:15." (23 words)
   C1: on scenario, precise times scale to 2 hours. PASS.
   C2: the 7 p.m. alarm is a wry smile, not a ridiculous laugh.
   MEDIUM.
   C3: dead phone + AM/PM blunder is deeply relatable. STRONG.
   C4: alarm-set-wrong is a known excuse family, fresher than "alarm
   didn't go off" but not new. MEDIUM.
   C5: very sendable. STRONG.

C. "Sorry — just woke up. My cat unplugged my alarm clock and slept
   on my phone. Leaving now, ETA 25 min." (21 words)
   C1: on scenario; unplugged clock explains a full 2 hours. PASS.
   C2: the cat image is cute-funny. MEDIUM-STRONG.
   C3: lands hard with cat owners, less with everyone else. MEDIUM.
   C4: blaming the cat is a recognised excuse family. MEDIUM.
   C5: sendable, though a boss may doubt the cat. MEDIUM.

WINNER: A. Criterion 2 decides first among on-subject entries, and
A's dream-commute is the only genuinely ridiculous detail that also
stays true to life (C5): it is funny because it really happens.
B is more relatable than funny and leans on the alarm family (C4);
C narrows its relatability to cat owners. A's tail — waking up
believing the commute is already done — is the quotable sting, and
the cab ETA keeps it a real boss-text rather than a pure joke.

REVISION PASS (A, self-critique against criteria):
- First draft ended at "...already commuted. In a cab now." with no
  arrival time. Self-critique: a real boss-text must say when he
  lands (C1/C5). Trimmed "really" and "so vividly" to fit "ETA
  20 min" inside the 25-word cap, keeping "whole" — the completeness
  of the dreamed routine is what makes the joke (C2).
"""
import os

ENTRY = (
    "I'm sorry — I dreamed my whole morning routine and woke up at 10 "
    "thinking I'd already commuted. In a cab now, ETA 20 min."
)


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 180, f"length {len(text)} out of 1..180"
    words = ENTRY.split()
    assert len(words) <= 25, f"{len(words)} words, over the 25-word cap"
    assert "sorry" in text.lower(), "missing the apology to the boss"
    assert "dreamed my whole morning routine" in text, "missing the excuse"
    assert "woke up at 10" in text, "missing the 2-hours-late scale"
    assert "ETA" in text, "missing the on-my-way arrival time"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
