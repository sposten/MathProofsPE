# MathProofsPE — The "Pro Enough" Guide to Mathematical Proofs

A friendly, zero-gatekeeping, deeply practical guide to reading, designing, writing, and verifying mathematical proofs—from logic, quantifiers, contradiction, and induction to loop invariants, **Lean 4**, and **The Fibonacci & Euclid Proof Portfolio**.

## Files in This Repository

- **[`pro-enough-mathematical-proofs-guide.md`](pro-enough-mathematical-proofs-guide.md)** — Full Markdown source (34 sections across 6 parts, 4 appendices, 7 custom SVG figures, 7 Mermaid diagrams, and hands-on exercises).
- **[`pro-enough-mathematical-proofs-guide.html`](pro-enough-mathematical-proofs-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures, MathJax equations, and Mermaid diagrams inlined).
- **[`pro-enough-mathematical-proofs-guide.pdf`](pro-enough-mathematical-proofs-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/`](code/)** — Complete, zero-dependency Python 3 verification script ([`verify_proofs.py`](code/verify_proofs.py)) checking all numerical counterexamples, loop invariants, Fibonacci identities, Euclid's GCD step counts, Lamé's bound, and exercise spot checks.

## What's Inside

1. **Part 1: Why Proofs Exist and Speaking the Language (§1–§6)** — Why ten million examples aren't a proof (Euler's $n^2+n+41$, Fermat's $F_5$, Pólya's conjecture at $906{,}150{,}257$, Borwein integrals, and a 90-second history from Euclid to Lean 4), definitions vs. axioms/theorems/lemmas/corollaries, implication, vacuous truth, converse/inverse/contrapositive, biconditionals & De Morgan's laws, quantifiers & mechanical negation, and using Python to hunt counterexamples before proving.
2. **Part 2: The Core Proof Toolbox (§7–§13)** — Direct proof, proof by contrapositive, proof by contradiction ($\sqrt{2}$ irrational and Euclid's infinitely many primes), proof by cases, parity, modular arithmetic & WLOG, disproof and counterexamples, constructive vs. non-constructive existence ($\sqrt{2}^{\sqrt{2}}$) & uniqueness, and weak/strong induction, Well-Ordering, and the "all horses are the same color" fallacy.
3. **Part 3: Proving Things About Core Mathematical Objects (§14–§20)** — Set proofs (element-chasing, double inclusion, power sets & Cartesian products), function proofs (injective, surjective, bijective, compositions & inverses), equivalence relations & partitions (congruence mod $n$), divisibility, Division Algorithm, Bézout's Identity & Euclid's Lemma, Pigeonhole Principle & combinatorial double-counting, cardinality, Hilbert's Hotel & Cantor's diagonalization, and a calm first taste of $\varepsilon$-$\delta$ analysis proofs.
4. **Part 4: Craft, Software Verification, and Modern Proofs (§21–§24)** — Active proof reading, writing clean proof prose (reversing scratchwork, signposting, variable hygiene), loop invariants & termination proofs for binary search and insertion sort, and computer-assisted proofs from the Four-Color Theorem and Flyspeck to Lean 4, Mathlib, and the December 2026 AI-assisted formalization frontier.
5. **Part 5: Running Project — The Fibonacci and Euclid Proof Portfolio (§25–§30)** — Six interlocking theorems verified in Python: exploratory conjecturing, Fibonacci parity ($F_n$ even iff $3 \mid n$), weak induction for sums and Cassini's Identity, strong induction for Binet's Formula and golden-ratio bounds, contradiction & Cassini proofs that consecutive Fibonacci numbers are coprime, and a full loop-invariant + Lamé's Theorem worst-case proof for Euclid's GCD algorithm (plus a Lean 4 preview).
6. **Part 6: Strategy, Intuition, and Troubleshooting (§31–§34)** — Pólya's four steps and five heuristics (including strengthening induction hypotheses), choosing the right proof method on sight, avoiding six classic fallacies, and a symptom-to-action **"My Proof Is Stuck (or Probably Wrong), Now What?"** troubleshooting playbook.
7. **Appendices A–D** — Mathematical Proofs Cheat Sheet, complete A–Z Glossary, Where to Learn More, and Worked Answers to all 34 Try It Yourself Exercises.

## Build

Regenerate the SVG figures, run the Python proof verifier, and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 figures/make_figures.py
python3 code/verify_proofs.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-mathematical-proofs-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-mathematical-proofs-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
