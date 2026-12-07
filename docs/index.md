---
title: "Schmeh Top-50 triage: Gun Wa (1889) exclusion ledger and the Chinese gold bars uniformity test"
---

# Calibrated attacks on the remaining Schmeh Top-50 ciphers

Code: <https://github.com/Frostbyrne/schmeh-triage>. Every claim below has a script in `src/` and an output in `results/`.

## 1. Triage (status as of 7 December 2026)

Many entries on Klaus Schmeh's Top-50 list have been solved since late 2026, several of them with AI assistance; Schmeh calls this the "Cryptocalypse". Among the entries not owned by other projects, the most tractable are:

| Item | Length | Status | Verdict here |
|---|---|---|---|
| **Gun Wa cryptogram** (Denver, 1889) | 81 letters | Unsolved; Schmeh, Dunin and Leach invited solvers (30 Nov 2026) | **Main target**: exclusion ledger below |
| **Chinese gold bars** | 263 letters | Unsolved since 1996 | **Shown not to be ciphertext of natural language** (§3) |
| Lima, Ohio robbery (1916) | ~92 letters | Unsolved | Too short, and transcription variants need resolving first; not attacked |
| DCT Reloaded #3 | Several hundred letters | Unsolved (Lasry: infeasible) | Modern designed challenge; out of scope |
| Kryptos K4 | 97 letters | Plaintext privately held | Not attacked |

The full triage of every remaining Top-50 and Cipher Mysteries item is in `results/triage.md`.

## 2. Gun Wa (1889): what it is not

```
METXHZJTJGHXNYIDKATJGWEUAVXLDKXLDKXVDUEOTTOQPFMQJDLTOQVAOEPAKFEILXHYMPXTOFWEIFJDV
```

We verified the transcription against the newspaper image on Schmeh's post: 81 letters, in a 9×9-compatible length.

**Features:**
- IC 0.0435.
- B, C, R and S are absent; P(at least 4 letters missing | 81 uniform letters) = 0.013.
- Kasiski: TJG repeats at distance 11, TOQ at 10, and XLDKX at 4.
- The doubled XLDKX/LDKX straddles a newspaper line break, so it may be a compositor's duplication. We therefore also test a 77-letter variant with the repeat removed.

**Method.** Every hypothesis is tested with a solver whose power was first measured on held-out English (books not used to train the quadgram model), encrypted the same way at length 81. "Excluded" means the solver recovers such English with high power, and the Gun Wa decryptions score in the garbage range. English decryptions score −3.8 to −4.35 log₁₀ per quadgram; garbage scores −5 or lower.

| Hypothesis (English plaintext) | Calibrated power at 81 letters | Best Gun Wa score | Verdict |
|---|---|---|---|
| Monoalphabetic substitution, with or without any letter transposition | Profile test: 0 of 200,000 English windows reach IC ≤ 0.0435 | n/a | **Excluded** (p < 5×10⁻⁶) |
| Vigenère, periods 1–20 (both variants) | 4/4 recovered at periods 5 and 11 | −4.9 at period 19; ≤ −5.2 elsewhere | **Excluded** |
| Beaufort, periods 1–20 (both variants) | 4/4 at periods 5 and 11 | ≤ −5.8 | **Excluded** |
| Porta, periods 1–20 (both variants) | (same solver) | ≤ −5.6 | **Excluded** |
| Autokey, plaintext- and ciphertext-keyed, Vigenère and Beaufort, primer 1–15 | 3/3 at primer 4 and 9 | −5.5 | **Excluded** |
| 9×9 grid route transposition (16 routes × read/write) + Vigenère, Beaufort (periods 1–12) or autokey | (component solvers as above) | −5.5 | **Excluded** |
| Quagmire I/II/III with a **dictionary-keyword** alphabet (53,285 keywords), periods 1–15 | 3/3: planted keyword ranked first among 101 | −5.00 (best of 2,397,825 runs). A shuffled-ciphertext null over 3,806 keywords reaches −5.07. No decryption reads as English | **Excluded** (100% keyword coverage) |
| Quagmire IV with two keywords from 61 advertisement-related words | (as above) | −5.41 | **Excluded** for those keywords |
| Quagmire III/IV with *arbitrary* mixed alphabets | **0/4**: underdetermined at 81 letters | n/a | **Not testable** at this length |
| Homophonic substitution with letters | **0/4**: degenerate fills | n/a | **Not testable** |
| Playfair / two-square | n/a | n/a | **Excluded structurally**: odd length, and a doubled TT inside a digraph |

**What remains open:** non-keyword mixed-alphabet polyalphabetics, homophonic or nomenclator systems, codebooks (commercial codes were common in 1889), non-English plaintext, and multi-stage constructions. The 0/4 calibration rows show that no solver can confirm or exclude the first two at 81 letters without extra constraints such as a crib. A crib from the advertisement's context (product names, the address 1629 Larimer, "Chinese remedies") is the most promising lever, and Schmeh, Dunin and Leach hold background that may supply one.

## 3. Chinese gold bars: too uniform to be a cipher of language

The 16 lines (263 letters, transcription from McCurley via Schmeh) have letter counts of exactly 10 for 22 letters. The others are E 11, I 13, S 11, O 9 and T 9.

Any cipher whose output letters behave like independent draws gives a multinomial count vector at least as dispersed as uniform sampling. That covers monoalphabetic and polyalphabetic ciphers, running keys, and even a one-time pad. The observed χ² against uniform is **1.25 on 25 df**. No draw in a million uniform multinomial draws was that even, and the χ² lower tail is **p ≈ 9×10⁻¹³**.

Transposition of a natural-language text would instead keep the language's uneven profile. The counts therefore point to a **constructed, balanced sequence**: 26 × 10 = 260 letters, with three extra letters or misreadings, cut into lines of 8–25 letters. Examples would be a filler or key table, or a fabrication. They do not point to an encrypted message.

This fits the provenance doubts already raised: the aircraft on the bar post-dates 1933, and the claimants no longer respond. *It does not prove fraud.* It shows only that decrypting these lines as text is the wrong question.

## Limitations

- Gun Wa tests assume English plaintext.
- Calibration used 3–4 trials per configuration.
- The keyword dictionary is English-centric.
- The "excluded" verdicts are conditional on the cipher class as defined, for example a standard tableau for Vigenère.

*Prepared with AI assistance (Claude). Corrections welcome via issues.*
