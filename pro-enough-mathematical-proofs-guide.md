# The "Pro Enough" Guide to Mathematical Proofs

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

If you have ever stared at a textbook proof that skipped five lines of algebra with *"it is easily seen that..."* and wondered whether you missed a secret class, this guide is for you. High-school math teaches computation: factor a quadratic, take a derivative, solve a system. Then college discrete math, linear algebra, analysis, or algorithms hands you a blank page and says *"Prove that for every integer $n$..."*—without explaining how anyone actually gets started.

Here is the secret textbooks hide by printing only the finished product: almost nobody writes a proof cleanly top to bottom on the first try. Working mathematicians scribble backward from the conclusion, test tiny cases like $n = 0, 1, 2$ in Python to make sure the claim is even true, chase dead ends, and only *then* rewrite the argument in crisp forward order. Proof-writing is not an innate superpower; it is a small toolkit of repeatable engineering patterns—unpacking definitions, flipping contrapositives, setting contradiction traps, running induction dominoes, and chasing set elements—that you can learn deliberately and apply on sight.

Being **"pro enough"** at mathematical proofs means you can read formal statements without flinching, negate quantified claims mechanically, match a theorem's shape to the right proof technique, write watertight arguments without logical gaps, verify conjectures with Python before wasting time on false claims, and audit proofs (including algorithms and AI-generated math) for hidden traps. High-school algebra and curiosity are the only prerequisites.

In **Part 1**, we see why examples can lie and learn the exact grammar of logic and quantifiers. **Part 2** builds the core proof toolbox: direct proof, contrapositive, contradiction, cases, counterexamples, existence/uniqueness, and induction. **Part 3** applies those tools to sets, functions, equivalence relations, divisibility, combinatorics, infinite cardinalities, and $\varepsilon$-$\delta$ limits. **Part 4** covers active reading, clean proof prose, loop invariants for software verification, and computer-checked proofs in Lean 4. **Part 5** ties everything together in our running project, **The Fibonacci & Euclid Proof Portfolio**, proving six interlocking theorems from Fibonacci parity and Cassini's identity to Binet's formula, coprimality, and Lamé's worst-case step bound for Euclid's GCD algorithm. **Part 6** delivers strategy heuristics, classic fallacies, and a troubleshooting playbook, followed by four practical appendices.

*Last updated: December 2026. Classical proof methods are timeless, while computer-assisted proof tools (Lean 4, Mathlib, and AI-assisted formalization workflows) evolve rapidly; check current documentation for the latest Lean syntax and library names.*

---

## Part 1: Why Proofs Exist and Speaking the Language

### 1. Why Checking Ten Million Examples Isn't a Proof

In software engineering, ten million passing tests usually means it is time to ship. In mathematics, ten million passing tests is still just a strong hint—never a proof. Mathematical patterns can hold for dozens, thousands, or hundreds of millions of cases and then quietly collapse.

Consider Leonhard Euler's famous 1772 polynomial:

$$
f(n) = n^2 + n + 41
$$

Test $n = 0, 1, 2, \dots, 39$: you get $41, 43, 47, 53, \dots, 1601$—forty prime numbers in a row! Then you reach $n = 40$:

$$
f(40) = 40^2 + 40 + 41 = 1681 = 41 \times 41
$$

Composite. Forty straight hits vanished the instant one counterexample appeared.

Pierre de Fermat fell into an even bigger trap with $F_k = 2^{2^k} + 1$. Checking $F_0 = 3$, $F_1 = 5$, $F_2 = 17$, $F_3 = 257$, and $F_4 = 65{,}537$—all prime—he conjectured in 1650 that every $F_k$ is prime. In 1732, Euler factored the very next term by hand:

$$
F_5 = 2^{32} + 1 = 4{,}294{,}967{,}297 = 641 \times 6{,}700{,}417
$$

No prime Fermat number beyond $F_4$ has ever been found.

Still think "a million checks is close enough"? In 1919, George Pólya conjectured that for every integer $n \ge 2$, at least half of the integers from $1$ to $n$ have an odd number of prime factors (counted with multiplicity). It held past $1{,}000{,}000$, past $100{,}000{,}000$, and past $900{,}000{,}000$. In 1958, C. Brian Haselgrove proved **Pólya's conjecture** is false, and in 1980 Minoru Tanaka pinned down the smallest counterexample:

$$
n = 906{,}150{,}257
$$

Similarly, the **Borwein integrals** ($\int_0^\infty \frac{\sin x}{x}\,dx$, $\int_0^\infty \frac{\sin x}{x}\frac{\sin(x/3)}{x/3}\,dx$, up through $1/13$) equal *exactly* $\pi/2$ for the first seven terms before unexpectedly dropping below $\pi/2$ by roughly $2.31 \times 10^{-11}$ on the eighth!

Let's verify Euler's polynomial and Fermat's $F_5$ in Python:

```python
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

first_fail = next(n for n in range(100) if not is_prime(n * n + n + 41))
print("Euler first failure:", first_fail, "->", first_fail**2 + first_fail + 41)
print("Fermat F_5 factored:", 2**32 + 1 == 641 * 6_700_417)
```

Output:

```text
Euler first failure: 40 -> 1681
Fermat F_5 factored: True
```

#### A 90-Second History of Proof

Ancient Babylonian and Egyptian mathematics collected working recipes. Around 300 BCE, **Euclid of Alexandria** revolutionized human thought with *The Elements*, starting from explicit definitions and axioms and deducing hundreds of theorems strictly by logic. In the 1800s, paradoxes in infinite series forced Cauchy, Weierstrass, Dedekind, and Cantor to rebuild calculus on airtight $\varepsilon$-$\delta$ and set-theoretic foundations. Around 1900, Bertrand Russell's paradox in naive set theory prompted formal axiom systems (ZFC), and in the 1930s Gödel and Turing linked formal proof to computability. Today, proof assistants like **Lean 4** and **Rocq** (formerly Coq) verify proofs step by step in software—yet the core mission since Euclid is unchanged: leave zero room for a hidden counterexample at $n = 906{,}150{,}257$.

> [!NOTE]
> **Testing vs. Proving:** Python testing is your metal detector—it catches false claims fast—while a proof is the deed proving no counterexample can ever exist.

> **Try It Yourself (3 mins):** Test the claim *"Whenever $n$ is prime, $2^n - 1$ is prime"* for $n = 2, 3, 5, 7, 11$. Find the smallest prime $n$ that breaks it and factor $2^n - 1$.

---

### 2. Definitions, Axioms, Theorems, Lemmas, and Corollaries

Roughly 70% of introductory proofs require zero clever tricks—only **unpacking definitions** into algebra. Think of definitions not as vocabulary flashcards, but as the executable source code of every theorem.

| Term | Plain-English Meaning | Software Analogy |
|---|---|---|
| **Definition** | Exact, unambiguous rule naming a property or object. | A `struct` or `interface` spec. |
| **Axiom** | Foundational rule accepted without proof as starting ground. | CPU instruction set / language spec. |
| **Theorem** | Major mathematical statement rigorously proved from axioms/definitions. | Verified flagship library feature. |
| **Lemma** | Smaller helper theorem proved as a stepping stone to a theorem. | Private helper function. |
| **Corollary** | Result dropping out almost immediately from a proved theorem. | One-line wrapper around a core API. |

