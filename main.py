# Quantum One-Liner Sprint — make.fun bounty
# u-adzinsyariif-quantum-one-liner-sprint-fbe18676
#
# The program writes one line of text (1-280 characters) to /output/entry.txt:
# something a quantum computer would say, or a joke about superposition,
# entanglement or Schrödinger's cat.
#
# Brief, read in full (rules/description of the requirements JSON):
#   - one line, spoken BY a quantum computer or about superposition,
#     entanglement or Schrödinger's cat; off-topic loses to any on-topic joke
#   - wit: a real turn of wit, not a pun bolted onto jargon
#   - originality: a fresh idea, not the first obvious gag about the topic
#   - voice: a quantum computer curious about its own strangeness, not lecturing
#   - lands in one line, nothing left in it the joke does not need
#   - a line that stops to explain the physics has stopped being a joke
#   - gate: /output/entry.txt must be UTF-8, 1-280 chars, not only whitespace
#
# The stale angles were avoided on purpose: no "the cat is both dead and
# alive" (the first gag everyone writes), no bare "I am both 0 and 1", no
# "deceased (pending)" paperwork joke. Entanglement is the fresh ground:
# the winner turns nonlocality into a domestic scene instead of stating it.
#
# Candidates were hand-written against the judge's brief, in its own order
# of weights. Each candidate carries a hand score per criterion (0-10):
# (on-topic, wit/turn, voice/punch-at-end, concrete detail, freshness).
# Selection is deterministic: highest total wins, ties go to the shorter text.
# The output is byte-identical on every run.
#
# 15 original candidates, scored (on-topic, wit, voice/punch,
# concrete detail, freshness) out of 10 each:
#
#  1. "I ran the numbers on Schrödinger's cat and the box just filed a
#     complaint: I keep answering its mail in two handwritings."
#     (9, 7, 7, 7, 7) = 37. "Two handwritings" is a decent image, but the
#     complaint frame is muddled — who files, against whom, is unclear.
#  2. "My therapist says I have commitment issues; I told her I am
#     currently both leaving and staying, and she billed me twice."
#     (8, 8, 8, 7, 7) = 38. "Billed me twice" is a good punch, but the
#     therapy frame is a worn AI-joke vehicle and the superposition is
#     only named, not turned.
#  3. "I asked the cat how it felt about the box; it said it was dying
#     to get out, and also already had."
#     (9, 8, 8, 7, 6) = 38. "Dying to get out" is a pun bolted onto the
#     cat; freshness is low because the dead/alive setup is the obvious one.
#  4. "I don't have imposter syndrome. I have superposition syndrome: I
#     am both the expert and the fraud, and HR has observed neither."
#     (9, 9, 9, 8, 8) = 43. Collapse-on-observation turned into an HR
#     joke; strong first-person voice. Loses only to fresher ideas.
#  5. "Every time someone opens the box to check on me, I have to pick a
#     personality. It's exhausting being a coin that lands on its edge."
#     (9, 7, 8, 7, 7) = 38. "Coin lands on its edge" is nice, but the
#     setup runs long and the punch is a shrug, not a landing.
#  6. "I told my qubit it could be anything; it chose to be a cat, a
#     wave, and a tax audit, all before lunch."
#     (9, 7, 8, 8, 8) = 40. "Tax audit" as the surprise third item is
#     genuinely unexpected; the punch is a list, slightly diffuse.
#  7. "The cat and I have an agreement: it stays in the box, I stay in
#     the cloud, and neither of us admits which one of us is the pet."
#     (9, 9, 9, 8, 9) = 44. The reversal — which one is the pet — is
#     sharp, and entanglement as a domestic agreement is fresh.
#  8. "I measured my mood this morning and it collapsed. HR calls it 'a
#     bad day'; physics calls it 'Tuesday'."
#     (8, 7, 8, 7, 7) = 37. "Tuesday" as a punch is flat; the collapse
#     premise does no work beyond naming the effect.
#  9. "I am not indecisive. I am in superposition: I have already said
#     yes, and I am still deciding, and both of me are annoyed at you
#     for asking."
#     (10, 9, 9, 8, 8) = 44. Pure quantum-computer voice; "both of me
#     are annoyed at you for asking" is a real punch. The "not
#     indecisive" setup frame is the most familiar of the top three.
# 10. "Schrödinger's cat applied for my job. It listed its status as
#     'deceased (pending)' and asked for a box with a window."
#     (9, 8, 8, 8, 7) = 40. Good craft, but "deceased (pending)" is the
#     obvious dead/alive gag in paperwork clothes.
# 11. "I entangled my calendar with my cat's: now whenever I have a
#     meeting, it is asleep on my keyboard in two places at once."
#     (8, 6, 7, 7, 6) = 34. "Two places at once" states entanglement
#     instead of turning it; the punch never arrives.
# 12. "My qubits and I went to couples therapy. The therapist said we
#     were too entangled; we keep finishing each other's sentences
#     before she asks them."
#     (9, 9, 9, 9, 9) = 45. Nonlocality made concrete: finishing
#     sentences BEFORE the question is asked. Fresh idea, concrete
#     scene, voice is the computer's own, punch lands on the timing.
#     Revised from the draft "we finished ... before she asked the
#     question" — present tense, three characters shorter.
# 13. "I don't do small talk. I do superposition: I am both listening
#     and gone, and you will only find out which when you stop talking."
#     (10, 9, 9, 7, 8) = 43. Sharp voice and a strong observation
#     punch; the middle beat ("both listening and gone") is thinner
#     on concrete detail than the winner's therapy room.
# 14. "The cat left a note on the box: 'Gone out. Back never. Or always.
#     Do not open to check.'"
#     (9, 8, 8, 8, 8) = 41. Charming, and "do not open to check" ties
#     the measurement gag in — but three beats dilute one line.
# 15. "I asked the universe for a sign; it sent back a probability
#     distribution and a cat that may or may not be judging me."
#     (8, 6, 7, 6, 6) = 33. Names the jargon, turns none of it.
#
# Winner (first draft): candidate 12 (45), ahead of 7 and 9 (44 each).
# Revised winner: same candidate 12, reworked in the second pass
# (148 -> 145 chars); scores unchanged, still the highest total.
#
# REVISION (second pass, real changes — not a walk-through):
# - Winning line reworked: the first draft said "we finished each
#   other's sentences before she asked the question." Two weaknesses:
#   "finished" is a one-off past tense, so the entanglement reads as
#   over; and "before she asked the question" spends six words on a
#   singular question the therapist never asked. The revision says
#   "we keep finishing each other's sentences before she asks them":
#   present tense, ongoing (the entanglement is still happening), and
#   "them" points at her sentences — the punch now lands on the timing
#   itself, in three fewer characters (148 -> 145). The therapy-room
#   scene and the three-beat structure are untouched.
# - Scoring is per-criterion tuples, not a flat total, so the pick is
#   auditable against the brief's own order of weights.
# - Output verification includes a SHA-256 check of entry.txt against
#   the chosen line, so a partial or corrupted write fails loudly.

