# Martin Muskov

I study electrical engineering at UC Santa Cruz (B.S., expected 2029). Alongside
classes I work part time as founder and software engineer at Quarter and as CTO
at Achilles. I am looking for a software engineering internship for Summer 2027.

## What I build

Python is my main language. I write systems software to learn how it fails: consensus, storage engines and
query engines. Each project below has tests that try to break it, and a README
that says what it does not do.

| Project | What it is |
|---|---|
| [**quorum**](https://github.com/martin-k-m/quorum) (Go) | A replicated key-value store built on Raft from the protocol up, with a deterministic network simulator and a linearizability checker. Checked with 200 randomized fault runs: about 48,000 operations, 0 violations. Has a live dashboard in React, Go and Postgres. |
| [**strata**](https://github.com/martin-k-m/strata) (Java) | An LSM-tree storage engine with a write-ahead log. Compaction commits by an atomic manifest rename. Crash recovery is tested by cutting the log at all 3,003 lengths and flipping each of 2,501 bytes. |
| [**drift**](https://github.com/martin-k-m/drift) (Rust) | Compares two CSV files by key instead of by line, so a re-sorted export is not a thousand changes. No dependencies. Checked against a second, naive diff on random tables. |
| [**quarry**](https://github.com/martin-k-m/quarry) (Python) | A SQL parser and executor over CSV files, standard library only. Checked against SQLite on random queries. |

Newer work, still private: CAN and I2C libraries in C and C++, a UART and a
register generator in Verilog and SystemVerilog, all tested in simulation.

## Open source

- [LibCST #1519](https://github.com/Instagram/LibCST/pull/1519) (Meta): fixes a
  `RecursionError` when pickling two matcher types, with a test. Awaiting review.

## Work

- **[Quarter](https://quarterfi.com)** (founder and software engineer, part time,
  since October 2026). I started it, and I design and build it. I also built a data tool in Python and SQLite, and I am
  now building pre-release desktop apps for engineers.
- **[Achilles](https://achilleshq.ai)** (CTO, part time, since May 2026). I
  built the core of a pre-release security tool. It counts a bug as proven only after a second program re-runs the attack
  and confirms it.
- **Converge Insurance** (software engineering intern, summer 2026). I co-built a
  BI underwriting dashboard and checked its figures against the actuaries'.

## Contact

[LinkedIn](https://www.linkedin.com/in/martin-muskov/) is the best way to reach
me. My code is here on [GitHub](https://github.com/martin-k-m).
