"""Build and compare a fixed recurrence across all four toolchains. Fail on parity mismatch."""
import argparse, json, platform, shutil, subprocess, sys, tempfile
from pathlib import Path
from bench import measure

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runs", type=int, default=15)
    p.add_argument("--allow-missing-rust", action="store_true")
    args = p.parse_args()
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        commands = {"Python": [sys.executable, str(root/"workload.py")]}
        versions = {"Python": platform.python_version()}
        specs = [
            ("Blood", "blood", ["blood","build","--release","-o",str(work/"blood")], ["blood","--version"]),
            ("Go", "go", ["go","build","-o",str(work/"go"), "workload.go"], ["go","version"]),
            ("Rust", "rustc", ["rustc","-O","workload.rs","-o",str(work/"rust")], ["rustc","--version"]),
        ]
        for name, exe, build, version in specs:
            if not shutil.which(exe):
                if name == "Rust" and args.allow_missing_rust:
                    continue
                raise RuntimeError("missing toolchain: "+exe)
            subprocess.run(build, cwd=root, check=True, timeout=180)
            commands[name] = [str(work/name.lower())]
            versions[name] = subprocess.check_output(version,text=True).strip()
        rows = {name: measure(cmd,args.runs) for name,cmd in commands.items()}
        if len({row["stdout_sha256"] for row in rows.values()}) != 1:
            raise RuntimeError("stdout parity failed")
        result = {
            "workload":"100000 modular integer recurrence iterations; cold subprocess wall time",
            "platform":platform.platform(),"machine":platform.machine(),"versions":versions,
            "results": {name: {"runs": row["runs"], "median_ms": row["median_ns"]/1e6,
                                   "samples_ns": row["samples_ns"],"stdout_sha256":row["stdout_sha256"]}
                        for name,row in rows.items()},
            "limitations":"Includes process launch and output; excludes compile time; results are machine-specific, not general language rankings.",
        }
        print(json.dumps(result,indent=2))
if __name__ == "__main__":
    main()
