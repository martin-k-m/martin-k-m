# Martin Muskov

Software and hardware engineer. Electrical engineering at UC Santa Cruz (June 2029).
Looking for summer 2027 internships.

## Experience

- **[Quarter](https://quarterfi.com)**, founder and software engineer. **Six desktop apps in Rust** for engineers (pre-release).
- **[Achilles](https://achilleshq.ai)**, software engineer, then CTO. Co-built the first product; then built a security tool
  that counts a bug as proven **only after a second program re-runs the attack**.
- **Converge Insurance**, software engineer intern. Co-built an underwriting dashboard that is **still in use**.
- **Slugbotics**, rover electrical team. **Researched battery management system (BMS) options** for the 13S4P pack.

## Contact

[martinkmuskov@gmail.com](mailto:martinkmuskov@gmail.com) · [LinkedIn](https://www.linkedin.com/in/martin-muskov/) · [Website](https://martin-k-m.github.io)

## Projects

| Project | What it is |
|---|---|
| [**mkm-chip**](https://github.com/martin-k-m/mkm-chip) (Verilog, SystemVerilog) | A serial port, a clock-crossing FIFO and a register generator. **80,000 words crossed in order** in the testbench. |
| [**mkm-can**](https://github.com/martin-k-m/mkm-can) (C, C++) | CAN, I2C and SPI libraries, timing analysis and a log checker. **No bound exceeded in 3.2 million simulated frames.** |
| [**mkm-raft**](https://github.com/martin-k-m/mkm-raft) (Go) | A key-value store on Raft. **0 violations in 200 randomized fault runs**, about 48,000 operations. |
| [**mkm-detect**](https://github.com/martin-k-m/mkm-detect) (Python, PyTorch) | Fault detection study: a neural network **measured against a rule-based baseline** on held-out runs, split by seed. |
| [**strata**](https://github.com/martin-k-m/strata) (Java) | A storage engine. Crash recovery tested by **cutting its log at all 3,003 lengths**. |
| [**drift**](https://github.com/martin-k-m/drift) (Rust) | Compares tables by key, **published on crates.io**. |

## Open source

- [Opened a pull request to PyTorch TorchRL](https://github.com/pytorch/rl/pull/4933) that cuts a replay sampler's sample call **from 503 ms to 129 ms** by no longer padding every trajectory to the longest one.
- [Opened a pull request to Meta's LibCST](https://github.com/Instagram/LibCST/pull/1519) fixing a crash when pickling two matcher types, with a test.
- Reported two bugs in etcd's watch code: [a watcher that is never removed](https://github.com/etcd-io/etcd/issues/22294) and [a possible panic on Windows](https://github.com/etcd-io/etcd/issues/22296).