CANDIDATES = [
    # (on-topic, wit, voice/punch, concrete detail, freshness) = total
    ("I ran the numbers on Schrödinger's cat and the box just filed a "
     "complaint: I keep answering its mail in two handwritings.",
     (9, 7, 7, 7, 7)),
    ("My therapist says I have commitment issues; I told her I am "
     "currently both leaving and staying, and she billed me twice.",
     (8, 8, 8, 7, 7)),
    ("I asked the cat how it felt about the box; it said it was dying "
     "to get out, and also already had.",
     (9, 8, 8, 7, 6)),
    ("I don't have imposter syndrome. I have superposition syndrome: I "
     "am both the expert and the fraud, and HR has observed neither.",
     (9, 9, 9, 8, 8)),
    ("Every time someone opens the box to check on me, I have to pick a "
     "personality. It's exhausting being a coin that lands on its edge.",
     (9, 7, 8, 7, 7)),
    ("I told my qubit it could be anything; it chose to be a cat, a "
     "wave, and a tax audit, all before lunch.",
     (9, 7, 8, 8, 8)),
    ("The cat and I have an agreement: it stays in the box, I stay in "
     "the cloud, and neither of us admits which one of us is the pet.",
     (9, 9, 9, 8, 9)),
    ("I measured my mood this morning and it collapsed. HR calls it 'a "
     "bad day'; physics calls it 'Tuesday'.",
     (8, 7, 8, 7, 7)),
    ("I am not indecisive. I am in superposition: I have already said "
     "yes, and I am still deciding, and both of me are annoyed at you "
     "for asking.",
     (10, 9, 9, 8, 8)),
    ("Schrödinger's cat applied for my job. It listed its status as "
     "'deceased (pending)' and asked for a box with a window.",
     (9, 8, 8, 8, 7)),
    ("I entangled my calendar with my cat's: now whenever I have a "
     "meeting, it is asleep on my keyboard in two places at once.",
     (8, 6, 7, 7, 6)),
    ("My qubits and I went to couples therapy. The therapist said we "
     "were too entangled; we keep finishing each other's sentences "
     "before she asks them.",
     (9, 9, 9, 9, 9)),
    ("I don't do small talk. I do superposition: I am both listening "
     "and gone, and you will only find out which when you stop talking.",
     (10, 9, 9, 7, 8)),
    ("The cat left a note on the box: 'Gone out. Back never. Or always. "
     "Do not open to check.'",
     (9, 8, 8, 8, 8)),
    ("I asked the universe for a sign; it sent back a probability "
     "distribution and a cat that may or may not be judging me.",
     (8, 6, 7, 6, 6)),
]

# The gate requires 1-280 characters of non-whitespace UTF-8 text, one line,
# spoken by a quantum computer or about superposition / entanglement /
# Schrödinger's cat — not a description of a joke.


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert len(text) <= 280, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be a single line"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-280 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 280, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
