# schmeh-triage

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25011770.svg)](https://doi.org/10.5281/zenodo.25011770)

**Calibrated attacks on the unsolved ciphers still open from Klaus Schmeh's Top-50 list.**

Write-up: **https://frostbyrne.github.io/schmeh-triage/**

## Gun Wa cryptogram (Denver, 1889; 81 letters)

This is an exclusion ledger. For each class, the solver's power was first measured on encrypted held-out English of the same length (81 letters).

**Excluded:**
- monoalphabetic substitution, with or without any transposition (p < 5×10⁻⁶)
- Vigenère, Beaufort and Porta, periods 1–20
- autokey, primer lengths 1–15
- 9×9 grid routes combined with a polyalphabetic layer
- keyword-alphabet Quagmire I–III over 53,285 keywords (2.4 million runs on GitHub Actions)
- Quagmire IV with advertisement-related keywords
- Playfair, which is ruled out structurally

**Not testable at 81 letters:** arbitrary mixed alphabets and homophonic systems. Calibrated power is 0/4 for both.

## Chinese gold bars (263 letters)

Letter counts are flat to χ² = 1.25 on 25 df (p ≈ 9×10⁻¹³). That is too uniform to be ciphertext of language under any standard cipher, so the text is most likely a constructed, balanced letter sequence.

Triage of all remaining items: `results/triage.md`. Code: MIT. Results: CC0.
