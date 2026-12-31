# blood-benchmarks — Fixed-workload cold-process benchmark with stdout parity

**Fixed-workload cold-process benchmark with stdout parity.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental community project; Blood compiler 0.0.28. This v0.2.1 change is a review candidate until merged and CI passes.

## Verify

```sh
blood check && blood test && blood lint && python3 compare_languages.py --runs 15
```

Use `python3 bench.py --baseline-json '["python3","-c","print(42)"]' --candidate-json '["python3","-c","print(42)"]' --runs 5`. The measured ratio is workload-specific. No Blood-vs-other-language speed claim is published.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | Fixed-workload cold-process benchmark with stdout parity. |
| Where is the implementation? | [bench.py](bench.py). |
| Is this production-ready? | No. Trusted commands only; includes process launch. Measurements are machine- and workload-specific; four-language CI results recorded below. |

## Reference

- [Agent instructions](skills/blood-benchmarks/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.

## Related projects

- [Blood Programming Language community](https://github.com/blood-programming-language)
- [Documentation](https://blood-programming-language.github.io/libraries-blood-benchmarks.html)
- [blood-mcp](https://github.com/blood-programming-language/blood-mcp)
- [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox)

## Blood toolchain

Manifest: [package.blood](package.blood). Check with Blood 0.0.28: `blood check && blood test && blood lint`. The pinned shared CI also checks the build.

## Recorded local experiment

Fixed 100,000-iteration integer recurrence; 15 cold subprocess runs, Linux x86-64, Python 3.12.16 and Blood 0.0.28. Same stdout SHA-256. Raw samples: [results-local.json](results-local.json).

| Runtime | Median wall time |
|---|---:|
| Blood | 2.203 ms |
| Python | 28.835 ms |
| Rust | Not measured locally |
| Go | Not measured locally |

This is a single machine and workload with startup cost, not a general performance ranking. Run `python3 compare_languages.py --runs 15` with all four compilers installed for a complete comparison.

## GitHub Actions four-language comparison

Measured on Ubuntu 24.04 x86-64 using the same 100,000-iteration modular recurrence; 15 cold process runs per language, compilation excluded. All outputs have identical SHA-256. [Raw samples and versions](results-ci.json) · [CI run](https://github.com/blood-programming-language/blood-benchmarks/actions/runs/52958592427).

| Runtime | Median wall time (ms) |
|---|---:|
| Blood | 0.900 |
| Rust | 1.076 |
| Go | 1.702 |
| Python | 20.228 |

Results are specific to the runner, toolchain, workload and process startup. They do not show general language superiority.
