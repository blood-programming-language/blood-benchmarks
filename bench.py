"""Compare trusted command runtimes only when observable stdout matches."""
import argparse,hashlib,json,platform,statistics,subprocess,time
def measure(argv,runs=5,timeout=30):
    if not 1<=runs<=50 or not argv:raise ValueError("bad benchmark arguments")
    times=[]; hashes=[]
    for _ in range(runs):
        t=time.perf_counter_ns();p=subprocess.run(argv,capture_output=True,timeout=timeout,check=True);times.append(time.perf_counter_ns()-t)
        if len(p.stdout)>1_000_000:raise ValueError("output too large")
        hashes.append(hashlib.sha256(p.stdout).hexdigest())
    if len(set(hashes))!=1:raise ValueError("non-deterministic stdout")
    return {"argv":argv,"runs":runs,"samples_ns":times,"median_ns":statistics.median(times),"stdout_sha256":hashes[0]}
def compare(a,b,runs=5):
    x,y=measure(a,runs),measure(b,runs)
    if x["stdout_sha256"]!=y["stdout_sha256"]:raise ValueError("stdout parity failed; speed ratio would be misleading")
    return {"machine":platform.machine(),"platform":platform.platform(),"python":platform.python_version(),"workload":"cold process wall time, includes startup","baseline":x,"candidate":y,"baseline_over_candidate":x["median_ns"]/y["median_ns"]}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--baseline-json",required=True);p.add_argument("--candidate-json",required=True);p.add_argument("--runs",type=int,default=5);a=p.parse_args()
    print(json.dumps(compare(json.loads(a.baseline_json),json.loads(a.candidate_json),a.runs),indent=2))
if __name__=="__main__":main()
