# blood-benchmarks — Reproducible cold-process benchmark with stdout parity

**Reproducible cold-process benchmark with stdout parity.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental local v0.2.0 upgrade candidate. Blood-native code targets compiler 0.0.28. GitHub publication and remote CI are separate gates.

## Verify

```sh
python3 -m unittest discover -v
```

Use `python3 bench.py --baseline-json '["python3","-c","print(42)"]' --candidate-json '["python3","-c","print(42)"]' --runs 5`. The measured ratio is workload-specific. No Blood-vs-other-language speed claim is published.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | Reproducible cold-process benchmark with stdout parity. |
| Where is the implementation? | [bench.py](bench.py). |
| Is this production-ready? | No. Trusted commands only; timings include startup, not a comparative language result. |

## Reference

- [Agent instructions](skills/blood-benchmarks/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.
