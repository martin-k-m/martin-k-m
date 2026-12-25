# Martin Muskov

Software and hardware engineer. Electrical engineering at UC Santa Cruz (June 2029).
Looking for summer 2027 internships.

## Experience

- **[Quarter](https://quarterfi.com)**, founder and software engineer. Designing and building **six desktop apps in Rust** for engineers (pre-release), with Claude Code.
- **[Achilles](https://achilleshq.ai)**, software engineer, then CTO. Co-built the first product. Built with Claude Code the core of a security tool
  that counts a bug as proven **only after a second program re-runs the attack**.
- **Converge Insurance**, software engineer intern. Co-built an underwriting dashboard that is **still in use**.
- **Slugbotics**, rover electrical team. **Researched battery management system (BMS) options** for the 13S4P pack.

## Contact

[martinkmuskov@gmail.com](mailto:martinkmuskov@gmail.com) · [LinkedIn](https://www.linkedin.com/in/martin-muskov/) · [Website](https://martin-k-m.github.io)

## Projects

All built with Claude Code.

| Project | What it is |
|---|---|
| [**mkm-chip**](https://github.com/martin-k-m/mkm-chip) (Verilog, SystemVerilog) | A five-stage RISC-V core that passes **all 43 rv32ui tests** and matches Spike on 1,000 random programs, plus a serial port, a clock-crossing FIFO, a register generator and a CAN 2.0 protocol node. |
| [**mkm-can**](https://github.com/martin-k-m/mkm-can) (C, C++) | CAN, I2C and SPI libraries, an STM32F4 CAN driver, timing analysis and a bootloader for an emulated Cortex-M3: **0 bricked in 49,852 simulated power cuts** on a flash model. |
| [**mkm-raft**](https://github.com/martin-k-m/mkm-raft) (Go) | A key-value store on Raft, built from the protocol up, with a seeded fault simulator. |
| [**packlab**](https://github.com/martin-k-m/packlab) (Python) | A model of a 13S4P battery pack and its test bench: **8 injected faults caught in 50 of 50 simulated packs**. |
| [**mkm-detect**](https://github.com/martin-k-m/mkm-detect) (Python, PyTorch) | Fault detection study: a neural network **measured against a rule-based baseline** on held-out runs, split by seed. |
| [**strata**](https://github.com/martin-k-m/strata) (Java) | A storage engine. Crash recovery tested by **cutting its log at every byte offset**. |
| [**drift**](https://github.com/martin-k-m/drift) (Rust) | Compares tables by key, **published on crates.io**. |

## Open source

- [Opened an AI-assisted pull request to PyTorch TorchRL](https://github.com/pytorch/rl/pull/4933) that stops a replay sampler padding every trajectory to the longest one. Open.
- [Opened a pull request to Meta's LibCST](https://github.com/Instagram/LibCST/pull/1519) fixing a crash when pickling two matcher types, with a test. Open.
- Reported a [watcher leak in etcd](https://github.com/etcd-io/etcd/issues/22294) with a regression test that a project member confirmed fails without the fix.
