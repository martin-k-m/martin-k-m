# Martin Muskov

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="header/trace-dark.svg">
  <img alt="A simulated serial line sending the thirteen characters of MARTIN MUSKOV" src="header/trace-light.svg" width="100%">
</picture>

<sub>My UART transmitter, simulated, sending my name. Each byte is a low start bit, eight data bits lowest first and a high stop bit.</sub>

I study electrical engineering at UC Santa Cruz (B.S., expected June 2029). Alongside
classes I work part time as founder and software engineer at Quarter and as CTO
at Achilles. I am looking for software and hardware
engineering internships for summer 2027.

## What I build

Python is my main language. I write systems software to learn how it fails: consensus, storage engines and
query engines. Each project below has tests that try to break it, and a README
that says what it does not do.

| Project | What it is |
|---|---|
| [**quorum**](https://github.com/martin-k-m/quorum) (Go) | A replicated key-value store built on Raft from the protocol up, with a deterministic network simulator and a linearizability checker. Checked with 200 randomized fault runs: about 48,000 operations, 0 violations. Has a live dashboard in React, Go and Postgres. |
| [**quarry**](https://github.com/martin-k-m/quarry) (Python) | A SQL parser and executor over CSV files, standard library only. Filters, joins and grouping checked against SQLite on random queries. |
| [**strata**](https://github.com/martin-k-m/strata) (Java) | An LSM-tree storage engine with a write-ahead log. Compaction commits by an atomic manifest rename. Crash recovery is tested by cutting the log at all 3,003 lengths and flipping each of 2,501 bytes. |
| [**sift**](https://github.com/martin-k-m/sift) (Python) | Queries CSV and JSONL from the terminal, standard library only. Filtering streams row by row. Filtering and grouping checked against SQLite on random queries. |
| [**drift**](https://github.com/martin-k-m/drift) (Rust) | Compares two CSV files by key instead of by line, so a re-sorted export is not a thousand changes. No dependencies. Checked against a second, naive diff on random tables. |
| [**lincheck**](https://github.com/martin-k-m/lincheck) (Go) | quorum's linearizability checker, pointed at other systems: no violation in 7,200 operations against a 3-node etcd cluster with faults injected. |

### Hardware and embedded

All of this is simulation: none of it has run on a chip or board. The code is in private repositories for now,
so each name links to a page with the results and a figure.

| Project | What it is |
|---|---|
| [**canlite**](https://martin-k-m.github.io/projects/canlite/) (C) | CAN, ISO-TP, I2C and SPI libraries. A worst-case timing analysis for CAN messages held on 3.2 million simulated frames. |
| [**rtl-uart**](https://martin-k-m.github.io/projects/rtl-uart/) (Verilog) | A serial port and a FIFO between two clocks: 80,000 words crossed in order. |
| [**regforge**](https://martin-k-m.github.io/projects/regforge/) (SystemVerilog, Python) | One register map in; a register block (simple bus or APB), C header and testbench out. |
| [**packlab**](https://martin-k-m.github.io/projects/packlab/) (Python) | A battery pack and an automated test bench with mock instruments: all 8 injected faults caught. |
| [**tracelite**](https://martin-k-m.github.io/projects/tracelite/) (C++20) | Finds timing and protocol faults in CAN and I2C logs. |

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