You will also meet **Proposition** (a solid medium-sized theorem) and **Conjecture** (a claim believed true but still unproved, like Goldbach's conjecture).

#### Five Core Definitions You Will Unpack Constantly

Every formal definition converts a fuzzy English word into an equation you can manipulate:

- **Even integer:** $n \in \mathbb{Z}$ is even if $\exists k \in \mathbb{Z}$ such that $n = 2k$.
- **Odd integer:** $n \in \mathbb{Z}$ is odd if $\exists k \in \mathbb{Z}$ such that $n = 2k + 1$.
- **Divisibility ($a \mid b$):** For $a, b \in \mathbb{Z}$, $a$ divides $b$ if $\exists k \in \mathbb{Z}$ such that $b = ak$. Caution: $a \mid b$ is a *true/false relation*, NOT the fraction $b/a$. Notice $3 \mid 0$ is true ($0 = 3 \cdot 0$), while $0 \mid 3$ is false.
- **Rational number ($\mathbb{Q}$):** $r \in \mathbb{R}$ is rational if $\exists p, q \in \mathbb{Z}$ with $q \ne 0$ such that $r = p/q$.
- **Prime number:** An integer $p > 1$ whose only positive divisors are $1$ and $p$. Excluding $1$ keeps prime factorization unique ($6 = 2 \cdot 3$, not $1 \cdot 1 \cdot 2 \cdot 3$).

> [!TIP]
> **Definitions Are Always Two-Way:** Even though textbooks write *"An integer $n$ is even **if** $n = 2k$,"* definitions always mean **if and only if**. You can unpack "even" into $2k$, and pack $2(\text{integer})$ straight back into "even."

Watch unpacking work on *"If $a \mid b$ and $b \mid c$, then $a \mid c$"*:

1. Unpack $a \mid b \implies b = aj$ for some $j \in \mathbb{Z}$.
2. Unpack $b \mid c \implies c = bk$ for some $k \in \mathbb{Z}$ (always use a *fresh* letter!).
3. Substitute: $c = (aj)k = a(jk)$. Since $jk \in \mathbb{Z}$, $a \mid c$. Done!

> **Try It Yourself (4 mins):** Using only the formal definitions above: (1) Is $0$ even? (2) Find the exact integer $k$ showing $-7$ is odd. (3) Check whether $5 \mid -15$ and $-5 \mid 0$. (4) Unpack $m + n$ when $m$ and $n$ are both odd (using different letters).

---

### 3. Implication, Vacuous Truth, Converse, Inverse, and Contrapositive

Most theorems take the shape of an **implication**:

$$
\text{If } P, \text{ then } Q \qquad (P \Rightarrow Q)
$$

Here $P$ is the **hypothesis** (antecedent) and $Q$ is the **conclusion** (consequent). All of these English phrases mean the exact same arrow $P \Rightarrow Q$: *"$P$ implies $Q$,"* *"$Q$ if $P$,"* *"$P$ is sufficient for $Q$,"* *"$Q$ is necessary for $P$,"* and *"$P$ only if $Q$."*

#### The Promise Analogy and Vacuous Truth

Think of $P \Rightarrow Q$ as a promise: *"If it rains ($P$), I will lend you my umbrella ($Q$)."* The **only** way I break my promise is when $P$ is True and $Q$ is False:

| $P$ | $Q$ | $P \Rightarrow Q$ | Promise Kept? |
|---|---|---|---|
| True | True | **True** | Rained; lent umbrella. |
| True | False | **False** | Rained; left you soaked (**broken!**). |
| False | True | **True** | Sunny; lent umbrella anyway. |
| False | False | **True** | Sunny; kept umbrella. |

```mermaid
flowchart TD
    A["Check hypothesis P"] --> B{"Is P true?"}
    B -- "No (P is false)" --> C["P => Q is VACUOUSLY TRUE"]
    B -- "Yes (P is true)" --> D{"Is Q true?"}
    D -- "Yes (Q is true)" --> E["P => Q is TRUE (promise kept)"]
    D -- "No (Q is false)" --> F["P => Q is FALSE (counterexample!)"]
```

Whenever $P$ is false, $P \Rightarrow Q$ is **vacuously true**. Math *needs* vacuous truth: otherwise $n = 3$ would "falsify" the true theorem *"For every integer $n$, if $n > 10$, then $n^2 > 100$"* simply because $3 > 10$ is false! Vacuous truth also makes the empty set $\emptyset$ a subset of every set $A$ ($x \in \emptyset \Rightarrow x \in A$ never has a true hypothesis).

#### Converse, Inverse, and Contrapositive

Every implication $P \Rightarrow Q$ has three siblings (where $\neg P$ means "not $P$"):

- **Converse:** $Q \Rightarrow P$ (reverse direction — NOT equivalent!)
- **Inverse:** $\neg P \Rightarrow \neg Q$ (negate both sides — equivalent to converse, NOT original!)
- **Contrapositive:** $\neg Q \Rightarrow \neg P$ (reverse AND negate — **100% equivalent to original!**)

![The four variations of an implication showing equivalence pairs](figures/fig01_implication_quadrant.svg)

*Figure 1. The implication quadrant. Diagonal pairs are always logically equivalent; horizontal and vertical neighbors are independent.*

We write $(P \Rightarrow Q) \equiv (\neg Q \Rightarrow \neg P) \equiv (\neg P \lor Q)$. Confusing the converse with the original is a classic fallacy, while replacing an implication with its contrapositive is one of the sharpest proof tools in Part 2 (§8).

> **Try It Yourself (4 mins):** For *"If an integer $n$ ends in the digit $5$, then $n$ is divisible by $5$"*: (1) Write its converse, inverse, and contrapositive. (2) Mark each True or False, giving one counterexample for every False statement.

---

### 4. Biconditionals, Conjunctions, Disjunctions, and De Morgan's Laws

Compound statements are built from five logical connectives *(The "Pro Enough" Guide to Discrete Math goes deeper into Boolean algebra and logic circuits)*:

| Symbol | Name | Plain English | True When |
|---|---|---|---|
| $\neg P$ | Negation | not $P$ | $P$ is False |
| $P \land Q$ | Conjunction | $P$ and $Q$ | **Both** $P$ and $Q$ are True |
| $P \lor Q$ | Disjunction | $P$ or $Q$ (inclusive) | $P$, $Q$, or **both** are True |
| $P \Rightarrow Q$ | Implication | if $P$, then $Q$ | Always except $P$ True, $Q$ False |
| $P \iff Q$ | Biconditional | $P$ if and only if $Q$ ("iff") | $P$ and $Q$ have the **same** truth value |

In mathematics, **"or" ($\lor$) is always inclusive** ($P$, $Q$, or both) unless "but not both" (exclusive or) is explicitly stated.

#### Proving a Biconditional ($P \iff Q$)

Because $(P \iff Q) \equiv (P \Rightarrow Q) \land (Q \Rightarrow P)$, proving "$P$ iff $Q$" requires **two directions**:

1. **($\Rightarrow$):** Assume $P$, prove $Q$.
2. **($\Leftarrow$):** Assume $Q$, prove $P$.

Never chain $\iff$ symbols across an irreversible step like $x = 3 \Rightarrow x^2 = 9$ (since $x^2 = 9$ allows $x = -3$). Split cleanly into two halves unless every step genuinely reverses.

#### De Morgan's Laws and Negating Implications

Three equivalences handle almost every negation in proof writing:

$$
\begin{aligned}
\neg(P \land Q) &\equiv (\neg P) \lor (\neg Q) \\
\neg(P \lor Q) &\equiv (\neg P) \land (\neg Q) \\
\neg(P \Rightarrow Q) &\equiv P \land (\neg Q)
\end{aligned}
$$

**De Morgan's Laws** flip $\land$ to $\lor$ and $\lor$ to $\land$: denying "$x > 0$ or $y > 0$" yields "$x \le 0$ and $y \le 0$." And look at the third rule: **the negation of an implication is NOT another implication!** The only way to falsify $P \Rightarrow Q$ is for $P$ to be **true** AND $Q$ to be **false**: $\neg(P \Rightarrow Q) \equiv \neg(\neg P \lor Q) \equiv P \land \neg Q$.

```python
for p in (False, True):
    for q in (False, True):
        assert (not (p and q)) == ((not p) or (not q))
        assert (not (p or q)) == ((not p) and (not q))
        assert (not ((not p) or q)) == (p and (not q))
print("De Morgan and implication negation verified.")
```

> [!CAUTION]
> **Common Trap:** Negating *"If $n$ is prime, then $n$ is odd"* does NOT give *"If $n$ is prime, then $n$ is even"* (both are false!). Its true negation is *"There exists a prime $n$ that is even"* (true, witnessed by $n = 2$).

> **Try It Yourself (4 mins):** Push negation completely inside each statement: (1) "$x > 0$ and $y \le 5$." (2) "$2 \mid n$ or $3 \mid n$." (3) "If $f$ is differentiable at $0$, then $f$ is continuous at $0$."

---

### 5. Quantifiers, Order Matters, and Mechanical Negation

An open sentence like "$x^2 > x$" has no truth value until you bind $x$ over a **domain** (such as $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$) using a **quantifier**:

- **Universal ($\forall$):** *"for all / for every"* — $\forall x \in S,\ P(x)$ holds for every element in $S$.
- **Existential ($\exists$):** *"there exists / for some"* — $\exists x \in S,\ P(x)$ holds for at least one element in $S$.
- **Unique existence ($\exists!$):** *"there exists a unique"* — at least one, and no two distinct ones.

Always check the domain: $\exists x,\ 2x = 1$ is false in $\mathbb{Z}$ and true in $\mathbb{Q}$.

#### Why Swapping $\forall$ and $\exists$ Changes Truth

Like quantifiers commute ($\forall x \forall y \equiv \forall y \forall x$), but **mixed quantifiers never commute**. Play it as a left-to-right game: $\forall$ is an adversary who picks first; $\exists$ is you, reacting second.

1. $\forall x \ \exists y \ (x + y = 0)$ on $\{-2,-1,0,1,2\}$: adversary hands you $x$; you pick $y = -x$. **TRUE.**
2. $\exists y \ \forall x \ (x + y = 0)$: you must announce ONE magic $y$ that works for every $x$ simultaneously. Impossible! **FALSE.**

![Truth grid comparing universal-existential and existential-universal quantifier order](figures/fig02_quantifier_game.svg)

*Figure 2. $\forall x \exists y$ requires at least one `T` in every row ($y$ may depend on $x$); $\exists y \forall x$ demands a single column of all `T`s.*

#### Mechanical Quantifier Negation

Negation flips $\forall \leftrightarrow \exists$ while leaving every domain untouched:

$$
\begin{aligned}
\neg\bigl(\forall x \in S,\ P(x)\bigr) &\equiv \exists x \in S,\ \neg P(x) \\
\neg\bigl(\exists x \in S,\ P(x)\bigr) &\equiv \forall x \in S,\ \neg P(x)
\end{aligned}
$$

```mermaid
flowchart LR
    A["Put negation in front"] --> B["Flip each quantifier: forall <-> exists"]
    B --> C["Keep every domain S unchanged"]
    C --> D["Move negation past quantifiers into predicate"]
    D --> E["Apply De Morgan and not(P => Q) = P and not Q"]
```

Run this pipeline on the calculus limit definition $\lim_{x \to a} f(x) = L$:

$$
\begin{aligned}
\forall \varepsilon > 0,\ \exists \delta > 0,\ \forall x \in \mathbb{R}, \\
\bigl(0 < |x - a| < \delta \Rightarrow |f(x) - L| < \varepsilon\bigr)
\end{aligned}
$$

Flipping each quantifier left to right and negating $P \Rightarrow Q$ to $P \land \neg Q$ immediately produces $\lim_{x \to a} f(x) \ne L$:

$$
\begin{aligned}
\exists \varepsilon > 0,\ \forall \delta > 0,\ \exists x \in \mathbb{R}, \\
\bigl(0 < |x - a| < \delta \ \land \ |f(x) - L| \ge \varepsilon\bigr)
\end{aligned}
$$

Zero guesswork—pure mechanical translation.

> **Try It Yourself (4 mins):** Mechanically negate each statement: (1) $\forall n \in \mathbb{Z},\ \exists m \in \mathbb{Z},\ m > n$. (2) $\exists M \in \mathbb{R},\ \forall x \in S,\ |f(x)| \le M$. (3) *"Every integer divisible by $6$ is divisible by $2$ and divisible by $3$."*

---

### 6. Your Proof Scratchpad and Python Sanity-Check Toolkit

Before spending an hour proving a claim, ask an engineer's question: **is it even true?** Python 3's standard library (arbitrary-precision `int`, `math`, `fractions`) is the fastest proof scratchpad on earth. *(For symbolic algebra, you can also run `uv run --no-project --with sympy python` or sketch on Desmos/GeoGebra; see The "Pro Enough" New User's Guide to Linux for terminal setup.)*

Here is a 15-line conjecture tester that throws small, negative, and boundary inputs at any claim:

```python
def test_conjecture(name: str, domain, predicate) -> None:
    for x in domain:
        if not predicate(x):
            print(f"[FALSE] {name} failed at x = {x!r}")
            return
    print(f"[OK so far] {name} held on {len(domain)} tested cases.")

test_conjecture("6 | (n^3 - n)", range(-500, 501), lambda n: (n**3 - n) % 6 == 0)
test_conjecture(
    "n^2 + n + 17 prime",
    range(0, 100),
    lambda n: all((n*n + n + 17) % d != 0 for d in range(2, int((n*n + n + 17)**0.5) + 1)),
)
```

Output:

```text
[OK so far] 6 | (n^3 - n) held on 1001 tested cases.
[FALSE] n^2 + n + 17 prime failed at x = 16
```

In milliseconds, Python killed a false prime formula ($16^2 + 16 + 17 = 289 = 17^2$) and confirmed $6 \mid (n^3 - n)$ across negatives and zero. Notice the honest label `[OK so far]`: Python hunts counterexamples, reveals hidden formulas, and catches algebra bugs, while *you* supply the proof.

Throughout this guide, every numerical example, loop invariant, and Fibonacci/Euclid identity is verified by `code/verify_proofs.py` (standard library only):

```bash
python3 code/verify_proofs.py
```

> [!TIP]
> **Avoid Floating-Point Lies:** Use exact `int` and `fractions.Fraction` whenever testing algebraic identities—64-bit `float` introduces binary rounding (we will watch it break Binet's formula at $n = 71$ in §28).

> **Try It Yourself (4 mins):** Test two claims over `range(1, 50)` in Python: (1) *"The sum of the first $n$ odd positive integers equals $n^2$."* (2) *"For every $n \ge 1$, $n^2 - n + 11$ is prime."* Which survives, and what is the smallest counterexample to the other?

---

## Part 2: The Core Proof Toolbox

### 7. Direct Proof: Unpacking Definitions Step by Step

**Direct proof** is your default hammer for $\forall x \in S,\ P(x) \Rightarrow Q(x)$: pick a completely arbitrary $x \in S$, assume $P(x)$, unpack definitions, and push valid algebra forward until $Q(x)$ appears. Because your steps never relied on any special value of $x$, **universal generalization** extends the result to *every* $x \in S$.

![Proof technique selector matching statement shapes to opening moves](figures/fig03_proof_method_selector.svg)

*Figure 3. Statement shape mapped to proof method and opening move.*

#### Logical Skeleton

```text
Proof (Direct):
  1. Let x in S be arbitrary and assume P(x).
  2. Unpack definitions inside P(x).
  3. Deduce algebraically/logically until Q(x) matches its definition.
  4. Conclude Q(x).                                                   []
```

The closing box ($\square$, or **Q.E.D.**, *quod erat demonstrandum*) signals the proof is complete.

#### Worked Example: Scratchwork vs. Polished Proof

**Theorem:** *If $a$ and $b$ are odd integers, then $a^2 + b^2$ is even (and leaves remainder $2$ modulo $4$).*

**Scratchwork:** Write $a = 2m + 1$ and $b = 2n + 1$ (*different* letters $m, n \in \mathbb{Z}$!). Expand: $(2m+1)^2 + (2n+1)^2 = 4(m^2 + m + n^2 + n) + 2 = 2(2k + 1)$. Divisible by $2$, remainder $2$ mod $4$. Done!

**Polished Proof:**
Let $a$ and $b$ be arbitrary odd integers, so $a = 2m + 1$ and $b = 2n + 1$ for some $m, n \in \mathbb{Z}$. Then

$$
\begin{aligned}
a^2 + b^2 &= (2m + 1)^2 + (2n + 1)^2 \\
          &= 4(m^2 + m + n^2 + n) + 2
\end{aligned}
$$

Setting $k = m^2 + m + n^2 + n \in \mathbb{Z}$, we get $a^2 + b^2 = 2(2k + 1)$, which is even (since $2k + 1 \in \mathbb{Z}$), and $a^2 + b^2 = 4k + 2$ leaves remainder $2$ upon division by $4$. $\square$

> [!TIP]
> **Variable Hygiene:** Never write "$a = 2k + 1$ and $b = 2k + 1$"—reusing $k$ silently forces $a = b$! Always mint fresh letters ($m, n$) for independent existential definitions.

> **Try It Yourself (5 mins):** Prove directly that *"if $a$ is odd and $b$ is even, then $a^2 + 3b$ is odd."*

---

### 8. Proof by Contrapositive: Flipping the Arrow to Your Advantage

Try proving *"If $n^2$ is even, then $n$ is even"* directly: assuming $n^2 = 2k$ forces $n = \pm\sqrt{2k}$, dragging you out of the integers into ugly square roots. Because $(P \Rightarrow Q) \equiv (\neg Q \Rightarrow \neg P)$ (§3), **proof by contrapositive** flips the arrow and proves *"If $n$ is odd, then $n^2$ is odd"* instead—replacing square roots with squaring!

#### Logical Skeleton

```text
Proof (by Contrapositive):
  1. Announce: "We prove the contrapositive: if not Q(x), then not P(x)."
  2. Assume not Q(x) for an arbitrary x in S.
  3. Unpack definitions and deduce not P(x).
  4. Conclude P(x) => Q(x).                                           []
```

#### Worked Example

**Theorem:** *For every integer $n$, if $n^2$ is even, then $n$ is even.*

**Scratchwork:** Contrapositive: $n$ odd $\Rightarrow n^2$ odd. Set $n = 2k + 1$; square to get $2(2k^2 + 2k) + 1$.

**Polished Proof:**
We prove the contrapositive: if $n$ is odd, then $n^2$ is odd. Let $n$ be an arbitrary odd integer, so $n = 2k + 1$ for some $k \in \mathbb{Z}$. Then

$$
n^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1
$$

Since $2k^2 + 2k \in \mathbb{Z}$, $n^2$ is odd. By contrapositive equivalence, if $n^2$ is even, then $n$ is even. $\square$

Reach for contrapositive whenever: (1) $P$ has powers/sums while $Q$ is a bare variable ($3n + 2$ odd $\Rightarrow n$ odd); (2) $Q$ contains a negative like "not" or "irrational" (negating turns it positive); or (3) $Q$ is an "or" ($A \lor B$), because De Morgan negates it into two clean hypotheses ($\neg A \land \neg B$).

> **Try It Yourself (5 mins):** Prove by contrapositive: *"For $x, y \in \mathbb{R}$, if $x + y \ge 20$, then $x \ge 10$ or $y \ge 10$."*

---

### 9. Proof by Contradiction: Assuming the Impossible

When a statement claims something *cannot* exist ("$\sqrt{2}$ is irrational," "there is no largest prime"), there is no positive definition to unpack. **Proof by contradiction** (*reductio ad absurdum*) assumes the theorem is **false** ($\neg S$) and deduces an explicit impossibility ($R \land \neg R$—like "$1 = 0$" or a fraction in lowest terms sharing a factor of $2$). Because valid deductions from a true premise can never produce absurdity, $\neg S$ must be false, so $S$ is true.

#### Logical Skeleton

```text
Proof (by Contradiction):
  1. Suppose, for the sake of contradiction, that not S holds.
     (For P => Q, assume P AND not Q.)
  2. Deduce valid logical consequences until a clear clash (R and not R) occurs.
  3. State the contradiction explicitly and conclude S is true.       []
```

#### Classic 1: $\sqrt{2}$ Is Irrational

**Theorem:** *$\sqrt{2}$ is irrational.*

**Scratchwork:** Assume $\sqrt{2} = p/q$ in lowest terms ($\gcd(p, q) = 1$). Then $p^2 = 2q^2 \Rightarrow p$ even (§8) $\Rightarrow p = 2k \Rightarrow 4k^2 = 2q^2 \Rightarrow q^2 = 2k^2 \Rightarrow q$ even. Both $p, q$ divisible by $2$—contradicts lowest terms!

**Polished Proof:**
Suppose, for the sake of contradiction, that $\sqrt{2}$ is rational. Write $\sqrt{2} = p/q$ with $p, q \in \mathbb{Z}$, $q \ne 0$, reduced to lowest terms so $p$ and $q$ share no common factor greater than $1$. Squaring gives $p^2 = 2q^2$, so $p^2$ is even. By §8, $p$ is even: write $p = 2k$ ($k \in \mathbb{Z}$). Substituting gives

$$
4k^2 = 2q^2 \implies q^2 = 2k^2
$$

Thus $q^2$ is even, so $q$ is also even. Therefore $2$ divides both $p$ and $q$, contradicting lowest terms. Hence $\sqrt{2}$ is irrational. $\square$

#### Classic 2: Euclid's Infinitely Many Primes

*(For prime gaps and analytic number theory, see The "Pro Enough" Guide to Prime Numbers.)*

**Theorem (Euclid, ~300 BCE):** *There are infinitely many prime numbers.*

**Polished Proof:**
Suppose, for the sake of contradiction, that there are only finitely many primes $p_1, p_2, \dots, p_k$. Define

$$
N = p_1 p_2 \cdots p_k + 1
$$

Since $N \ge 3$, $N$ has at least one prime divisor $q$ (proved in §13). Because our finite list supposedly contains all primes, $q = p_i$ for some $i$, so $q$ divides $p_1 p_2 \cdots p_k$. Since $q$ divides both $N$ and $p_1 p_2 \cdots p_k$, $q$ must divide their difference $N - p_1 p_2 \cdots p_k = 1$. But no prime divides $1$, a contradiction. Thus there are infinitely many primes. $\square$

> [!WARNING]
> **Common Myth:** Euclid did **not** claim $p_1 \cdots p_k + 1$ is always prime! For the first six primes, $2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13 + 1 = 30{,}031 = 59 \times 509$ is composite. Euclid only needs *some* prime factor $q$ of $N$ (here $59$ or $509$), which cannot appear on the list because dividing $N$ by any listed prime leaves remainder $1$.

> **Try It Yourself (5 mins):** Prove by contradiction that $\sqrt{3}$ is irrational. *(First verify the lemma $3 \mid p^2 \Rightarrow 3 \mid p$ via contrapositive on $p = 3k + 1$ and $p = 3k + 2$.)*

---

### 10. Proof by Cases, Parity, Modular Arithmetic, and WLOG

When one formula cannot cover every object cleanly, **proof by cases** splits the domain into a finite list of **exhaustive** cases (zero gaps between them) and proves the conclusion in each.

The **Division Algorithm** (§17) guarantees that for any integer $n$ and modulus $m > 0$, $n = mq + r$ for unique integers $q, r$ with $0 \le r < m$. That supplies instant exhaustive splits: mod $2$ (even $2q$, odd $2q+1$), mod $3$ ($3q, 3q+1, 3q+2$), and mod $4$. We write $a \equiv b \pmod m$ ("congruent mod $m$") to mean $m \mid (a - b)$.

#### Worked Example: Perfect Squares Modulo 4

**Theorem:** *Every perfect square $n^2$ ($n \in \mathbb{Z}$) leaves remainder $0$ or $1$ upon division by $4$.*

**Polished Proof (by cases on parity):**
Let $n \in \mathbb{Z}$. Every integer is either even or odd:

- **Case 1 ($n = 2q$):** $n^2 = 4q^2 = 4(q^2) + 0 \equiv 0 \pmod 4$.
- **Case 2 ($n = 2q + 1$):** $n^2 = 4q^2 + 4q + 1 = 4(q^2 + q) + 1 \equiv 1 \pmod 4$.

Both exhaustive cases leave remainder $0$ or $1$ mod $4$. $\square$

Instant corollary: no integer of the form $4k + 3$ is a square—or even the sum of two squares (since $0+0, 0+1, 1+1$ can never reach $3 \pmod 4$)!

#### WLOG: "Without Loss of Generality"

When two cases are identical up to relabeling symmetric variables, avoid copy-pasting by writing **Without Loss of Generality (WLOG)**. For example, proving *"if $a$ and $b$ have opposite parity, then $a + b$ is odd"*: *"WLOG, assume $a$ is even and $b$ is odd (the reverse follows by swapping $a$ and $b$). Then $a + b = 2m + (2n + 1) = 2(m + n) + 1$, which is odd."* Only invoke WLOG when a genuine symmetry makes the omitted case truly identical.

> **Try It Yourself (5 mins):** Prove by cases that $6 \mid (n^3 - n)$ for every integer $n$ (factor $n^3 - n = (n - 1)n(n + 1)$ and check divisibility by $2$ and $3$).

---

### 11. Disproof and Counterexamples

To **disprove** a statement $S$, prove its negation $\neg S$ (§5):

| Claim to Disprove | Its Negation | Required Disproof |
|---|---|---|
| Universal: $\forall x \in S,\ P(x)$ | $\exists x \in S,\ \neg P(x)$ | **One concrete counterexample** $x_0 \in S$ where $P(x_0)$ fails. |
| Universal Implication: $\forall x,\ P(x) \Rightarrow Q(x)$ | $\exists x,\ P(x) \land \neg Q(x)$ | **One $x_0$** where $P(x_0)$ is **True** and $Q(x_0)$ is **False**. |
| Existential: $\exists x \in S,\ P(x)$ | $\forall x \in S,\ \neg P(x)$ | A **full universal proof** that *every* $x \in S$ fails $P(x)$! |

Never try to disprove an existential statement with a single example! Pointing at $n = 4$ does not disprove *"there exists an odd prime."*

#### Worked Examples

- **Disprove universal implication:** *"For all $a, b \in \mathbb{R}$, $a^2 = b^2 \Rightarrow a = b$."*
  **Disproof:** False. Take $a = 2, b = -2$: $a^2 = 4 = b^2$ (hypothesis holds), yet $2 \ne -2$ (conclusion fails). $\square$
- **Disprove existential claim:** *"There exist $m, n \in \mathbb{Z}$ with $6m + 9n = 100$."*
  **Disproof:** For all $m, n \in \mathbb{Z}$, $6m + 9n = 3(2m + 3n)$ is divisible by $3$, whereas $100 = 3(33) + 1$ is not divisible by $3$. Thus no integer solution exists. $\square$

**Where counterexamples hide:** Always test $0$, $1$, $-1$, negatives, fractions in $(0, 1)$, the empty set $\emptyset$, and $2$ (the only even prime!).

> **Try It Yourself (4 mins):** Disprove each claim cleanly: (1) *"$\forall x \in \mathbb{R},\ x^2 \ge x$."* (2) *"$\forall a, b, c \in \mathbb{Z},\ a \mid bc \Rightarrow (a \mid b \lor a \mid c)$."* (3) *"$\exists n \in \mathbb{Z}$ such that $n^2 + n$ is odd."*

---

### 12. Existence and Uniqueness Proofs

An **existence proof** ($\exists x \in S,\ P(x)$) comes in two flavors:

1. **Constructive:** Explicitly exhibit a witness $x$, verify $x \in S$, and verify $P(x)$.
2. **Non-constructive:** Prove *some* witness must exist without identifying which exact one!

#### The Iconic $\sqrt{2}^{\sqrt{2}}$ Non-Constructive Proof

**Theorem:** *There exist irrational numbers $a$ and $b$ such that $a^b$ is rational.*

**Polished Proof:**
Let $c = \sqrt{2}^{\sqrt{2}}$. By the Law of Excluded Middle, $c$ is either rational or irrational:

- **Case 1 ($c$ is rational):** Choose $a = \sqrt{2}$ and $b = \sqrt{2}$. Both are irrational (§9), and $a^b = c \in \mathbb{Q}$.
- **Case 2 ($c$ is irrational):** Choose $a = c = \sqrt{2}^{\sqrt{2}}$ and $b = \sqrt{2}$. Both are irrational, and

$$
\begin{aligned}
a^b &= \left(\sqrt{2}^{\sqrt{2}}\right)^{\sqrt{2}} \\
    &= \sqrt{2}^{\,\sqrt{2}\cdot\sqrt{2}} = \sqrt{2}^{\,2} = 2 \in \mathbb{Q}
\end{aligned}
$$

In both cases, such irrational $a, b$ exist! $\square$

Remarkably, the proof finishes without deciding whether $\sqrt{2}^{\sqrt{2}}$ itself is rational (in fact, Gelfond-Schneider proved in 1934 it is transcendental).

#### Proving Uniqueness ($\exists!$)

To prove *"there exists a **unique** $x \in S$ with $P(x)$,"* do **two** jobs:

1. **Existence:** Exhibit (or establish) at least one $x \in S$ with $P(x)$.
2. **Uniqueness:** Suppose $x_1, x_2 \in S$ *both* satisfy $P(x_1)$ and $P(x_2)$, and prove $x_1 = x_2$.

*Example:* For $a, b \in \mathbb{R}$ with $a \ne 0$, $ax + b = 0$ has a unique solution: **Existence** gives $x = -b/a \in \mathbb{R}$. **Uniqueness:** if $ax_1 + b = 0 = ax_2 + b$, then $a(x_1 - x_2) = 0$; dividing by $a \ne 0$ forces $x_1 = x_2$. $\square$

> **Try It Yourself (4 mins):** Give a **constructive** proof that irrational $a, b$ exist with $a^b \in \mathbb{Q}$ using $a = \sqrt{2}$ and $b = 2\log_2 3$. (Prove $b$ is irrational by contradiction first, then compute $a^b$.)

---

### 13. Mathematical Induction: Weak, Strong, and Well-Ordering

To prove $P(n)$ for *every* integer $n \ge n_0$, **mathematical induction** sets up an infinite row of dominoes:

1. **Base Case:** Prove $P(n_0)$ directly.
2. **Inductive Step:** For arbitrary $k \ge n_0$, assume the **Inductive Hypothesis (IH)** $P(k)$ and deduce $P(k + 1)$.

![Weak induction vs strong induction and the broken horse-color step](figures/fig04_domino_induction.svg)

*Figure 4. Weak vs. strong induction (top) and the missing $k=1 \to 2$ overlap in the "all horses" fallacy (bottom).*

#### Weak Induction Example

**Theorem:** *For every integer $n \ge 1$, $\sum_{i=1}^{n} (2i - 1) = n^2$.*

**Polished Proof:**

- **Base Case ($n = 1$):** $2(1) - 1 = 1 = 1^2$.
- **Inductive Step:** Let $k \ge 1$ and assume $\sum_{i=1}^{k} (2i - 1) = k^2$ (IH). Adding $2k + 1$ to both sides gives

$$
\sum_{i=1}^{k+1} (2i - 1) = k^2 + 2k + 1 = (k + 1)^2
$$

By weak induction, the formula holds for all $n \ge 1$. $\square$

#### Strong Induction Example

**Strong induction** lets the inductive hypothesis assume *every* prior case $P(n_0), \dots, P(k)$—essential when $k + 1$ splits into smaller pieces of arbitrary size.

**Theorem:** *Every integer $n \ge 2$ is prime or a product of primes.*

**Polished Proof (strong induction):**

- **Base Case ($n = 2$):** $2$ is prime.
- **Inductive Step:** Let $k \ge 2$ and assume every integer $m$ with $2 \le m \le k$ is prime or a product of primes. If $k + 1$ is prime, we are done. If $k + 1$ is composite, then $k + 1 = ab$ with $2 \le a, b \le k$. By the strong IH, both $a$ and $b$ are prime or products of primes, so their product $ab = k + 1$ is a product of primes. $\square$

#### The Well-Ordering Principle (WOP)

Equivalently, the **Well-Ordering Principle** states that *every non-empty subset of $\mathbb{N} = \{0, 1, 2, \dots\}$ has a smallest element*.

```mermaid
flowchart LR
    A["Weak Induction"] --> B["Strong Induction"]
    B --> C["Well-Ordering Principle"]
    C --> A
```

All three principles are logically equivalent—pick whichever makes your proof cleanest.

#### The "All Horses Are the Same Color" Fallacy

Never assume your inductive step works at $k = 1 \to 2$ without checking! The famous fake proof claims every herd of $n \ge 1$ horses is monochrome: base case $n = 1$ holds trivially; for $k + 1$ horses $\{H_1, \dots, H_{k+1}\}$, the first $k$ are monochrome by IH and the last $k$ are monochrome by IH, and their overlap links them. **Where does it break?** Look at Figure 4 (bottom): at $k = 1 \to 2$, the two groups $\{H_1\}$ and $\{H_2\}$ have **empty** intersection! The inductive bridge snaps between domino $1$ and domino $2$.

> **Try It Yourself (5 mins):** Use **strong induction** (with base cases $n = 8, 9, 10$) to prove every postage amount $n \ge 8$ cents can be made using only $3$-cent and $5$-cent stamps.

---

## Part 3: Proving Things About Core Mathematical Objects

### 14. Set Proofs: Element-Chasing, Double Inclusion, and Power Sets

Nearly every structure in mathematics and computer science—functions, graphs, vector spaces, probability events, and SQL tables—is built on **sets**. A set is an unordered collection of distinct elements, defined completely by membership. Consequently, proving set theorems reduces to one clean, mechanical technique: **element-chasing**.

#### Translating Set Operations into Logic

Every set notation unpacks straight into the Part 1 connectives you already know:

| Set Notation | Name | Logical Translation |
|---|---|---|
| $x \in A \cup B$ | Union | $x \in A \lor x \in B$ |
| $x \in A \cap B$ | Intersection | $x \in A \land x \in B$ |
| $x \in A \setminus B$ | Set difference | $x \in A \land x \notin B$ |
| $x \in A^c$ | Complement (in universe $U$) | $x \in U \land x \notin A$ |
| $A \subseteq B$ | Subset | $\forall x,\ (x \in A \Rightarrow x \in B)$ |
| $A = B$ | Set equality | $(A \subseteq B) \land (B \subseteq A)$ |
| $(a, b) \in A \times B$ | Cartesian product | $a \in A \land b \in B$ |
| $S \in \mathcal{P}(A)$ | Power set (all subsets of $A$) | $S \subseteq A$ |

#### Double Inclusion ($A = B$)

Venn diagrams are great for sketching intuition, never for formal proofs (they collapse past four sets or on infinite sets). To prove $A = B$, use **double inclusion**:

1. **Prove $A \subseteq B$:** Pick an arbitrary $x \in A$ and deduce $x \in B$.
2. **Prove $B \subseteq A$:** Pick an arbitrary $x \in B$ and deduce $x \in A$.

![Double inclusion for set equality alongside injective, surjective, and bijective function maps](figures/fig05_set_function_maps.svg)

*Figure 5. Left: Double inclusion proves $A = B$ in two halves. Right: Injective, surjective, and bijective functions (§15).*

#### Worked Example: De Morgan's Law for Sets

**Theorem:** *For any subsets $A, B \subseteq U$, $(A \cup B)^c = A^c \cap B^c$.*

**Polished Proof (double inclusion):**

- **($(A \cup B)^c \subseteq A^c \cap B^c$):** Let $x \in (A \cup B)^c$ be arbitrary. Then $x \notin A \cup B$, meaning $\neg(x \in A \lor x \in B)$. By logical De Morgan's Law (§4), $(x \notin A) \land (x \notin B)$, so $x \in A^c$ and $x \in B^c$. Thus $x \in A^c \cap B^c$.
- **($A^c \cap B^c \subseteq (A \cup B)^c$):** Let $x \in A^c \cap B^c$ be arbitrary. Then $x \notin A$ and $x \notin B$. By De Morgan's Law, $\neg(x \in A \lor x \in B)$, meaning $x \notin A \cup B$. Hence $x \in (A \cup B)^c$.

Since each side is a subset of the other, $(A \cup B)^c = A^c \cap B^c$. $\square$

#### Power Sets and Cartesian Products

Watch the **type** of elements carefully on two special constructions:

- **Power set $\mathcal{P}(A)$:** Its elements are *subsets* of $A$, not elements of $A$. If $A = \{1, 2\}$, then $\mathcal{P}(A) = \{\emptyset, \{1\}, \{2\}, \{1, 2\}\}$ (size $2^2 = 4$). Notice $\{1\} \in \mathcal{P}(A)$, whereas $1 \notin \mathcal{P}(A)$. To prove $\mathcal{P}(A) \subseteq \mathcal{P}(B)$, start with *"Let $X \in \mathcal{P}(A)$ (so $X \subseteq A$)."*
- **Cartesian product $A \times B$:** Its elements are *ordered pairs* $(a, b)$. Start proofs about $A \times B$ with *"Let $(x, y) \in A \times B$."*

> **Try It Yourself (5 mins):** Prove by element-chasing: (1) If $A \subseteq B$, then $\mathcal{P}(A) \subseteq \mathcal{P}(B)$. (2) $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$. *(Sanity-check (2) on finite Python sets first!)*

---

### 15. Function Proofs: Injective, Surjective, Bijective, and Inverses

In proof-based math, a **function** $f : A \to B$ specifies a **domain** $A$ (allowed inputs), a **codomain** $B$ (target pool), and a rule mapping every $a \in A$ to **exactly one** output $f(a) \in B$. Its **image** (or **range**) $f(A) = \{f(a) : a \in A\}$ can be strictly smaller than $B$.

Three classifications govern every function proof (see Figure 5, right):

1. **Injective (one-to-one):** Distinct inputs yield distinct outputs ($\forall x_1, x_2 \in A,\ x_1 \ne x_2 \Rightarrow f(x_1) \ne f(x_2)$).
    - **Proving template (contrapositive!):** Assume $f(x_1) = f(x_2)$ and prove $x_1 = x_2$.
2. **Surjective (onto):** Every element of the codomain $B$ is hit ($\forall y \in B,\ \exists x \in A,\ f(x) = y$).
    - **Proving template:** Let $y \in B$ be arbitrary. Solve $f(x) = y$ in scratchwork; in the proof, declare that explicit $x$, **verify $x \in A$**, and confirm $f(x) = y$.
3. **Bijective:** Both injective and surjective—a perfect one-to-one pairing between $A$ and $B$.

#### Worked Example: Proving a Bijection

**Theorem:** *The function $f : \mathbb{R} \to \mathbb{R}$ defined by $f(x) = 3x - 7$ is a bijection.*

**Scratchwork (surjectivity):** Solve $3x - 7 = y \implies x = (y + 7)/3$. Is $x \in \mathbb{R}$? Yes! (If the domain were $\mathbb{Z}$, $y = 1$ would give $8/3 \notin \mathbb{Z}$ and surjectivity would fail—always check domain membership!)

**Polished Proof:**

- **Injective:** Let $x_1, x_2 \in \mathbb{R}$ with $f(x_1) = f(x_2)$. Then $3x_1 - 7 = 3x_2 - 7$. Adding $7$ and dividing by $3$ gives $x_1 = x_2$.
- **Surjective:** Let $y \in \mathbb{R}$ be arbitrary. Set $x = (y + 7)/3$. Then $x \in \mathbb{R}$, and

$$
f(x) = 3\left(\frac{y + 7}{3}\right) - 7 = y
$$

Because $f$ is both injective and surjective, it is bijective. $\square$

#### Compositions and Inverses

For $f : A \to B$ and $g : B \to C$, the **composition** $(g \circ f) : A \to C$ is $(g \circ f)(x) = g(f(x))$.

**Theorem:** *If $f : A \to B$ and $g : B \to C$ are injective, then $g \circ f$ is injective.*

**Proof:** Let $x_1, x_2 \in A$ with $(g \circ f)(x_1) = (g \circ f)(x_2)$, so $g(f(x_1)) = g(f(x_2))$. Because $g$ is injective, $f(x_1) = f(x_2)$. Because $f$ is injective, $x_1 = x_2$. Thus $g \circ f$ is injective. $\square$

Similarly, composing two surjections gives a surjection, and a function $f : A \to B$ possesses a two-sided **inverse function** $f^{-1} : B \to A$ (with $f^{-1}(f(a)) = a$ and $f(f^{-1}(b)) = b$) **if and only if** $f$ is bijective.

> **Try It Yourself (5 mins):** (1) Give counterexamples showing $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$ is neither injective nor surjective, then restrict domain/codomain so it becomes bijective. (2) Prove that if $g \circ f$ is injective, then $f$ must be injective.

---

### 16. Relations, Equivalence Relations, and Partitions

A **binary relation** $R$ on a set $A$ is formally a subset $R \subseteq A \times A$; we write $a \sim b$ when $(a, b) \in R$. Examples include $=$, $<$, $\le$, $\mid$, $\subseteq$, and $\equiv \pmod n$.

An **equivalence relation** generalizes equality by satisfying three axioms for all $a, b, c \in A$:

1. **Reflexive:** $a \sim a$.
2. **Symmetric:** $a \sim b \Rightarrow b \sim a$.
3. **Transitive:** $(a \sim b \land b \sim c) \Rightarrow a \sim c$.

Non-examples quickly violate an axiom: "$<$" is neither reflexive nor symmetric; "$\le$" is not symmetric; *"within 5 miles of"* is not transitive.

#### Worked Example: Congruence Modulo $n$

Fix integer $n \ge 1$ and define $a \equiv b \pmod n \iff n \mid (a - b)$ on $\mathbb{Z}$. Let's check all three axioms:

- **Reflexive:** $a - a = 0 = n \cdot 0$, so $n \mid (a - a)$, hence $a \equiv a \pmod n$.
- **Symmetric:** If $a - b = nk$ ($k \in \mathbb{Z}$), then $b - a = n(-k)$ with $-k \in \mathbb{Z}$, so $b \equiv a \pmod n$.
- **Transitive:** If $a - b = nj$ and $b - c = nk$ ($j, k \in \mathbb{Z}$), adding cancels $b$:

$$
a - c = (a - b) + (b - c) = n(j + k)
$$

Since $j + k \in \mathbb{Z}$, $a \equiv c \pmod n$. Thus congruence modulo $n$ is an equivalence relation. $\square$

#### Equivalence Classes and Partitions

The **equivalence class** of $a \in A$ is $[a] = \{x \in A : x \sim a\}$. Modulo $3$, $\mathbb{Z}$ splits cleanly into $[0], [1], [2]$—every integer belongs to at least one class (reflexivity: $a \in [a]$), and any two overlapping classes must be identical (symmetry + transitivity).

```mermaid
flowchart LR
    A["Check 3 Axioms: Reflexive, Symmetric, Transitive"] --> B["Equivalence Relation ~ on Set A"]
    B --> C["Group into Equivalence Classes [a]"]
    C --> D["Disjoint Partition of A (no overlaps, no gaps)"]
```

This is the **Fundamental Theorem of Equivalence Relations**: equivalence relations on $A$ correspond one-to-one with **partitions** of $A$ (non-empty, pairwise disjoint subsets whose union is $A$).

> [!CAUTION]
> **Classic Bug:** Claiming *"symmetry + transitivity imply reflexivity"* via "$a \sim b \Rightarrow b \sim a \Rightarrow a \sim a$" silently assumes there **exists** some $b$ related to $a$! If $a$ is isolated (like the empty relation $\emptyset$), symmetry and transitivity hold vacuously while reflexivity fails.

> **Try It Yourself (5 mins):** Define $(a, b) \sim (c, d) \iff ad = bc$ on $\mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ (how fractions $\mathbb{Q}$ are built!). Prove $\sim$ is an equivalence relation and spot where $b, d \ne 0$ is essential.

---

### 17. Divisibility, GCD, and Bézout's Identity

Three interlocking theorems power number theory, cryptography, and our Part 5 Euclid portfolio: the **Division Algorithm**, **Bézout's Identity**, and **Euclid's Lemma**.

#### 1. The Division Algorithm (via Well-Ordering)

**Theorem:** *For any integers $a$ and $b > 0$, there exist unique integers $q$ and $r$ with $a = bq + r$ and $0 \le r < b$.*

**Proof:** Consider $S = \{a - bk : k \in \mathbb{Z},\ a - bk \ge 0\}$. First verify $S$ is **non-empty**: if $a \ge 0$, take $k = 0$ ($a \in S$); if $a < 0$, take $k = a$ ($a(1 - b) \ge 0$). By the Well-Ordering Principle (§13), $S$ has a **smallest element** $r = a - bq \ge 0$. If $r \ge b$, then $r - b = a - b(q + 1) \in S$ would be strictly smaller than $r$, contradiction! Hence $0 \le r < b$.

For **uniqueness**, suppose $bq_1 + r_1 = bq_2 + r_2$ with $0 \le r_1, r_2 < b$. Then $b(q_1 - q_2) = r_2 - r_1$. Because $|r_2 - r_1| < b$, the only multiple of $b$ in $(-b, b)$ is $0$, forcing $r_1 = r_2$ and $q_1 = q_2$. $\square$

#### 2. Bézout's Identity

The **greatest common divisor** $\gcd(a, b)$ (for $a, b$ not both zero) is the largest positive integer dividing both $a$ and $b$.

**Theorem (Bézout's Identity):** *There exist integers $x$ and $y$ such that $ax + by = \gcd(a, b)$.*

**Proof:** Let $T = \{am + bn : m, n \in \mathbb{Z},\ am + bn > 0\}$. Since $a, b$ aren't both zero, $T$ is non-empty, so WOP gives a smallest positive element $d = ax + by$. Divide $a$ by $d$: $a = dq + r$ with $0 \le r < d$. Substituting $d = ax + by$ gives

$$
r = a - dq = a(1 - qx) + b(-qy)
$$

If $r > 0$, then $r \in T$ with $r < d$, contradicting $d$'s minimality! So $r = 0$, meaning $d \mid a$, and symmetrically $d \mid b$. Finally, any common divisor $c$ of $a$ and $b$ divides $ax + by = d$, so $c \le d$. Thus $d = \gcd(a, b)$. $\square$

While WOP proves Bézout non-constructively, the **Extended Euclidean Algorithm** computes exact coefficients (e.g., $252(-2) + 105(5) = 21 = \gcd(252, 105)$, verified in `code/verify_proofs.py`).

#### 3. Euclid's Lemma

**Theorem (Euclid's Lemma):** *If $p$ is prime and $p \mid ab$, then $p \mid a$ or $p \mid b$.*

**Proof:** Assume $p$ is prime and $p \mid ab$. If $p \mid a$, we are done. Otherwise $p \nmid a$, so $\gcd(p, a) = 1$ (a prime's only positive divisors are $1$ and $p$). By Bézout's Identity, $px + ay = 1$ for some $x, y \in \mathbb{Z}$. Multiplying by $b$ yields

$$
p(bx) + (ab)y = b
$$

Since $p \mid p(bx)$ and $p \mid (ab)y$ (because $p \mid ab$), $p$ divides their sum $b$. $\square$

Euclid's Lemma is what guarantees **uniqueness** in the Fundamental Theorem of Arithmetic.

> **Try It Yourself (4 mins):** Use Bézout's Identity to prove that if $\gcd(a, b) = 1$, $a \mid c$, and $b \mid c$, then $ab \mid c$.

---

### 18. The Pigeonhole Principle and Combinatorial Double-Counting

Two sharp counting arguments replace pages of messy algebra in discrete math and computer science.

#### The Pigeonhole Principle

- **Basic:** Placing $n + 1$ pigeons into $n$ holes forces at least one hole to hold $\ge 2$ pigeons.
- **Generalized:** Placing $N$ objects into $k$ boxes forces at least one box to hold at least $\lceil N / k \rceil$ objects.

**Worked Example:** *In any party of $n \ge 2$ people (mutual friendships, no self-friendship), at least two people have the exact same number of friends at the party.*

**Proof:** Possible friend counts range from $0$ to $n - 1$. Crucially, $0$ and $n - 1$ **cannot both occur** at the same party: if someone knows all $n - 1$ other people, nobody can know $0$ people! Hence actual friend counts lie inside either $\{0, \dots, n - 2\}$ or $\{1, \dots, n - 1\}$—at most $n - 1$ possible values (holes) for $n$ people (pigeons). By the Pigeonhole Principle, two people share the same friend count. $\square$

#### Combinatorial (Double-Counting) Proofs

To prove $\text{LHS} = \text{RHS}$ by **double-counting**, pose one counting question and answer it in two valid ways!

- **Sum of binomial coefficients:** $\sum_{k=0}^{n} \binom{n}{k} = 2^n$.
  *Question:* How many subsets does $\{1, \dots, n\}$ have?
  *Way 1:* Sum subsets of each size $k = 0 \dots n$: $\sum_{k=0}^n \binom{n}{k}$.
  *Way 2:* Make an independent yes/no choice for each of the $n$ elements: $2^n$. Equal! $\square$
- **Pascal's Identity:** $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ ($1 \le k \le n - 1$).
  *Question:* How many $k$-person committees can we form from $n$ people (one named Alice)?
  *Way 1:* Directly $\binom{n}{k}$.
  *Way 2:* Committees including Alice ($\binom{n-1}{k-1}$) plus committees excluding Alice ($\binom{n-1}{k}$). Equal! $\square$
- **Handshake Lemma:** In any finite graph, $\sum_{v} \deg(v) = 2|E|$ because counting edge endpoints from the vertex side gives $\sum \deg(v)$ and from the edge side gives $2$ per edge. Corollary: every graph has an **even** number of odd-degree vertices!

> **Try It Yourself (5 mins):** (1) *(Pigeonhole)* Prove that any $5$ points inside or on a $2 \times 2$ square contain two points within distance $\sqrt{2}$. (2) *(Double-Counting)* Prove $k\binom{n}{k} = n\binom{n-1}{k-1}$ by counting $k$-person teams with one Captain chosen from $n$ people.

---

### 19. Cardinality, Bijections, and Sizes of Infinity

How do you compare two infinite sets without counting them? Georg Cantor formalized the movie-theater pairing rule: two sets have the **same cardinality** ($|A| = |B|$) if and only if there exists a **bijection** $f : A \to B$. A set is **countably infinite** if $|A| = |\mathbb{N}|$ (its elements can be listed $a_1, a_2, a_3, \dots$), **countable** if finite or countably infinite, and **uncountable** otherwise.

#### Hilbert's Hotel, $\mathbb{Z}$, and $\mathbb{Q}$

In **Hilbert's Hotel** (countably many full rooms $1, 2, 3, \dots$), a new guest arrives and the manager simply shifts guest $n \mapsto n + 1$, opening Room $1$! A proper subset of an infinite set can have the exact same cardinality as the whole set.

- **$\mathbb{Z}$ is countable:** Interleave $0, 1, -1, 2, -2, 3, -3, \dots$ via the bijection $f : \mathbb{N} \to \mathbb{Z}$ sending even $n \mapsto n/2$ and odd $n \mapsto -(n+1)/2$.
- **$\mathbb{Q}$ is countable:** Place positive fractions $p/q$ in a 2D grid and walk finite diagonals where $p + q = 2, 3, 4, \dots$, skipping unreduced duplicates: $1/1, 1/2, 2/1, 1/3, 3/1, 1/4, 2/3, 3/2, 4/1, \dots$. Every fraction sits on a finite diagonal; interleaving $0$ and negatives lists all of $\mathbb{Q}$.

#### Cantor's Diagonalization: $\mathbb{R}$ Is Uncountable

![Cantor's diagonalization table constructing a missing real number x](figures/fig06_cantor_diagonal.svg)

*Figure 6. Cantor's diagonal argument constructs a real number $x \in (0, 1)$ differing from every listed number $r_n$ at decimal place $n$.*

**Theorem (Cantor, 1891):** *The open interval $(0, 1)$ is uncountable.*

**Polished Proof (by contradiction):**
Suppose $(0, 1)$ is countable, with complete listing $r_1, r_2, r_3, \dots$, where $r_n = 0.d_{n,1} d_{n,2} d_{n,3} \dots$. Build a new real number $x = 0.x_1 x_2 x_3 \dots$ by flipping each diagonal digit:

$$
x_n = \begin{cases} 4 & \text{if } d_{n,n} = 5, \\ 5 & \text{if } d_{n,n} \ne 5. \end{cases}
$$

Because every digit of $x$ is $4$ or $5$, we have $x \in (0, 1)$ and $x$ has a **unique** decimal expansion (avoiding the digits $0$ and $9$ kills the $0.4999\dots = 0.5000\dots$ ambiguity!). For every $n \ge 1$, $x_n \ne d_{n,n}$, so $x \ne r_n$. Thus $x$ is missing from our supposedly complete list—contradiction! Hence $(0, 1)$ (and all of $\mathbb{R}$) is uncountable. $\square$

*(This same diagonalization trick powers Alan Turing's proof that the Halting Problem is undecidable: countably many programs cannot compute uncountably many functions!)*

> **Try It Yourself (4 mins):** Write an explicit bijection $f : (0, 1) \to (a, b)$ for any real numbers $a < b$, proving all open intervals have the same cardinality.

---

### 20. A Gentle First Taste of Epsilon-Delta Analysis Proofs

An $\varepsilon$-$\delta$ proof is just the §5 two-player game ($\forall \varepsilon > 0\ \exists \delta > 0$) paired with backward scratchwork. *(The "Pro Enough" Guide to Calculus develops limits, derivatives, and integrals intuitively; here we open the formal hood.)*

Formally, $\lim_{x \to a} f(x) = L$ means:

$$
\begin{aligned}
\forall \varepsilon > 0,\ \exists \delta > 0,\ \forall x \in \mathbb{R}, \\
\bigl(0 < |x - a| < \delta \Rightarrow |f(x) - L| < \varepsilon\bigr)
\end{aligned}
$$

Think of $\varepsilon$ as your customer's required output tolerance around $L$, and $\delta$ as how tightly you must control the input $x$ around $a$ to guarantee it.

#### Worked Example 1: Linear Limit

**Theorem:** *$\lim_{x \to 2} (3x - 1) = 5$.*

**Scratchwork (backward):** Want $|(3x - 1) - 5| = |3x - 6| = 3|x - 2| < \varepsilon$. Divide by $3$: need $|x - 2| < \varepsilon/3$. Set $\delta = \varepsilon/3$!

**Polished Proof (forward):**
Let $\varepsilon > 0$ be arbitrary, and choose $\delta = \varepsilon / 3 > 0$. Suppose $0 < |x - 2| < \delta$. Then

$$
\begin{aligned}
|(3x - 1) - 5| &= |3x - 6| = 3|x - 2| \\
               &< 3\delta = 3\left(\frac{\varepsilon}{3}\right) = \varepsilon
\end{aligned}
$$

Hence $\lim_{x \to 2} (3x - 1) = 5$. $\square$

#### Worked Example 2: Sequence Convergence ($1/n \to 0$)

For sequences, $\lim_{n \to \infty} a_n = L$ means $\forall \varepsilon > 0,\ \exists N \in \mathbb{N},\ \forall n \ge N,\ |a_n - L| < \varepsilon$.

**Theorem:** *$\lim_{n \to \infty} \frac{1}{n} = 0$.*

**Polished Proof:**
Let $\varepsilon > 0$ be arbitrary. By the **Archimedean Property** of $\mathbb{R}$, pick a positive integer $N > 1/\varepsilon$. For every $n \ge N$, taking reciprocals yields

$$
\left|\frac{1}{n} - 0\right| = \frac{1}{n} \le \frac{1}{N} < \varepsilon
$$

Therefore $\lim_{n \to \infty} 1/n = 0$. $\square$

> [!TIP]
> **Nonlinear Limits (e.g., $\lim_{x \to 3} x^2 = 9$):** Here $|x^2 - 9| = |x + 3||x - 3|$, where $|x + 3|$ depends on $x$. First cap $\delta \le 1$, which forces $2 < x < 4$ and $|x + 3| < 7$. Then pick $\delta = \min(1, \varepsilon/7)$ so $|x + 3||x - 3| < 7(\varepsilon/7) = \varepsilon$!

> **Try It Yourself (5 mins):** (1) Write scratchwork and a polished $\varepsilon$-$\delta$ proof that $\lim_{x \to 4} (5x + 2) = 22$. (2) Write an $\varepsilon$-$N$ proof that $\lim_{n \to \infty} \frac{1}{2n + 1} = 0$.

---

## Part 4: Craft, Software Verification, and Modern Proofs

### 21. How to Read a Dense Proof Actively

Reading a proof like a novel—scanning passively with a highlighter—almost never works. A dense 10-line theorem compresses hours of scratchwork into 150 words. Read proofs **actively**, like auditing unfamiliar production code before deploying:

1. **Plug in tiny concrete examples first:** Before reading a single line of proof, verify the theorem on $n = 1, 2, 3$ or a tiny set/graph so you can *see* what it asserts.
2. **Track every hypothesis:** Underline every condition ("$p$ is prime," "$b \ne 0$," "closed interval $[a, b]$") and check it off the exact moment the proof uses it.
3. **Break hypotheses deliberately:** Ask *"What fails if I drop '$p$ is prime' from Euclid's Lemma?"* Instant counterexample: $6 \mid 4 \cdot 3$. Seeing what breaks explains *why* every gear exists.
4. **Expand every "clearly" or "it is easy to see":** Usually that hides three routine algebra lines—and occasionally a real bug! Write those lines out on scrap paper yourself.
5. **Extract the one-sentence punchline:** Close the book and name the core idea (for $\sqrt{2}$: *"lowest terms breaks when both $p, q$ become even"*). With the punchline memorized, you can rebuild the full proof anytime.

> [!TIP]
> **The Pencil Rule:** Always read proofs with a pencil or scratchpad open. Trace Euclid's prime proof on fake complete lists $\{2, 3, 5\}$ ($N = 31$) and $\{2, 3, 5, 7, 11, 13\}$ ($N = 30{,}031 = 59 \times 509$) to feel every line click.

> **Try It Yourself (4 mins):** Audit this short "proof" and identify the missing hypothesis and concrete counterexample: *"Theorem: If $a < b$ and $c \in \mathbb{R}$, then $ac < bc$. Proof: Clearly $b - a > 0$, so $c(b - a) > 0$, hence $ac < bc$."*

---

### 22. Writing Clean Proof Prose

A proof is technical communication aimed at a skeptical human reader. Four habits separate crystal-clear proofs from unreadable symbol soup:

1. **Reverse your scratchwork:** Scratchwork works backward from the conclusion to discover $\delta = \varepsilon/3$ or a clever factorization; your finished proof must flow strictly **forward** from hypotheses to conclusion, never starting from what you want to prove!

![Backward scratchwork reversed and polished into a clean forward proof](figures/fig07_scratchwork_to_proof.svg)

*Figure 7. Private scratchwork discovers $\delta = \varepsilon/3$ backward; the published proof reverses the order so every step flows forward.*

2. **Signpost your method in sentence 1:** Tell the reader immediately: *"We proceed by contrapositive,"* *"Suppose, for the sake of contradiction,"* *"We prove $A = B$ by double inclusion,"* or *"We proceed by strong induction on $n \ge 2$."*
3. **Practice strict variable hygiene:** Declare every symbol's domain and quantifier before using it (*"Let $k \in \mathbb{Z}$..."*), never reuse one letter for two unrelated variables, and never clash a constant with a summation index.
4. **Write complete English sentences:** Equations sit inside grammatical sentences with commas and periods—not telegraphic arrows (`n even => n=2k => n^2=4k^2 => even`). Avoid starting sentences with bare math symbols, never use $\Rightarrow$ in place of English words like "therefore," and never hide a different case behind *"similarly."*

> **Try It Yourself (5 mins):** Rewrite this messy, buggy proof into clean, rigorous prose (fixing circularity and variable reuse):
> *"Prove if $x, y$ are odd, then $xy$ is odd. Proof: $xy = 2k+1$? $x=2k+1, y=2k+1, xy=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$, obviously odd."*

---

### 23. Loop Invariants and Proving Code Correct

Mathematical induction wears a hoodie inside every trustworthy algorithm. Computer scientists prove loops bug-free using a **loop invariant**: a logical condition $I$ that holds before the loop starts and remains true after every iteration.

```mermaid
flowchart TD
    A["1. Initialization (Base Case): Prove I holds before loop starts"] --> B["2. Maintenance (Inductive Step): If I holds & loop runs, I holds after"]
    B --> C["3. Termination: Prove loop guard eventually becomes False"]
    C --> D["Combine I + (not loop guard) => Postcondition guaranteed!"]
```

Initialization + Maintenance alone prove **partial correctness** ("*if* it halts, the answer is right"). Adding **Termination**—by exhibiting a non-negative integer **loop variant** that strictly decreases every iteration (guaranteed to halt by Well-Ordering)—achieves **total correctness**. *(For low-level implementations where off-by-one errors trigger memory bugs or panics, see The "Pro Enough" Guide to C and The "Pro Enough" Guide to Rust.)*

#### Worked Example 1: Binary Search Correctness

```python
def binary_search(arr: list[int], target: int) -> int:
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

- **Precondition:** `arr` is sorted in non-decreasing order.
- **Invariant $I$:** At the start of each iteration, if `target` appears in `arr`, at least one index of `target` lies inside `[lo, hi]`.
- **Initialization:** Initially `[lo, hi] = [0, len(arr) - 1]` covers the entire array (or holds vacuously if `arr` is empty).
- **Maintenance:** With `lo <= mid <= hi`, if `arr[mid] == target` we return immediately. If `arr[mid] < target`, sortedness rules out all indices `<= mid`, so setting `lo = mid + 1` preserves $I$. Symmetrically, `arr[mid] > target` rules out indices `>= mid`, so `hi = mid - 1` preserves $I$.
- **Termination:** The window width $W = \text{hi} - \text{lo} + 1 \ge 1$ strictly decreases on every non-returning step (by at least half!). By WOP, the loop terminates in at most $\lfloor \log_2 n \rfloor + 1$ iterations. (Notice why the classic bug `lo = mid` fails our termination check immediately!)
- **Postcondition:** Exiting the loop means `lo > hi` (`[lo, hi]` is empty); combined with $I$, `target` is absent, so returning `-1` is exact. $\square$

#### Worked Example 2: Insertion Sort

In insertion sort (`for i in range(1, len(a))`), the invariant $I(i)$ states that `a[:i]` is sorted and `a` is a permutation of the input. Initialization ($i=1$) is trivial (one element is sorted); Maintenance shifts elements $> a[i]$ right and inserts $a[i]$ in order; Termination ($i = n$) guarantees `a[:n]` is completely sorted! Both binary search and insertion sort invariants are verified with runtime assertions in `code/verify_proofs.py`.

> **Try It Yourself (5 mins):** For fast exponentiation (`res, base, exp = 1, a, b; while exp > 0: if exp % 2 == 1: res *= base; base *= base; exp //= 2`), state the loop invariant linking `res`, `base`, and `exp` to $a^b$, and prove Initialization, Maintenance, and Termination.

---

### 24. Computer-Assisted Proofs, Lean 4, and the December 2026 Frontier

For two millennia, proofs were checked solely by human eyes. Over the past fifty years, computers reshaped verification in two waves.

#### Wave 1: Massive Case-Checkers

- **Four-Color Theorem (1976 / 2005):** Kenneth Appel and Wolfgang Haken proved every planar map is 4-colorable by reducing the problem to ~1,936 configurations checked over 1,200 computer hours. To silence worries about compiler or software bugs, Georges Gonthier formally verified the entire theorem from axioms inside **Coq** (renamed **Rocq** in 2025) in **2005**.
- **Kepler Conjecture (1998 / 2014):** Thomas Hales's computer-assisted proof of optimal 3D sphere packing took four years of refereeing only to reach "99% certainty." In **2014**, Hales's **Flyspeck** project completed a 100% machine-checked proof in **HOL Light** and **Isabelle**.

#### Wave 2: Lean 4 and Mathlib

Today, **Lean 4** (based on **dependent type theory** and the **Curry-Howard correspondence**, identifying propositions with types and proofs with programs) and its community library **Mathlib** lead formal mathematics. When Lean compiles a proof against its tiny trusted kernel with zero `sorry` placeholders, hidden algebra slips, division by zero, or swapped quantifiers are impossible.

Here is our §7 warm-up (*"if $n$ is even, then $n^2$ is even"*) in actual Lean 4 syntax:

```lean
theorem sq_even_of_even (n : Int) (h : ∃ k : Int, n = 2 * k) :
    ∃ m : Int, n * n = 2 * m := by
  rcases h with ⟨k, hk⟩      -- Unpack definition: get k with n = 2 * k
  refine ⟨2 * k * k, ?_⟩     -- Exhibit witness m = 2 * k * k
  rw [hk]                    -- Substitute n = 2 * k
  ring                       -- Close polynomial arithmetic automatically
```

Between 2023 and 2026, Lean 4 entered active research—including Terence Tao and collaborators' rapid formalization of the **Polynomial Freiman-Ruzsa (PFR)** conjecture and Alex Kontorovich and Terence Tao's **`PrimeNumberTheoremAnd`** project in analytic number theory.

#### The December 2026 Frontier: Machine Soundness vs. Human Understanding

On **November 20, 2026**, mathematician **Levent Alpöge** released an AI-assisted Lean 4 formalization of the **Riemann Hypothesis (RH)** and **Generalized Riemann Hypothesis (GRH)**. Independent verification by the **Lean FRO** and **Mathlib Initiative** confirmed that the codebase compiles cleanly on standard mathematical axioms (`propext`, `Classical.choice`, `Quot.sound`) with no cheating axioms.

Yet the ensuing discussion highlights a timeless lesson about proofs:

- **Machine verification guarantees logical soundness** (the theorem truly follows from the formalized definitions and axioms), while human mathematicians must still audit **definition fidelity** (confirming the Lean definitions accurately capture classical RH/GRH) and build **human mathematical understanding** of *why* the argument works.
- Under the **Clay Mathematics Institute's** Millennium Prize rules, any solution must first appear in a refereed journal, and the two-year waiting period for general acceptance starts only after that; as of December 2026, community scrutiny is ongoing and the **\$1 million** prize has **not** been awarded.

Proof literacy matters *more*, not less, in an AI-assisted era: tools amplify you, but humans still own specifications, definitions, and insight.

> [!NOTE]
> **Try Lean 4 With Zero Setup:** Play the browser-based **Natural Number Game (Lean 4)** (Appendix C) to prove arithmetic theorems interactively.

> **Try It Yourself (4 mins):** Translate the 4-line Lean 4 proof `sq_even_of_even` above into a plain-English proof of *"if $3 \mid n$, then $9 \mid n^2$,"* and name the exact witness `m` you would pass to `refine`.

---

## Part 5: Running Project — The Fibonacci and Euclid Proof Portfolio

### 25. Portfolio Blueprint and Exploratory Conjecturing in Python

Isolated textbook exercises teach you individual moves, but real fluency clicks when you watch **every proof technique lock together around one mathematical story**. Across §25–§30, we build **The Fibonacci & Euclid Proof Portfolio**: six interlocking theorems connecting Leonardo of Pisa's 1202 Fibonacci sequence to the oldest nontrivial algorithm still running inside modern cryptography—Euclid's GCD algorithm (~300 BCE)—culminating in **Lamé's Theorem (1844)**, often hailed as the birth of computational complexity analysis!

```mermaid
flowchart TD
    A["Sec 25: Define F_n & explore patterns in Python"] --> B["Sec 26: Proof 1 (Cases & Mod 2) — F_n even iff 3 | n"]
    A --> C["Sec 27: Proof 2 (Weak Induction) — Sum & Cassini's Identity"]
    A --> D["Sec 28: Proof 3 (Strong Induction) — Binet's Formula & phi^(n-2) bound"]
    C --> E["Sec 29: Proof 4 (Contradiction & Cassini) — gcd(F_n, F_{n+1}) = 1"]
    D --> F["Sec 30: Proof 5 (Loop Invariant & Lame) — Euclid's GCD <= 5 * digits"]
    E --> F
```

#### Defining the Fibonacci Sequence and Exploring in Python

Define the Fibonacci numbers $(F_n)_{n=0}^{\infty}$ by two base values and one recurrence:

$$
F_0 = 0, \qquad F_1 = 1, \qquad F_n = F_{n-1} + F_{n-2} \quad \text{for all } n \ge 2
$$

Following our §6 workflow, we explore patterns in Python *before* writing a single formal proof:

```python
import math

F = [0, 1]
for _ in range(13):
    F.append(F[-1] + F[-2])

print(f"{'n':>2} | {'F_n':>4} | {'Mod 2':>5} | {'Sum 1..n':>8} | {'Cassini':>7} | {'gcd(F_n,F_{n+1})':>16}")
print("-" * 58)
for n in range(1, 13):
    cassini = F[n + 1] * F[n - 1] - F[n] ** 2
    g = math.gcd(F[n], F[n + 1])
    print(f"{n:>2} | {F[n]:>4} | {F[n]%2:>5} | {sum(F[1:n+1]):>8} | {cassini:>7} | {g:>16}")
```

Running that script prints a goldmine of conjectures:

```text
 n |  F_n | Mod 2 | Sum 1..n | Cassini | gcd(F_n,F_{n+1})
----------------------------------------------------------
 1 |    1 |     1 |        1 |      -1 |                1
 2 |    1 |     1 |        2 |       1 |                1
 3 |    2 |     0 |        4 |      -1 |                1
 4 |    3 |     1 |        7 |       1 |                1
 5 |    5 |     1 |       12 |      -1 |                1
 6 |    8 |     0 |       20 |       1 |                1
 7 |   13 |     1 |       33 |      -1 |                1
 8 |   21 |     1 |       54 |       1 |                1
 9 |   34 |     0 |       88 |      -1 |                1
10 |   55 |     1 |      143 |       1 |                1
11 |   89 |     1 |      232 |      -1 |                1
12 |  144 |     0 |      376 |       1 |                1
```

Four crisp patterns jump straight off the terminal:

1. **Parity (`Mod 2`):** `1, 1, 0, 1, 1, 0, ...`—$F_n$ is even at $n = 0, 3, 6, 9, 12$, i.e., **if and only if $3 \mid n$**.
2. **Cumulative sum (`Sum 1..n`):** Adding $1$ to `1, 2, 4, 7, 12, 20, ...` gives `2, 3, 5, 8, 13, 21, ...` $= F_{n+2}$, so $\sum_{i=1}^n F_i = F_{n+2} - 1$.
3. **Cassini column:** Alternates `-1, +1, -1, +1, ...` $= (-1)^n$.
4. **Consecutive GCD:** Always `1`—consecutive Fibonacci numbers appear to be coprime forever!

All four identities are verified up to $n = 50$ in `code/verify_proofs.py`. Now let's turn every conjecture into an airtight proof.

> **Try It Yourself (4 mins):** Extend the Python script above to print `F[n] % 3` and `F[n] % 5` for $n = 0..20$. What divisibility rule do you conjecture for when $3 \mid F_n$ and when $5 \mid F_n$?

---

### 26. Proof 1 (Direct and Cases): The Fibonacci Parity Pattern

**Theorem 1:** *For every integer $n \ge 0$, $F_n$ is even if and only if $3 \mid n$.*

#### Scratchwork & Strategy

Instead of proving only the even indices, let's **strengthen our induction hypothesis** (§31) to track all three remainders modulo $3$ in one tidy block:

> **Claim $P(q)$:** For every integer $q \ge 0$, $F_{3q}$ is **even**, $F_{3q+1}$ is **odd**, and $F_{3q+2}$ is **odd**.

Because every integer $n \ge 0$ equals $3q$, $3q + 1$, or $3q + 2$ by the Division Algorithm (§17), proving $P(q)$ settles **both** directions of our biconditional at once! Stepping from $q$ to $q + 1$ just pushes parity forward three times:

- $F_{3q+3} = F_{3q+2} + F_{3q+1} = \text{odd} + \text{odd} = \text{even}$
- $F_{3q+4} = F_{3q+3} + F_{3q+2} = \text{even} + \text{odd} = \text{odd}$
- $F_{3q+5} = F_{3q+4} + F_{3q+3} = \text{odd} + \text{even} = \text{odd}$

#### Polished Proof

We first prove by weak induction on $q \ge 0$ that $F_{3q}$ is even while $F_{3q+1}$ and $F_{3q+2}$ are both odd.

- **Base Case ($q = 0$):** $F_0 = 0 = 2(0)$ is even; $F_1 = 1$ and $F_2 = 1$ are odd. Thus $P(0)$ holds.
- **Inductive Step:** Let $q \ge 0$ be arbitrary and assume $F_{3q}$ is even while $F_{3q+1}$ and $F_{3q+2}$ are odd (IH). Using the parity rules $\text{odd} + \text{odd} = \text{even}$ and $\text{even} + \text{odd} = \text{odd}$, three applications of the Fibonacci recurrence give:

$$
\begin{aligned}
F_{3(q+1)} &= F_{3q+3} = F_{3q+2} + F_{3q+1} \quad (\text{odd} + \text{odd} = \text{even}), \\
F_{3(q+1)+1} &= F_{3q+4} = F_{3q+3} + F_{3q+2} \quad (\text{even} + \text{odd} = \text{odd}), \\
F_{3(q+1)+2} &= F_{3q+5} = F_{3q+4} + F_{3q+3} \quad (\text{odd} + \text{even} = \text{odd}).
\end{aligned}
$$

Thus $P(q + 1)$ holds, so by induction $P(q)$ holds for all $q \ge 0$.

Now let $n \ge 0$ be any integer. By the Division Algorithm, $n$ falls into one of three exhaustive cases modulo $3$:

- **Case 1 ($n = 3q$, i.e., $3 \mid n$):** $F_n = F_{3q}$ is even.
- **Case 2 ($n = 3q + 1$):** $F_n = F_{3q+1}$ is odd.
- **Case 3 ($n = 3q + 2$):** $F_n = F_{3q+2}$ is odd.

Therefore $F_n$ is even if and only if $3 \mid n$. $\square$

> **Try It Yourself (5 mins):** Show directly from the recurrence that $F_{n+3} = 2F_{n+1} + F_n$, hence $F_{n+3} \equiv F_n \pmod 2$ for every $n \ge 0$, and explain in two sentences why that gives the repeating parity cycle `0, 1, 1, 0, 1, 1, ...`!

---

### 27. Proof 2 (Weak Induction): Fibonacci Sums and Cassini's Identity

Now let's unleash **weak induction** (§13) on two classic Fibonacci identities from our §25 exploration table.

#### Theorem 2A (Sum of the First $n$ Fibonacci Numbers)

**Theorem 2A:** *For every integer $n \ge 1$, $\sum_{i=1}^{n} F_i = F_{n+2} - 1$.*

**Polished Proof (weak induction):**

- **Base Case ($n = 1$):** Left-hand side $= F_1 = 1$; right-hand side $= F_3 - 1 = 2 - 1 = 1$. Equal.
- **Inductive Step:** Let $k \ge 1$ and assume $\sum_{i=1}^{k} F_i = F_{k+2} - 1$ (IH). Adding $F_{k+1}$ to both sides yields

$$
\begin{aligned}
\sum_{i=1}^{k+1} F_i &= \left(\sum_{i=1}^{k} F_i\right) + F_{k+1} \\
                     &= (F_{k+2} - 1) + F_{k+1} \\
                     &= (F_{k+2} + F_{k+1}) - 1 = F_{k+3} - 1
\end{aligned}
$$

By weak induction, the sum formula holds for all $n \ge 1$. $\square$

#### Theorem 2B (Cassini's Identity, 1680)

**Theorem 2B:** *For every integer $n \ge 1$, $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$.*

**Scratchwork:**
Base case $n = 1$: $F_2 F_0 - F_1^2 = 1 \cdot 0 - 1^2 = -1 = (-1)^1$.
For the step from $k$ to $k + 1$, we need to simplify $F_{k+2} F_k - F_{k+1}^2$ using $F_{k+1} F_{k-1} - F_k^2 = (-1)^k$. Replace the largest index $F_{k+2} = F_{k+1} + F_k$:

$$
(F_{k+1} + F_k) F_k - F_{k+1}^2 = F_k^2 - F_{k+1}(F_{k+1} - F_k)
$$

Aha! Since $F_{k+1} = F_k + F_{k-1}$, we know $F_{k+1} - F_k = F_{k-1}$! Substituting gives $F_k^2 - F_{k+1} F_{k-1} = -(F_{k+1} F_{k-1} - F_k^2) = -(-1)^k = (-1)^{k+1}$. Magic!

**Polished Proof (weak induction):**

- **Base Case ($n = 1$):** $F_2 F_0 - F_1^2 = 1 \cdot 0 - 1^2 = -1 = (-1)^1$.
- **Inductive Step:** Let $k \ge 1$ and assume $F_{k+1} F_{k-1} - F_k^2 = (-1)^k$ (IH). Substituting $F_{k+2} = F_{k+1} + F_k$ and then $F_{k+1} - F_k = F_{k-1}$ gives:

$$
\begin{aligned}
F_{k+2} F_k - F_{k+1}^2 &= (F_{k+1} + F_k) F_k - F_{k+1}^2 \\
                        &= F_k^2 - F_{k+1}(F_{k+1} - F_k) \\
                        &= F_k^2 - F_{k+1} F_{k-1} \\
                        &= -\bigl(F_{k+1} F_{k-1} - F_k^2\bigr) \\
                        &= -(-1)^k = (-1)^{k+1}
\end{aligned}
$$

By weak induction, Cassini's Identity holds for all integers $n \ge 1$. $\square$

*(Fun bonus: Cassini's Identity explains the classic "missing square" dissection paradox—cutting an $8 \times 8$ square ($F_6^2 = 64$) into four pieces and reassembling them into a fake $5 \times 13$ rectangle ($F_5 F_7 = 65$) hides a paper-thin diagonal gap of exact area $65 - 64 = 1$!)*

> **Try It Yourself (5 mins):** Prove by weak induction that for every integer $n \ge 1$, $\sum_{i=1}^{n} F_i^2 = F_n F_{n+1}$. *(Hint: factor out $F_{k+1}$ in the inductive step!)*

---

### 28. Proof 3 (Strong Induction): Binet's Formula and Golden-Ratio Bounds

How can an integer recurrence have an exact formula built out of $\sqrt{5}$? Define the **golden ratio** $\varphi$ and its conjugate $\psi$:

$$
\varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618034, \qquad \psi = \frac{1 - \sqrt{5}}{2} \approx -0.618034
$$

Both are the exact roots of $x^2 - x - 1 = 0$, so **$\varphi^2 = \varphi + 1$** and **$\psi^2 = \psi + 1$**. Because the Fibonacci recurrence $F_{k+1} = F_k + F_{k-1}$ reaches back **two** indices, we need **strong induction** with **two** base cases!

#### Theorem 3A (Binet's Formula)

**Theorem 3A:** *For every integer $n \ge 0$, $F_n = \frac{\varphi^n - \psi^n}{\sqrt{5}}$.*

**Polished Proof (strong induction):**

- **Base Cases ($n = 0$ and $n = 1$):**
    - $n = 0$: $(\varphi^0 - \psi^0)/\sqrt{5} = (1 - 1)/\sqrt{5} = 0 = F_0$.
    - $n = 1$: $(\varphi - \psi)/\sqrt{5} = \sqrt{5}/\sqrt{5} = 1 = F_1$.
- **Inductive Step:** Let $k \ge 1$ and assume $F_m = (\varphi^m - \psi^m)/\sqrt{5}$ holds for **every** $0 \le m \le k$ (strong IH). Applying the strong IH to both $m = k$ and $m = k - 1$ (valid since $k - 1 \ge 0$) gives:

$$
\begin{aligned}
F_{k+1} &= F_k + F_{k-1} \\
        &= \frac{\varphi^k - \psi^k}{\sqrt{5}} + \frac{\varphi^{k-1} - \psi^{k-1}}{\sqrt{5}} \\
        &= \frac{\varphi^{k-1}(\varphi + 1) - \psi^{k-1}(\psi + 1)}{\sqrt{5}} \\
        &= \frac{\varphi^{k-1}\varphi^2 - \psi^{k-1}\psi^2}{\sqrt{5}} \\
        &= \frac{\varphi^{k+1} - \psi^{k+1}}{\sqrt{5}}
\end{aligned}
$$

By strong induction, Binet's Formula holds for all $n \ge 0$. $\square$

#### Theorem 3B (Golden-Ratio Lower Bound for Lamé's Theorem)

**Theorem 3B:** *For every integer $n \ge 1$, $F_n \ge \varphi^{n-2}$.*

**Polished Proof (strong induction):**

- **Base Cases ($n = 1$ and $n = 2$):** $F_1 = 1 > 0.618 \approx \varphi^{-1}$, and $F_2 = 1 = \varphi^0$.
- **Inductive Step:** Let $k \ge 2$ and assume $F_m \ge \varphi^{m-2}$ for all $1 \le m \le k$. Then

$$
\begin{aligned}
F_{k+1} &= F_k + F_{k-1} \ge \varphi^{k-2} + \varphi^{k-3} \\
        &= \varphi^{k-3}(\varphi + 1) = \varphi^{k-3}\varphi^2 = \varphi^{k-1}
\end{aligned}
$$

By strong induction, $F_n \ge \varphi^{n-2}$ holds for every $n \ge 1$. $\square$

> [!CAUTION]
> **Floating-Point Precision Limit:** While Binet's Formula is mathematically exact for all $n$, evaluating `round((phi**n - psi**n) / math.sqrt(5))` in 64-bit IEEE-754 floating-point quietly breaks at **$n = 71$** because $F_{71} = 308{,}061{,}521{,}170{,}129$ exceeds 53 bits of significand precision! Use integer recurrences in production code and save Binet's Formula for proofs and complexity bounds.

> **Try It Yourself (4 mins):** Verify in Python that 64-bit float Binet breaks at $n = 71$, and verify by hand that $\varphi + \psi = 1$ and $\varphi \cdot \psi = -1$.

---

### 29. Proof 4 (Contradiction and Divisibility): Consecutive Fibonacci Numbers Are Always Coprime

Our §25 table suggests consecutive Fibonacci numbers never share any common factor greater than $1$—they are always **coprime**. Let's prove this in **two** contrasting styles: first by contradiction + Well-Ordering, and then as a 3-line corollary of Cassini's Identity!

**Theorem 4:** *For every integer $n \ge 0$, $\gcd(F_n, F_{n+1}) = 1$.*

#### Method 1: Proof by Contradiction + Well-Ordering (Minimal Counterexample)

Suppose, for the sake of contradiction, that $\gcd(F_n, F_{n+1}) > 1$ for some $n \ge 0$. By the Well-Ordering Principle (§13), pick the **smallest** non-negative integer $m$ with $\gcd(F_m, F_{m+1}) > 1$.

Notice $m \ne 0$, because $\gcd(F_0, F_1) = \gcd(0, 1) = 1$. Thus $m \ge 1$, so $m - 1 \ge 0$. Let $d = \gcd(F_m, F_{m+1}) > 1$. Since $d \mid F_{m+1}$ and $d \mid F_m$, $d$ divides their difference:

$$
F_{m+1} - F_m = F_{m-1}
$$

Hence $d$ is a common divisor of $F_{m-1}$ and $F_m$, forcing $\gcd(F_{m-1}, F_m) \ge d > 1$—contradicting the minimality of $m$! Therefore $\gcd(F_n, F_{n+1}) = 1$ for all $n \ge 0$. $\square$

#### Method 2: Three-Line Corollary from Cassini's Identity

For $n = 0$, $\gcd(0, 1) = 1$. For any $n \ge 1$, let $d = \gcd(F_n, F_{n+1}) \ge 1$. Since $d \mid F_n$ and $d \mid F_{n+1}$, $d$ divides any integer linear combination of $F_n$ and $F_{n+1}$. By Cassini's Identity (§27):

$$
d \mid \bigl(F_{n+1} F_{n-1} - F_n \cdot F_n\bigr) = (-1)^n
$$

The only positive integer dividing $\pm 1$ is $1$, so $d = 1$. $\square$

Not only is Method 2 half the length—Cassini's Identity literally hands you the explicit **Bézout coefficients** (§17) for $(F_{n+1}, F_n)$!

> **Try It Yourself (4 mins):** Prove directly from divisibility and Theorem 4 that $\gcd(F_n, F_{n+2}) = 1$ for every integer $n \ge 1$. *(Hint: consider $F_{n+2} - F_n$.)*

---

### 30. Proof 5 (Loop Invariant and Lamé's Theorem): Euclid's GCD Algorithm in Full

Now we bring every thread of the portfolio together on Euclid's 5-line GCD algorithm:

```python
def euclid_gcd(a: int, b: int) -> int:
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    return x
```

We prove: (A) total correctness via a §23 loop invariant, (B) why consecutive Fibonacci numbers force the exact worst-case step count, and (C) **Lamé's Theorem (1844)** bounding runtime to at most $5 \times$ decimal digits of $b$.

#### Part A: Loop Invariant Proof of Correctness and Termination

**Helper Lemma:** *For integers $x$ and $y > 0$ with $r = x \bmod y$ (so $x = qy + r$), $\gcd(x, y) = \gcd(y, r)$.*
*Proof:* Any common divisor $d$ of $x$ and $y$ divides $x - qy = r$; conversely, any common divisor of $y$ and $r$ divides $qy + r = x$. Since $(x, y)$ and $(y, r)$ share the exact same set of common divisors, they share the same greatest common divisor. $\square$

Now apply §23 to `euclid_gcd(a, b)` for $a \ge b > 0$:

- **Loop Invariant $I$:** At the start of each iteration, $y \ge 0$ and $\gcd(x, y) = \gcd(a, b)$.
- **Initialization:** Initially $x = a, y = b > 0$, so $\gcd(x, y) = \gcd(a, b)$.
- **Maintenance:** Inside the loop ($y > 0$), updating $(x, y) \leftarrow (y, x \bmod y)$ keeps the new $y \ge 0$, and the Helper Lemma preserves $\gcd(y, x \bmod y) = \gcd(x, y) = \gcd(a, b)$.
- **Termination:** By the Division Algorithm, $0 \le x \bmod y < y$, so $y$ is a non-negative integer that **strictly decreases** every iteration. By WOP, $y$ must reach $0$ in finitely many steps.
- **Postcondition:** When the loop exits, $y = 0$, so invariant $I$ gives $\gcd(a, b) = \gcd(x, 0) = x$. Returned value `x` is exact! $\square$

#### Part B: Why Consecutive Fibonacci Numbers Are the Worst Case

Feed `euclid_gcd(144, 89)` ($F_{12}, F_{11}$): every quotient except the last is $q = 1$ ($144 = 1\cdot 89 + 55$, $89 = 1\cdot 55 + 34$, ..., $3 = 1\cdot 2 + 1$, $2 = 2\cdot 1 + 0$), crawling down one Fibonacci index per division for $10$ steps ($k - 1$ steps for $(F_{k+1}, F_k)$).

**Lamé's Key Lemma:** *If Euclid's algorithm on $a \ge b \ge 1$ takes $N \ge 1$ division steps, then $b \ge F_{N+1}$.*

**Proof:** Label the sequence of inputs and remainders $r_0 = a$, $r_1 = b$, $r_2, \dots, r_N > 0$, $r_{N+1} = 0$, satisfying $r_{i-1} = q_i r_i + r_{i+1}$ with $q_i \ge 1$. For $N = 1$, $b = r_1 \ge 1 = F_2$ immediately. For $N \ge 2$, note $r_N \ge 1 = F_2$, and because $r_N = r_{N-2} \bmod r_{N-1} < r_{N-1}$, the exact division $r_{N-1} = q_N r_N + 0$ forces $q_N \ge 2$, so $r_{N-1} \ge 2r_N \ge 2 = F_3$. Walking backward using $r_{i-1} = q_i r_i + r_{i+1} \ge r_i + r_{i+1}$, strong induction shows $r_{N-j} \ge F_{j+2}$ for all $0 \le j \le N - 1$. At $j = N - 1$, we get $b = r_1 \ge F_{N+1}$. $\square$

#### Part C: Lamé's Theorem (1844)

**Theorem 5 (Lamé's Theorem):** *For any integers $a \ge b \ge 1$, if $b$ has $d$ decimal digits, Euclid's algorithm takes at most $5d$ division steps.*

**Polished Proof:**
Let $N \ge 1$ be the number of division steps. Combining Lamé's Key Lemma with **Theorem 3B** ($F_n \ge \varphi^{n-2}$ from §28!) and $b < 10^d$ (since $b$ has $d$ decimal digits):

$$
\varphi^{N-1} \le F_{N+1} \le b < 10^d
$$

Taking base-10 logarithms yields $(N - 1)\log_{10}(\varphi) < d$. Notice that $\varphi^5 = 5\varphi + 3 \approx 11.09 > 10$ (algebraically, $5\frac{1+\sqrt{5}}{2} + 3 > 10 \iff 5\sqrt{5} > 9 \iff 125 > 81$), which proves $\log_{10}(\varphi) > 1/5$. Hence

$$
\frac{N - 1}{5} < (N - 1)\log_{10}(\varphi) < d \implies N - 1 < 5d
$$

Because $N - 1$ and $5d$ are integers, $N - 1 \le 5d - 1$, so $N \le 5d$. $\square$

As verified in `code/verify_proofs.py`, $(F_{12}, F_{11}) = (144, 89)$ ($d = 2$ digits) takes exactly $N = 10 = 5 \times 2$ steps—hitting Lamé's bound on the nose—while every 100-digit input finishes in at most $500$ steps!

#### Bonus: A Tiny Lean 4 Preview

Here is how our Fibonacci definition starts inside Lean 4's verified kernel:

```lean
def fib : Nat -> Nat
  | 0     => 0
  | 1     => 1
  | n + 2 => fib (n + 1) + fib n

theorem fib_12 : fib 12 = 144 := rfl
theorem fib_step (n : Nat) : fib (n + 2) = fib (n + 1) + fib n := rfl
```

> **Try It Yourself (5 mins):** (1) Trace `euclid_gcd(34, 21)` ($F_9, F_8$) step by step and compare its step count to Lamé's bound $5d$. (2) Verify algebraically using only $\varphi^2 = \varphi + 1$ that $\varphi^5 = 5\varphi + 3$.

---

## Part 6: Strategy, Intuition, and Troubleshooting

### 31. How Mathematicians Actually Find Proofs

Once you know the core proof techniques, the hardest challenge is staring at a blank page and deciding where to push first. George Pólya's classic *How to Solve It* (1945) breaks discovery into four steps:

1. **Understand the problem:** Identify exact hypotheses, conclusion, variable domains, and definitions; test $n = 0, 1, 2, 3$ in Python.
2. **Devise a plan:** Connect given to goal using the heuristics below.
3. **Carry out the plan:** Audit every single line like a strict compiler.
4. **Look back:** Check boundary cases, confirm every hypothesis was used, and look for a cleaner argument (like our 3-line Cassini proof in §29!).

#### Five Heuristics for Breaking Open Stubborn Proofs

- **Work Backward:** Write down the exact equation you need at the end and ask *"What earlier step hands me this?"* (Used in §20 for $\delta = \varepsilon/3$ and §27 for Cassini's Identity.) Just reverse the flow in your final write-up!
- **Test Extreme / Degenerate Cases:** Plug in $n = 0$, $n = 1$, $\emptyset$, $f(x) = 0$, or identical inputs ($a = b$). Edge cases either expose counterexamples immediately or reveal the skeleton of the proof.
- **Strengthen the Induction Hypothesis:** Counterintuitively, a weaker statement is often *harder* to prove by induction because $P(k)$ gives too little leverage to prove $P(k+1)$! Proving $\sum_{i=1}^n \frac{1}{i^2} < 2$ fails directly, whereas strengthening to $\sum_{i=1}^n \frac{1}{i^2} \le 2 - \frac{1}{n}$ sails right through:

$$
\begin{aligned}
\left(2 - \frac{1}{k}\right) + \frac{1}{(k+1)^2}
  &< 2 - \frac{1}{k} + \frac{1}{k(k+1)} \\
  &= 2 - \frac{1}{k+1}
\end{aligned}
$$

We used this exact trick in §26 by strengthening parity to the full triple $(F_{3q}, F_{3q+1}, F_{3q+2})$.

- **Solve a Toy Case First:** Prove the claim for $n = 2$ or $n = 3$ before tackling arbitrary $n$; the general engine usually appears right inside $n = 3$.
- **Switch Representations:** Turn divisibility into equations ($b = ak$), set equalities into logic, or algebraic sums into combinatorial double-counting (§18).

> **Try It Yourself (5 mins):** Use induction strengthening to prove that for all integers $n \ge 1$, $\sum_{i=1}^{n} \frac{1}{i(i+1)} < 1$. *(Hint: test $n = 1, 2, 3, 4$ to discover the exact closed form $n/(n+1)$ first!)*

---

### 32. Choosing the Right Proof Technique on Sight

Experienced proof writers read the **outermost logical structure** of a theorem and let that structure dictate their first two sentences:

| Statement Shape | First Move | Opening Sentence Template |
|---|---|---|
| *"For all $x \in S$, if $P(x)$ then $Q(x)$"* (clean $P$) | **Direct Proof (§7)** | *"Let $x \in S$ be arbitrary and assume $P(x)$."* |
| *"If $P$ then $Q$"* (messy $P$; negative/"or" in $Q$) | **Contrapositive (§8)** | *"We prove the contrapositive: assume $\neg Q$..."* |
| *"Irrational," "infinitely many," "no such $x$"* | **Contradiction (§9)** | *"Suppose, for the sake of contradiction, that..."* |
| *"$P$ if and only if $Q$"* | **Two-Way Split (§4)** | *"($\Rightarrow$) Assume $P$... ($\Leftarrow$) Assume $Q$..."* |
| *"For every integer $n \ge n_0$, ..."* | **Weak / Strong Induction (§13)** | *"We proceed by induction on $n \ge n_0$. Base case..."* |
| *"There exists (a unique) $x$..."* | **Witness + $x_1 = x_2$ (§12)** | *"Consider $x = \dots$ Uniqueness: suppose $x_1, x_2$..."* |
| *"$A = B$"* (sets) | **Double Inclusion (§14)** | *"Let $x \in A$... Conversely, let $x \in B$..."* |
| *"$f$ injective / surjective"* | **Function Maps (§15)** | *"Assume $f(x_1) = f(x_2)$..."* / *"Let $y \in B$; set $x = \dots$"* |
| *"At least two ... share ..."* | **Pigeonhole (§18)** | *"Define $N$ pigeons and $k < N$ holes..."* |
| *"$\lim_{x \to a} f(x) = L$"* | **$\varepsilon$-$\delta$ Reversal (§20)** | *"Let $\varepsilon > 0$ be arbitrary. Set $\delta = \dots$"* |
| *"Prove or disprove..."* | **Python Check (§6, §11)** | Sweep $0$, negatives, $1$, $2$, and fractions first! |

#### Peeling Nested Logic Outside-In

Look at *"For every odd integer $a$, there exists a unique integer $k$ such that $a^2 = 8k + 1$."* Peel one layer at a time:

1. Outer $\forall a$ odd: *"Let $a = 2m + 1$ ($m \in \mathbb{Z}$)."*
2. Next layer $\exists! k$:
    - *Existence:* $a^2 = 4m^2 + 4m + 1 = 4m(m+1) + 1$. By a 2-case parity split (§10), one of the consecutive integers $m, m + 1$ is even, so $m(m+1) = 2j$ ($j \in \mathbb{Z}$). Thus $a^2 = 8j + 1$, giving witness $k = j$.
    - *Uniqueness:* If $8k_1 + 1 = a^2 = 8k_2 + 1$, subtracting $1$ and dividing by $8$ yields $k_1 = k_2$. $\square$

> **Try It Yourself (4 mins):** Without writing full proofs, name the recommended proof method and write the **exact first two sentences** for each claim: (1) *"If $a + b$ is odd, then $a$ is odd or $b$ is odd."* (2) *"For every integer $n \ge 4$, $2^n < n!$."* (3) *"The set of all finite binary strings $\{0, 1\}^*$ is countably infinite."*

---

### 33. Avoiding Subtle Traps and Classic Fallacies

Dissecting bogus proofs trains your radar faster than anything else. Watch out for these six repeat offenders:

1. **Hidden Division by Zero (The "$1 = 2$" Trick):** Starting from $a = b \ne 0$: $a^2 = ab \Rightarrow a^2 - b^2 = ab - b^2 \Rightarrow (a - b)(a + b) = b(a - b)$. Dividing both sides by $(a - b)$ yields $a + b = b \Rightarrow 2b = b \Rightarrow 2 = 1$! **The bug:** $a - b = 0$! Always prove an expression is nonzero before dividing or canceling it.
2. **Circular Reasoning / Proving the Converse:** Starting from your desired conclusion and simplifying until you hit "$1 = 1$" proves **nothing** (remember: from the false assumption $-1 = 1$, squaring both sides gives the true statement $1 = 1$!). Every proof step must march forward from hypotheses to conclusion.
3. **Proof by Example:** Checking $n = 1, 2, 3, 4, 5$ never proves $\forall n$ (remember Euler's $n^2 + n + 41$ and Pólya's $906{,}150{,}257$ in §1).
4. **Quantifier Swaps & Infinite Minimums:** Taking $\delta = \min_x \delta_x$ over *infinitely many* positive $\delta_x$ can collapse to $0$ (e.g., $\inf\{1/n\} = 0$), breaking $\delta > 0$.
5. **Domain & Square-Root Errors:** Remember $\sqrt{x^2} = |x|$, NOT $x$! And never multiply an inequality by $c$ without knowing whether $c > 0$, $c = 0$, or $c < 0$.
6. **Broken Induction Transitions:** Remember the "all horses" fallacy (§13): always test your inductive step concretely on the first bridge $k = n_0 \to n_0 + 1$.

> [!WARNING]
> **Auditing AI-Generated Proofs:** AI assistants are wonderful brainstorming partners, yet they routinely slip Traps 1, 2, 4, and 6 into smooth-sounding prose. Always audit every line with §21's checklist (or verify in Lean 4) before trusting an AI proof.

> **Try It Yourself (4 mins):** Pinpoint the exact hidden bug in this bogus proof that every real number equals its negative: *"Let $x \in \mathbb{R}$. Then $\sqrt{x^2} = \sqrt{(-x)^2}$. Canceling square roots and squares gives $x = -x$."*

---

### 34. "My Proof Is Stuck (or Probably Wrong), Now What?"

Getting stuck is completely normal—even Fields Medalists get stuck weekly. Run this triage flowchart and symptom table whenever a proof stalls or feels suspicious:

```mermaid
flowchart TD
    A["Proof is stuck or feels shaky"] --> B["Step 1: Test 20+ cases & edges in Python"]
    B --> C{"Found a counterexample?"}
    C -- "Yes!" --> D["Statement (or your lemma) is FALSE — fix or disprove it"]
    C -- "No" --> E["Step 2: Unpack EVERY definition into raw equations"]
    E --> F{"Algebra messy or conclusion negative?"}
    F -- "Yes" --> G["Switch to Contrapositive or Contradiction"]
    F -- "No" --> H["Check: Unused hypothesis? Need Strong Induction or WLOG?"]
    H --> I["Try toy case n = 2, 3 & work backward on scratchpad"]
```

#### Symptom-to-Action Troubleshooting Playbook

| Symptom | Likely Cause | Immediate Fix |
|---|---|---|
| **Can't write sentence 1.** | Definitions not unpacked; outer logic ignored. | Write down every formal definition, then copy the opening sentence from §32. |
| **Algebra turns into roots or messy division.** | Used Direct Proof when Contrapositive is cleaner. | Flip $P \Rightarrow Q$ to $\neg Q \Rightarrow \neg P$ (§8). |
| **Stuck for 20+ minutes on every path.** | The claim (or a helper lemma) is probably **false**! | Test $0, 1, 2$, negatives, fractions, and duplicates in Python (§6) to hunt a counterexample. |
| **Finished proof never used a hypothesis (e.g., "$p$ prime").** | Very likely a **hidden logical bug**! | Plug a counterexample violating that unused hypothesis into every line to see where your proof breaks. |
| **Induction stuck at $P(k) \Rightarrow P(k+1)$.** | Need **strong induction** or a **stronger IH**. | Check if $k+1$ splits into arbitrary smaller parts (§13) or strengthen the formula (§31). |
| **Contradiction proof assumes $P \land \neg Q$ and contradicts $P$ without using $P$ mid-proof.** | Cluttered contrapositive in disguise. | Rewrite cleanly as a contrapositive proof (§8). |
| **Proved $A \subseteq B$ and stopped.** | Missing half of double inclusion (or $\Leftarrow$ of "iff"). | Add a second paragraph proving $B \subseteq A$ (or verify every step is genuinely $\iff$). |
| **$\varepsilon$-$\delta$ proof has $\delta$ depending on $x$.** | Illegal quantifier dependency ($\delta$ may only depend on $\varepsilon$ and fixed $a$). | Cap $\delta \le 1$ first, bound the $x$-factor by a constant $C$, and pick $\delta = \min(1, \varepsilon/C)$ (§20). |
| **Loop invariant passes tests but loop hangs.** | Proved Initialization & Maintenance, skipped **Termination**. | Exhibit a non-negative integer variant that strictly decreases every iteration (§23). |
| **Peer or AI proof sounds "too smooth."** | Possible Trap 1–6 (div-by-zero, swapped quantifier, $k=1 \to 2$ gap). | Trace concretely on $n = 0, 1, 2$, verify every denominator $\ne 0$, and expand every "clearly." |

#### The 60-Second Pre-Submission Checklist

Before submitting, publishing, or merging a verified algorithm, verify five green lights:

1. **Forward flow:** Zero circularity; never assumed the conclusion.
2. **Variable hygiene:** Every variable declared with its domain; zero name collisions.
3. **Zero division guarded:** Every denominator or canceled factor proved nonzero.
4. **Exhaustive coverage:** All cases covered; induction step verified at $k = n_0 \to n_0 + 1$.
5. **Both halves complete:** $\Rightarrow$ and $\Leftarrow$ for every "iff"; $A \subseteq B$ and $B \subseteq A$ for set equality; existence and uniqueness for every $\exists!$.

All five green? Drop that $\square$ at the bottom right—you are officially **pro enough** at mathematical proofs.

> **Try It Yourself (4 mins):** Diagnose why this weak induction stalls and fix it: *"Theorem: $\sum_{i=1}^n \frac{1}{2^i} < 1$ for all $n \ge 1$. Base $n=1$: $1/2 < 1$. Step: Assume $\sum_{i=1}^k \frac{1}{2^i} < 1$; adding $\frac{1}{2^{k+1}}$ gives $< 1 + \frac{1}{2^{k+1}}$... stuck!"*

---

## Appendix A: The "Pro Enough" Mathematical Proofs Cheat Sheet

### Proof Templates by Statement Type

| Goal Statement | Technique | Exact Opening & Closing Moves |
|---|---|---|
| $P \Rightarrow Q$ | Direct Proof (§7) | Assume $P$. Unpack definitions. Deduce $Q$. |
| $P \Rightarrow Q$ | Contrapositive (§8) | Assume $\neg Q$. Unpack definitions. Deduce $\neg P$. |
| Any statement $S$ | Contradiction (§9) | Assume $\neg S$ (for $P \Rightarrow Q$, assume $P \land \neg Q$). Derive $R \land \neg R$. |
| $P \iff Q$ | Two-Way Split (§4) | ($\Rightarrow$) Assume $P$, prove $Q$. ($\Leftarrow$) Assume $Q$, prove $P$. |
| $\forall x \in S,\ P(x)$ | Arbitrary Element / Cases | Let $x \in S$ be arbitrary (split into exhaustive cases if needed); prove $P(x)$. |
| $\forall n \ge n_0,\ P(n)$ | Weak Induction (§13) | Base case $P(n_0)$. Assume $P(k)$, prove $P(k+1)$. |
| $\forall n \ge n_0,\ P(n)$ | Strong Induction (§13) | Base case(s). Assume $P(n_0) \dots P(k)$, prove $P(k+1)$. |
| $\exists x \in S,\ P(x)$ | Existence (§12) | Exhibit witness $x$, verify $x \in S$, verify $P(x)$ holds. |
| $\exists!\, x \in S,\ P(x)$ | Existence + Uniqueness | Prove existence; then suppose $x_1, x_2$ both work and prove $x_1 = x_2$. |
| $A = B$ (sets) | Double Inclusion (§14) | Prove $A \subseteq B$ ($x \in A \Rightarrow x \in B$) and $B \subseteq A$ ($x \in B \Rightarrow x \in A$). |
| $f$ injective / surjective | Function Maps (§15) | Injective: assume $f(x_1)=f(x_2)$, prove $x_1=x_2$. Surjective: pick $y \in B$, find $x \in A$ with $f(x)=y$. |
| Disprove $\forall x,\ P(x)$ | Counterexample (§11) | Exhibit ONE concrete $x_0 \in S$ making $P(x_0)$ false. |
| Loop correctness | Loop Invariant (§23) | Prove Initialization, Maintenance, and Termination (strictly decreasing variant $\ge 0$). |

### Mechanical Negation Rules

| Original Statement | Exact Negation | Watch Out For |
|---|---|---|
| $P \land Q$ | $(\neg P) \lor (\neg Q)$ | De Morgan flips "and" to "or." |
| $P \lor Q$ | $(\neg P) \land (\neg Q)$ | De Morgan flips "or" to "and." |
| $P \Rightarrow Q$ | $P \land (\neg Q)$ | NEVER another "if-then" statement! |
| $\forall x \in S,\ P(x)$ | $\exists x \in S,\ \neg P(x)$ | Keep domain $S$ unchanged. |
| $\exists x \in S,\ P(x)$ | $\forall x \in S,\ \neg P(x)$ | Keep domain $S$ unchanged. |
| $\forall x \exists y,\ P(x, y)$ | $\exists x \forall y,\ \neg P(x, y)$ | Flip every quantifier left-to-right. |

### Quantifier and Implication Translations

| English Phrasing | Logical Form |
|---|---|
| If $P$, then $Q$ / $P$ implies $Q$ / $Q$ if $P$ / $P$ only if $Q$ | $P \Rightarrow Q$ |
| $P$ is sufficient for $Q$ / $Q$ is necessary for $P$ | $P \Rightarrow Q$ |
| $P$ if and only if $Q$ / $P$ is necessary and sufficient for $Q$ | $P \iff Q$ |
| For every / for any / for each $x$ in $S$ | $\forall x \in S$ |
| There exists / for some / at least one $x$ in $S$ | $\exists x \in S$ |
| There exists a unique / exactly one $x$ in $S$ | $\exists!\, x \in S$ |

### Core Definitions at a Glance

| Concept | Exact Mathematical Definition |
|---|---|
| $n$ is **even** / **odd** | $\exists k \in \mathbb{Z},\ n = 2k$ / $\exists k \in \mathbb{Z},\ n = 2k + 1$ |
| $a \mid b$ ($a$ divides $b$) | $\exists k \in \mathbb{Z},\ b = ak$ |
| $p$ is **prime** | $p \in \mathbb{Z},\ p > 1$, only positive divisors are $1$ and $p$ |
| $r$ is **rational** ($r \in \mathbb{Q}$) | $\exists p, q \in \mathbb{Z},\ q \ne 0 \text{ and } r = p/q$ |
| $a \equiv b \pmod n$ | $n \mid (a - b)$ |
| **Equivalence relation** $\sim$ | Reflexive ($a \sim a$), Symmetric ($a \sim b \Rightarrow b \sim a$), Transitive ($a \sim b \land b \sim c \Rightarrow a \sim c$) |
| **Limit** $\lim_{x \to a} f(x) = L$ | $\forall \varepsilon > 0\ \exists \delta > 0\ \forall x\ (0 < |x-a| < \delta \Rightarrow |f(x)-L| < \varepsilon)$ |

### Logic Symbols, Number Sets, and Greek Letters

| Symbol | Name / Meaning | Symbol | Name / Meaning |
|---|---|---|---|
| $\forall,\ \exists,\ \exists!$ | For all, there exists, exists unique | $\mathbb{N},\ \mathbb{Z}$ | Natural numbers $\{0,1,2,\dots\}$, integers |
| $\neg,\ \land,\ \lor$ | Not, and, inclusive or | $\mathbb{Q},\ \mathbb{R}$ | Rational numbers, real numbers |
| $\Rightarrow,\ \iff,\ \equiv$ | Implies, iff, logically equivalent | $\varepsilon$ (epsilon) | Arbitrary positive output tolerance |
| $\in,\ \notin,\ \subseteq$ | Element of, not in, subset of | $\delta$ (delta) | Matching positive input radius |
| $\cup,\ \cap,\ \setminus,\ ^c$ | Union, intersection, difference, complement | $\varphi$ (phi) | Golden ratio $(1+\sqrt{5})/2 \approx 1.618$ |
| $\emptyset,\ \mathcal{P}(A)$ | Empty set, power set of $A$ | $\psi$ (psi) | Golden conjugate $(1-\sqrt{5})/2 \approx -0.618$ |
| $a \mid b,\ a \nmid b$ | $a$ divides $b$, $a$ does not divide $b$ | $\pi$ (pi) | Circle circumference-to-diameter ratio |
| $\square$ (Q.E.D.) | End of proof | $\Sigma$ (Sigma) | Summation operator ($\sum$) |

---

## Appendix B: The "Pro Enough" Glossary

### A

- **Antecedent:** The "if" clause $P$ in an implication $P \Rightarrow Q$; also called the hypothesis.
- **Archimedean Property:** The fundamental property of real numbers stating that for every real number $x$, there exists a natural number $N > x$ (no real number is infinitely large).
- **Axiom:** A foundational mathematical statement accepted without proof as a starting rule of a deductive system.

### B

- **Base Case:** The starting step $P(n_0)$ proved directly at the beginning of a mathematical induction proof.
- **Bézout's Identity:** The theorem that for any integers $a$ and $b$ not both zero, there exist integers $x$ and $y$ such that $ax + by = \gcd(a, b)$.
- **Biconditional ($\iff$):** A two-way logical statement "$P$ if and only if $Q$" ("iff"), true precisely when $P$ and $Q$ share the same truth value.
- **Bijection:** A function that is both injective (one-to-one) and surjective (onto), establishing an exact pairing between its domain and codomain.
- **Binet's Formula:** The closed-form expression $F_n = (\varphi^n - \psi^n)/\sqrt{5}$ giving the $n$-th Fibonacci number directly from the golden ratio $\varphi$ and its conjugate $\psi$.
- **Borwein Integrals:** A famous family of trigonometric integrals whose first seven values equal exactly $\pi/2$ before dropping slightly below $\pi/2$ on the eighth term.

### C

- **Cantor's Diagonalization:** Georg Cantor's contradiction proof that $(0, 1)$ and $\mathbb{R}$ are uncountable, constructed by changing the $n$-th decimal digit of the $n$-th listed real number.
- **Cardinality ($|A|$):** The size of a set; two sets have the same cardinality if and only if there exists a bijection between them.
- **Cartesian Product ($A \times B$):** The set of all ordered pairs $(a, b)$ with $a \in A$ and $b \in B$.
- **Cassini's Identity:** The Fibonacci identity $F_{n+1}F_{n-1} - F_n^2 = (-1)^n$ for all $n \ge 1$.
- **Circular Reasoning:** The logical fallacy of assuming the conclusion you are trying to prove (or an equivalent statement) inside your own proof.
- **Codomain:** The declared target set $B$ of a function $f : A \to B$ (which may be larger than the actual image $f(A)$).
- **Combinatorial Proof (Double-Counting):** Proving an algebraic identity $\text{LHS} = \text{RHS}$ by counting the exact same finite set in two different ways.
- **Complement ($A^c$):** All elements of a universal set $U$ that do not belong to $A$.
- **Composition ($g \circ f$):** Applying one function to the output of another: $(g \circ f)(x) = g(f(x))$.
- **Conclusion:** The "then" clause $Q$ in an implication $P \Rightarrow Q$; also called the consequent.
- **Congruence Modulo $n$ ($a \equiv b \pmod n$):** The equivalence relation on $\mathbb{Z}$ meaning $n \mid (a - b)$.
- **Conjecture:** A mathematical statement suspected to be true that has not yet been proved or disproved.
- **Conjunction ($P \land Q$):** Logical "and," true only when both $P$ and $Q$ are true.
- **Consequent:** The "then" clause $Q$ in an implication $P \Rightarrow Q$.
- **Constructive Proof:** An existence proof that explicitly builds or specifies a witness object satisfying the desired property.
- **Contradiction (Proof by):** Proving a statement $S$ by assuming $\neg S$ and deducing an explicit logical impossibility ($R \land \neg R$).
- **Contrapositive ($\neg Q \Rightarrow \neg P$):** Formed by flipping and negating $P \Rightarrow Q$; always logically equivalent to the original implication.
- **Converse ($Q \Rightarrow P$):** Formed by reversing $P \Rightarrow Q$; logically independent of the original implication.
- **Coprime (Relatively Prime):** Two integers whose greatest common divisor is $1$.
- **Corollary:** A theorem that follows almost immediately from an already proved theorem.
- **Countable / Countably Infinite:** A set that is either finite or has the same cardinality as $\mathbb{N}$ (can be listed $a_1, a_2, a_3, \dots$).
- **Counterexample:** A single concrete object satisfying the hypotheses of a universal claim while violating its conclusion, disproving the claim.
- **Curry-Howard Correspondence:** The bridge between logic and computer science identifying mathematical propositions with programming types and proofs with programs.

### D

- **De Morgan's Laws:** The negation rules $\neg(P \land Q) \equiv \neg P \lor \neg Q$ and $\neg(P \lor Q) \equiv \neg P \land \neg Q$ (and their set counterparts $(A \cup B)^c = A^c \cap B^c$ and $(A \cap B)^c = A^c \cup B^c$).
- **Definition:** An exact, unambiguous specification of a mathematical term or object; always acts as a two-way "if and only if."
- **Dependent Type Theory:** The formal logical foundation behind proof assistants like Lean 4 and Rocq, where types can depend on values.
- **Direct Proof:** Proving $P \Rightarrow Q$ by assuming $P$, unpacking definitions, and deducing $Q$ step by step.
- **Disjunction ($P \lor Q$):** Logical inclusive "or," true when $P$ is true, $Q$ is true, or both are true.
- **Divisibility ($a \mid b$):** The relation stating $b = ak$ for some integer $k$.
- **Division Algorithm:** The theorem that for integers $a$ and $b > 0$, there exist unique integers $q$ and $r$ with $a = bq + r$ and $0 \le r < b$.
- **Domain:** The set $A$ of valid inputs for a function $f : A \to B$, or the universe of discourse over which a quantifier ranges.
- **Double Inclusion:** Proving two sets $A$ and $B$ are equal by proving both $A \subseteq B$ and $B \subseteq A$.

### E

- **Element-Chasing:** Proving set inclusions by picking an arbitrary element $x \in A$ and tracing its logical membership conditions to show $x \in B$.
- **Empty Set ($\emptyset$):** The unique set containing zero elements; vacuously a subset of every set.
- **Epsilon-Delta Definition:** The formal quantifier definition of a function limit $\lim_{x \to a} f(x) = L$.
- **Equivalence Class ($[a]$):** The set of all elements equivalent to $a$ under a given equivalence relation.
- **Equivalence Relation:** A binary relation that is reflexive, symmetric, and transitive; partitions its underlying set into disjoint equivalence classes.
- **Euclid's Algorithm:** The ancient division-remainder algorithm computing $\gcd(a, b)$ via repeated replacement $(x, y) \mapsto (y, x \bmod y)$.
- **Euclid's Lemma:** The theorem that if a prime $p$ divides a product $ab$, then $p \mid a$ or $p \mid b$.
- **Euler's Polynomial ($n^2 + n + 41$):** A quadratic generating primes for $n = 0, \dots, 39$ before producing the composite $1681 = 41^2$ at $n = 40$.
- **Exclusive Or (XOR):** "Either $P$ or $Q$, but not both" (unlike standard mathematical $\lor$).
- **Exhaustive Cases:** A collection of cases covering 100% of all possible objects in the domain without leaving any gap.
- **Existence Proof:** A proof establishing $\exists x \in S,\ P(x)$, either constructively or non-constructively.
- **Existential Quantifier ($\exists$):** Symbol meaning "there exists at least one."
- **Extended Euclidean Algorithm:** The variant of Euclid's algorithm that also computes integers $x, y$ satisfying Bézout's Identity $ax + by = \gcd(a, b)$.

### F

- **Fermat Numbers ($F_k = 2^{2^k} + 1$):** Numbers conjectured by Fermat to all be prime; Euler disproved this in 1732 by factoring $F_5 = 641 \times 6{,}700{,}417$.
- **Fibonacci Sequence ($F_n$):** The sequence defined by $F_0 = 0$, $F_1 = 1$, and $F_n = F_{n-1} + F_{n-2}$ for $n \ge 2$.
- **Flyspeck Project:** Thomas Hales's 2014 formal computer verification of the Kepler Conjecture in HOL Light and Isabelle.
- **Four-Color Theorem:** Every planar map can be colored with at most four colors so adjacent regions differ; proved with computer case-checking in 1976 and formally verified in Coq/Rocq in 2005.
- **Function ($f : A \to B$):** A rule assigning each element of domain $A$ to exactly one element of codomain $B$.
- **Fundamental Theorem of Arithmetic:** Every integer $n \ge 2$ can be factored into prime numbers uniquely up to the order of factors.

### G

- **Golden Ratio ($\varphi$):** The positive root $(1 + \sqrt{5})/2 \approx 1.618034$ of $x^2 - x - 1 = 0$.
- **Greatest Common Divisor ($\gcd(a, b)$):** The largest positive integer dividing both $a$ and $b$.

### H

- **Handshake Lemma:** In any finite graph, the sum of all vertex degrees equals twice the number of edges.
- **Hilbert's Hotel:** David Hilbert's thought experiment showing a countably infinite full hotel can still accommodate new guests via a bijection $n \mapsto n + 1$.
- **Hypothesis:** The starting assumption $P$ of an implication $P \Rightarrow Q$.

### I

- **Image (Range):** The set $f(A) = \{f(a) : a \in A\}$ of outputs actually produced by a function $f : A \to B$.
- **Implication ($P \Rightarrow Q$):** A conditional statement "if $P$, then $Q$," false only when $P$ is true and $Q$ is false.
- **Inclusive Or ($\lor$):** Standard mathematical "or," true when at least one (or both) of its inputs is true.
- **Inductive Hypothesis (IH):** The assumption $P(k)$ (weak) or $P(n_0) \dots P(k)$ (strong) used inside the inductive step.
- **Inductive Step:** Proving $P(k) \Rightarrow P(k+1)$ (or $P(n_0)\dots P(k) \Rightarrow P(k+1)$) for an arbitrary $k \ge n_0$.
- **Injective (One-to-One):** A function where distinct inputs always produce distinct outputs: $f(x_1) = f(x_2) \Rightarrow x_1 = x_2$.
- **Intersection ($A \cap B$):** The set of elements belonging to both $A$ and $B$.
- **Inverse (Function):** For a bijection $f : A \to B$, the unique function $f^{-1} : B \to A$ undoing $f$.
- **Inverse (Statement):** $\neg P \Rightarrow \neg Q$, formed by negating both sides of $P \Rightarrow Q$; equivalent to the converse, not the original.
- **Irrational Number:** A real number that cannot be expressed as a ratio $p/q$ of integers with $q \ne 0$.

### K

- **Kepler Conjecture:** The theorem that face-centered cubic / hexagonal close packing achieves the maximum density ($\pi/\sqrt{18}$) of equal spheres in 3D space.

### L

- **Lamé's Theorem:** Gabriel Lamé's 1844 theorem proving Euclid's GCD algorithm takes at most $5$ times the number of decimal digits of the smaller input.
- **Law of Excluded Middle:** The classical logical principle that every proposition $P$ is either true or false ($P \lor \neg P$).
- **Lean 4:** A modern open-source interactive proof assistant and functional programming language based on dependent type theory.
- **Lemma:** A smaller helper theorem proved primarily to support a larger theorem.
- **Loop Invariant:** A logical assertion that holds before a loop begins and after every iteration, used to prove algorithms correct.
- **Loop Variant:** A non-negative integer expression that strictly decreases on every loop iteration, proving termination via Well-Ordering.

### M

- **Mathlib:** The large community-maintained library of formally verified mathematics written in Lean 4.
- **Modular Arithmetic:** Arithmetic performed on remainders modulo a fixed positive integer $n$.

### N

- **Natural Numbers ($\mathbb{N}$):** The counting numbers $\{0, 1, 2, \dots\}$ (some texts start at $1$; always check a book's convention).
- **Necessary Condition:** $Q$ is necessary for $P$ means $P \Rightarrow Q$ ($P$ cannot hold without $Q$).
- **Negation ($\neg P$):** The opposite truth value of statement $P$.
- **Non-Constructive Proof:** An existence proof demonstrating that an object must exist without exhibiting a specific example.

### P

- **Partial Correctness:** Proof that *if* a program terminates, its output satisfies the postcondition (does not rule out infinite loops).
- **Partition:** Splitting a set $A$ into non-empty, pairwise disjoint subsets whose union equals $A$.
- **Pascal's Identity:** The binomial identity $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$.
- **Pigeonhole Principle:** Placing more than $n$ objects into $n$ boxes forces at least one box to contain at least two objects.
- **Pólya's Conjecture:** A 1919 conjecture about prime factor parity that held up to $906{,}150{,}256$ before failing at $906{,}150{,}257$.
- **Postcondition / Precondition:** The logical property guaranteed when an algorithm finishes / assumed when it begins.
- **Power Set ($\mathcal{P}(A)$):** The set of all subsets of $A$ (having $2^{|A|}$ elements for finite $A$).
- **Prime Number:** An integer $p > 1$ whose only positive divisors are $1$ and $p$.
- **Proof Assistant:** Software (such as Lean 4, Rocq, HOL Light, or Isabelle) that mechanically checks every step of a formal proof against a small trusted kernel.
- **Proposition:** A proved mathematical statement of intermediate importance.

### Q

- **Q.E.D. ($\square$):** Abbreviation for Latin *quod erat demonstrandum* ("which was to be demonstrated"), marking the end of a proof.
- **Quantifier:** A logical symbol ($\forall$ or $\exists$) binding a variable over a domain.

### R

- **Rational Numbers ($\mathbb{Q}$):** The set of all fractions $p/q$ with $p, q \in \mathbb{Z}$ and $q \ne 0$.
- **Real Numbers ($\mathbb{R}$):** The complete continuum of rational and irrational numbers on the number line.
- **Reductio ad Absurdum:** Classical Latin name for proof by contradiction.
- **Reflexive:** A relation property requiring $a \sim a$ for every $a$ in the domain.
- **Relation:** A subset $R \subseteq A \times B$ pairing elements of $A$ with elements of $B$.
- **Riemann Hypothesis (RH):** The famous Millennium Prize Problem conjecturing that all nontrivial zeros of the Riemann zeta function lie on the critical line $\operatorname{Re}(s) = 1/2$.
- **Rocq (formerly Coq):** A widely used interactive proof assistant based on the Calculus of Inductive Constructions, used to formally verify the Four-Color Theorem.
- **Russell's Paradox:** Bertrand Russell's 1901 paradox showing that naive unrestricted set comprehension leads to contradiction via $R = \{x : x \notin x\}$.

### S

- **Set:** An unordered collection of distinct elements.
- **Set Difference ($A \setminus B$):** The set of elements in $A$ that are not in $B$.
- **Strong Induction:** Induction where the inductive step assumes $P(m)$ holds for *all* $n_0 \le m \le k$ to prove $P(k+1)$.
- **Subset ($A \subseteq B$):** Every element of $A$ is also an element of $B$.
- **Sufficient Condition:** $P$ is sufficient for $Q$ means $P \Rightarrow Q$ (having $P$ guarantees $Q$).
- **Surjective (Onto):** A function $f : A \to B$ hitting every single element of its codomain $B$.
- **Symmetric:** A relation property requiring that whenever $a \sim b$, we also have $b \sim a$.

### T

- **Termination:** Proof that a loop or recursive algorithm finishes in finitely many steps.
- **Theorem:** A major mathematical claim established by a rigorous proof.
- **Total Correctness:** Partial correctness plus guaranteed termination.
- **Transitive:** A relation property requiring that whenever $a \sim b$ and $b \sim c$, we also have $a \sim c$.
- **Truth Table:** A table listing the truth value of a compound logical expression for every possible combination of truth values of its inputs.

### U

- **Uncountable:** An infinite set strictly larger than $\mathbb{N}$ whose elements cannot be listed in a sequence (e.g., $\mathbb{R}$).
- **Union ($A \cup B$):** The set of elements belonging to $A$, to $B$, or to both.
- **Uniqueness Proof ($\exists!$):** Showing at most one object satisfies a property, usually by assuming $x_1$ and $x_2$ both satisfy it and proving $x_1 = x_2$.
- **Universal Generalization:** The rule allowing a proof for a completely arbitrary $x \in S$ to establish $\forall x \in S,\ P(x)$.
- **Universal Quantifier ($\forall$):** Symbol meaning "for all" or "for every."

### V

- **Vacuous Truth:** An implication $P \Rightarrow Q$ being automatically true whenever its hypothesis $P$ is false.

### W

- **Weak Induction:** Standard induction proving base case $P(n_0)$ and step $P(k) \Rightarrow P(k+1)$.
- **Well-Ordering Principle (WOP):** Every non-empty subset of the non-negative integers $\mathbb{N}$ has a smallest element.
- **Without Loss of Generality (WLOG):** Shorthand skipping a symmetric case that follows identically by relabeling variables.

---

## Appendix C: Where to Learn More

### Free & Classic Proof Textbooks

- **Richard Hammack, *Book of Proof* (3rd Edition, free online & print):** Arguably the clearest, most approachable introductory proof textbook ever written—available completely free as a legal PDF at [richardhammack.github.io/BookOfProof](https://richardhammack.github.io/BookOfProof/).
- **Daniel J. Velleman, *How to Prove It: A Structured Approach* (Cambridge University Press):** The gold standard for turning logical structure into mechanical proof skeletons; pairs especially well with Parts 1–3 of this guide.
- **Kevin Houston, *How to Think Like a Mathematician* (Cambridge University Press):** Packed with practical advice on reading proofs actively, writing clean mathematical prose, and avoiding rookie traps.
- **Jay Cummings, *Proofs: A Long-Form Mathematics Textbook*:** Friendly, conversational, intuition-first tour of proofs with plenty of worked scratchwork and historical stories.
- **George Pólya, *How to Solve It* (Princeton University Press):** The timeless 1945 classic on mathematical problem-solving heuristics, working backward, and testing special cases.
- **Terence Tao, *Analysis I* (Springer):** Starts from the Peano axioms and builds real numbers, limits, and $\varepsilon$-$\delta$ calculus rigorously from the ground up with crystal-clear motivation.

### Interactive Proof Assistants & Formal Math

- **The Natural Number Game (Lean 4) — [adam.math.hhu.de](https://adam.math.hhu.de/):** Learn Lean 4 directly in your browser by proving arithmetic theorems like an addictive puzzle game—zero local installation required.
- ***Theorem Proving in Lean 4* & Mathlib Documentation — [lean-lang.org](https://lean-lang.org/):** Official free interactive guide to dependent type theory and tactic proofs in Lean 4.
- **Terence Tao's Blog — [terrytao.wordpress.com](https://terrytao.wordpress.com/):** Regular deep dives on problem-solving, proof strategy, Lean 4 formalization projects (`PrimeNumberTheoremAnd`, PFR), and modern research mathematics.

### Videos, References & Communities

- **3Blue1Brown (YouTube):** Grant Sanderson's visual essays turn abstract proofs (Cantor, Euler, linear algebra, Fourier, calculus) into unforgettable geometric intuition.
- **Numberphile (YouTube):** Accessible interviews with working mathematicians exploring prime numbers, counterexamples, infinite sets, and famous proofs.
- **ProofWiki — [proofwiki.org](https://proofwiki.org/):** A massive community reference catalog of formal definitions and step-by-step proofs across pure math.
- **Mathematics Stack Exchange — [math.stackexchange.com](https://math.stackexchange.com/):** Active Q&A community for getting feedback on your proof drafts (always post your own scratchwork and say where you got stuck!).

---

## Appendix D: Answers to the Try It Yourself Problems

- **§1:** $2^2 - 1 = 3$ (prime), $2^3 - 1 = 7$ (prime), $2^5 - 1 = 31$ (prime), $2^7 - 1 = 127$ (prime), but **$n = 11$ breaks it**: $2^{11} - 1 = 2047 = 23 \times 89$.
- **§2:** (1) Yes: $0 = 2(0)$ with $0 \in \mathbb{Z}$. (2) Yes: $-7 = 2(-4) + 1$ with $k = -4 \in \mathbb{Z}$. (3) Both True: $-15 = 5(-3)$ and $0 = (-5)(0)$. (4) Write $m = 2j + 1$ and $n = 2k + 1$; then $m + n = 2(j + k + 1)$, which is even.
- **§3:** Original (True): *"If $n$ ends in $5$, then $5 \mid n$."* Converse (False, e.g. $n = 10$): *"If $5 \mid n$, then $n$ ends in $5$."* Inverse (False, e.g. $n = 10$): *"If $n$ does not end in $5$, then $5 \nmid n$."* Contrapositive (True): *"If $5 \nmid n$, then $n$ does not end in $5$."*
- **§4:** (1) "$x \le 0$ or $y > 5$." (2) "$n$ is not divisible by $2$ and $n$ is not divisible by $3$." (3) "$f$ is differentiable at $0$ and $f$ is not continuous at $0$."
- **§5:** (1) $\exists n \in \mathbb{Z},\ \forall m \in \mathbb{Z},\ m \le n$. (2) $\forall M \in \mathbb{R},\ \exists x \in S,\ |f(x)| > M$. (3) *"There exists an integer divisible by $6$ that is not divisible by $2$ or not divisible by $3$."*
- **§6:** The sum of the first $n$ odd positive integers equals $n^2$ survives all tested cases (and is proved in §13). The formula $n^2 - n + 11$ fails at **$n = 11$**: $11^2 - 11 + 11 = 121 = 11^2$.
- **§7:** Let $a = 2m + 1$ and $b = 2n$ ($m, n \in \mathbb{Z}$). Then $a^2 + 3b = (4m^2 + 4m + 1) + 6n = 2(2m^2 + 2m + 3n) + 1$. Since $2m^2 + 2m + 3n \in \mathbb{Z}$, $a^2 + 3b$ is odd.
- **§8:** Contrapositive: *"If $x < 10$ and $y < 10$, then $x + y < 20$."* Assume $x < 10$ and $y < 10$. Adding the two strict inequalities gives $x + y < 10 + 10 = 20$. Done!
- **§9:** First check the lemma: if $3 \nmid p$, then $p = 3k + 1$ ($p^2 = 3(3k^2+2k)+1$) or $p = 3k + 2$ ($p^2 = 3(3k^2+4k+1)+1$), so $3 \nmid p^2$; by contrapositive, $3 \mid p^2 \Rightarrow 3 \mid p$. Now assume $\sqrt{3} = p/q$ in lowest terms; then $p^2 = 3q^2 \Rightarrow 3 \mid p \Rightarrow p = 3k \Rightarrow 9k^2 = 3q^2 \Rightarrow q^2 = 3k^2 \Rightarrow 3 \mid q$, contradicting lowest terms!
- **§10:** Factor $n^3 - n = (n - 1)n(n + 1)$. Among three consecutive integers, by cases mod $2$ at least one is even ($2 \mid (n^3 - n)$), and by cases mod $3$ ($n = 3k, 3k+1, 3k+2$) exactly one is divisible by $3$ ($3 \mid (n^3 - n)$). Since $\gcd(2, 3) = 1$, $6 \mid (n^3 - n)$.
- **§11:** (1) Counterexample (universal): $x = 1/2$ gives $(1/2)^2 = 1/4 < 1/2$. (2) Counterexample (universal): $a = 6, b = 2, c = 3$ ($6 \mid 6$, yet $6 \nmid 2$ and $6 \nmid 3$). (3) Universal proof (existential): for every $n \in \mathbb{Z}$, $n^2 + n = n(n+1)$ is a product of two consecutive integers, so one factor is even, forcing $n^2 + n$ to be even—never odd!
- **§12:** Assume $2\log_2 3 = p/q$ with integers $p, q > 0$. Then $\log_2 9 = p/q \implies 9^q = 2^p$. The left side is odd (a power of $9$) and the right side is even ($p \ge 1$), contradiction! Thus $b = 2\log_2 3$ is irrational, $a = \sqrt{2}$ is irrational, and $a^b = (2^{1/2})^{2\log_2 3} = 2^{\log_2 3} = 3 \in \mathbb{Q}$.
- **§13:** Base cases: $8 = 3 + 5$, $9 = 3 + 3 + 3$, $10 = 5 + 5$. Strong inductive step: let $k \ge 10$ and assume every amount $8 \le m \le k$ is formable. For $k + 1 \ge 11$, note $8 \le (k + 1) - 3 = k - 2 \le k$, so $k - 2$ is formable by strong IH; adding one $3$-cent stamp forms $k + 1$.
- **§14:** (1) Let $X \in \mathcal{P}(A)$, so $X \subseteq A$. Since $A \subseteq B$, every $x \in X$ satisfies $x \in A \Rightarrow x \in B$, hence $X \subseteq B$, i.e. $X \in \mathcal{P}(B)$. (2) $x \in A \setminus (B \cup C)$ $\iff$ $x \in A \land \neg(x \in B \lor x \in C)$ $\iff$ $x \in A \land (x \notin B \land x \notin C)$ $\iff$ $(x \in A \land x \notin B) \land (x \in A \land x \notin C)$ $\iff$ $x \in (A \setminus B) \cap (A \setminus C)$.
- **§15:** (1) Not injective: $f(2) = 4 = f(-2)$. Not surjective: no $x \in \mathbb{R}$ gives $x^2 = -1$. Restricting to $f : [0, \infty) \to [0, \infty)$ makes $x \mapsto x^2$ a bijection. (2) Suppose $f(x_1) = f(x_2)$. Apply $g$ to both sides: $g(f(x_1)) = g(f(x_2))$, i.e. $(g \circ f)(x_1) = (g \circ f)(x_2)$. Since $g \circ f$ is injective, $x_1 = x_2$.
- **§16:** Reflexive: $ab = ba$. Symmetric: $ad = bc \Rightarrow cb = da$. Transitive: assume $ad = bc$ and $cf = de$. Multiply first by $f$ and second by $b$: $adf = bcf = bde \implies d(af - be) = 0$. Since $d \ne 0$, dividing by $d$ gives $af = be$, so $(a, b) \sim (e, f)$! (Without $d \ne 0$, transitivity fails: $(1, 1) \sim (0, 0) \sim (1, 2)$!)
- **§17:** Write $ax + by = 1$, $c = am$, and $c = bn$. Multiply by $c$: $c = acx + bcy = a(bn)x + b(am)y = ab(nx + my)$. Since $nx + my \in \mathbb{Z}$, $ab \mid c$.
- **§18:** (1) Partition the $2 \times 2$ square into four $1 \times 1$ squares. By Pigeonhole, $5$ points in $4$ sub-squares put at least $2$ points in the same $1 \times 1$ square, whose maximum distance (the diagonal) is $\sqrt{1^2 + 1^2} = \sqrt{2}$. (2) Way 1: pick the $k$-person team ($\binom{n}{k}$), then pick $1$ of those $k$ as Captain ($\cdot k$). Way 2: pick the Captain first ($n$ choices), then pick the remaining $k - 1$ teammates from the other $n - 1$ people ($\binom{n-1}{k-1}$).
- **§19:** Define $f(x) = a + (b - a)x$ for $x \in (0, 1)$. Since $b - a > 0$, $f$ is strictly increasing (hence injective), maps $(0, 1)$ into $(a, b)$, and for any $y \in (a, b)$, $x = (y - a)/(b - a) \in (0, 1)$ satisfies $f(x) = y$ (surjective).
- **§20:** (1) Scratchwork: $|(5x + 2) - 22| = 5|x - 4| < \varepsilon \Rightarrow \delta = \varepsilon / 5$. Proof: Let $\varepsilon > 0$, set $\delta = \varepsilon / 5$; if $0 < |x - 4| < \delta$, then $|(5x + 2) - 22| = 5|x - 4| < 5(\varepsilon/5) = \varepsilon$. (2) Given $\varepsilon > 0$, choose integer $N > 1/(2\varepsilon)$ (or $N > 1/\varepsilon$). For $n \ge N$, $|1/(2n + 1) - 0| = 1/(2n + 1) < 1/(2n) \le 1/(2N) < \varepsilon$.
- **§21:** Missing hypothesis: **$c > 0$**! The "clearly" step $b - a > 0 \Rightarrow c(b - a) > 0$ silently assumed $c > 0$. Counterexample: $a = 1 < b = 2$, $c = -1$ gives $ac = -1 > -2 = bc$.
- **§22:** Polished fix: *"Let $x$ and $y$ be arbitrary odd integers. By definition, there exist integers $m$ and $n$ such that $x = 2m + 1$ and $y = 2n + 1$. Then $xy = (2m + 1)(2n + 1) = 4mn + 2m + 2n + 1 = 2(2mn + m + n) + 1$. Since $2mn + m + n \in \mathbb{Z}$, $xy$ is odd."* (Fixes both circularity and reusing $k$ for $x$ and $y$!)
- **§23:** Loop Invariant $I$: $\text{res} \cdot \text{base}^{\text{exp}} = a^b$ and $\text{exp} \ge 0$. Initialization: $1 \cdot a^b = a^b$. Maintenance: if `exp` is even ($2q$), $\text{res}\cdot(\text{base}^2)^q = \text{res}\cdot\text{base}^{2q}$; if `exp` is odd ($2q+1$), $(\text{res}\cdot\text{base})\cdot(\text{base}^2)^q = \text{res}\cdot\text{base}^{2q+1}$. Termination: `exp` halves strictly to $0$. At exit (`exp == 0`), $\text{res} \cdot \text{base}^0 = \text{res} = a^b$.
- **§24:** Let $n \in \mathbb{Z}$ and assume $3 \mid n$, so $n = 3k$ for some $k \in \mathbb{Z}$. Then $n^2 = (3k)^2 = 9(k^2)$. Since $k^2 \in \mathbb{Z}$, $9 \mid n^2$. In Lean 4, the witness passed to `refine` is `k * k` (i.e., `refine ⟨k * k, ?_⟩`).
- **§25:** Conjecture: $3 \mid F_n \iff 4 \mid n$, and $5 \mid F_n \iff 5 \mid n$! (Verified in `code/verify_proofs.py` for $n = 0..40$; in fact, in general $F_m \mid F_n \iff m \mid n$ for $m \ge 3$!)
- **§26:** By applying the recurrence twice, $F_{n+3} = F_{n+2} + F_{n+1} = (F_{n+1} + F_n) + F_{n+1} = 2F_{n+1} + F_n$. Since $2F_{n+1}$ is always even, $F_{n+3} - F_n = 2F_{n+1}$ is divisible by $2$, so $F_{n+3} \equiv F_n \pmod 2$. Thus the mod-2 sequence repeats every $3$ steps forever: $(F_0, F_1, F_2) \equiv (0, 1, 1) \pmod 2$.
- **§27:** Base case ($n = 1$): $F_1^2 = 1 = 1 \cdot 1 = F_1 F_2$. Inductive step: assume $\sum_{i=1}^k F_i^2 = F_k F_{k+1}$. Adding $F_{k+1}^2$ gives $F_k F_{k+1} + F_{k+1}^2 = F_{k+1}(F_k + F_{k+1}) = F_{k+1} F_{k+2}$.
- **§28:** Float64 Binet first differs from exact $F_n$ at **$n = 71$** (returns `308061521170130` instead of `308061521170129`). By hand: $\varphi + \psi = \frac{1+\sqrt{5}+1-\sqrt{5}}{2} = 1$, and $\varphi \cdot \psi = \frac{1 - 5}{4} = -1$.
- **§29:** Let $d = \gcd(F_n, F_{n+2})$. Then $d \mid F_n$ and $d \mid F_{n+2}$, so $d$ divides $F_{n+2} - F_n = F_{n+1}$. Therefore $d$ is a common divisor of $F_n$ and $F_{n+1}$. By Theorem 4 (§29), $\gcd(F_n, F_{n+1}) = 1$, forcing $d = 1$.
- **§30:** (1) `34 -> 21 -> 13 -> 8 -> 5 -> 3 -> 2 -> 1 -> 0`: exactly **$7$ division steps** (matches $k - 1 = 8 - 1 = 7$), well within Lamé's bound $5 \times 2 = 10$. (2) Using $\varphi^2 = \varphi + 1$: $\varphi^3 = \varphi^2 + \varphi = 2\varphi + 1$; $\varphi^4 = 2\varphi^2 + \varphi = 3\varphi + 2$; $\varphi^5 = 3\varphi^2 + 2\varphi = 5\varphi + 3$.
- **§31:** Strengthen to exact equality $\sum_{i=1}^n \frac{1}{i(i+1)} = \frac{n}{n+1}$. Base case ($n = 1$): $1/2 = 1/2$. Inductive step: $\frac{k}{k+1} + \frac{1}{(k+1)(k+2)} = \frac{k(k+2) + 1}{(k+1)(k+2)} = \frac{(k+1)^2}{(k+1)(k+2)} = \frac{k+1}{k+2}$. Since $\frac{n}{n+1} < 1$, the strict inequality follows immediately!
- **§32:** (1) **Contrapositive (§8):** *"We prove the contrapositive: assume $a$ is even and $b$ is even. Then $a = 2m$ and $b = 2n$..."* (2) **Weak Induction (§13):** *"We proceed by mathematical induction on $n \ge 4$. Base case ($n = 4$): $2^4 = 16 < 24 = 4!$."* (3) **Countable Bijection / Listing (§19):** *"List all finite binary strings ordered first by length ($0, 1, 2, \dots$) and lexicographically within each length..."*
- **§33:** The step $\sqrt{x^2} = x$ is **false**! In fact $\sqrt{x^2} = |x|$ and $\sqrt{(-x)^2} = |-x| = |x|$, so taking square roots simply gives the true identity $|x| = |x|$, never $x = -x$.
- **§34:** Classic **too-weak induction hypothesis**! Strengthen the claim to the exact closed form $\sum_{i=1}^n \frac{1}{2^i} = 1 - \frac{1}{2^n}$. Base case ($n=1$): $1/2 = 1 - 1/2$. Step: $(1 - \frac{1}{2^k}) + \frac{1}{2^{k+1}} = 1 - \frac{1}{2^{k+1}}$, which is strictly less than $1$!
