# Martin Muskov

I study electrical engineering at UC Santa Cruz (B.S., expected 2029). Alongside
classes I work part time as founder and software engineer at Quarter and as CTO
at Achilles. I am looking for a software engineering internship for Summer 2027.

## What I build

I write systems software to learn how it fails: consensus, storage engines and
query engines. Each project below has tests that try to break it, and a README
that says what it does not do.

| Project | What it is |
|---|---|
| [**quorum**](https://github.com/martin-k-m/quorum) (Go) | A replicated key-value store built on Raft from the protocol up, with a deterministic network simulator and a linearizability checker. 3,000 operations under injected partitions, 0 violations found. |
| [**strata**](https://github.com/martin-k-m/strata) (Java) | An LSM-tree storage engine with a write-ahead log and atomic compaction. Crash recovery is tested by truncating the log at every byte offset. |
| [**drift**](https://github.com/martin-k-m/drift) (Rust) | Compares two CSV files by key instead of by line, so a re-sorted export is not a thousand changes. No dependencies. Checked against a second, naive diff on random tables. |
| [**quarry**](https://github.com/martin-k-m/quarry) (Python) | A SQL parser and executor over CSV files, standard library only. Checked against SQLite on random queries. |

## Work

- **[Quarter](https://quarterfi.com)** (founder and software engineer, part time,
  since October 2026). I started it and build it myself. It began as a data
  platform in Python and SQLite with a first open-source release, and I am
  building desktop apps for engineers around it, with AI coding agents.
- **[Achilles](https://achilleshq.ai)** (CTO, part time, since May 2026). A
  pre-product security tool that reports a flaw as proven only when a second,
  outside check confirms the exploit ran. Much of the code is written by Claude
  Code agents under my direction.
- **Converge Insurance** (software engineering intern, summer 2026). I co-built a
  BI underwriting dashboard and checked its figures against the actuaries'.

## Contact

[LinkedIn](https://www.linkedin.com/in/martin-muskov/) is the best way to reach
me. My code is here on [GitHub](https://github.com/martin-k-m).
