"""Difficulty of AI tests on the Epoch Capabilities Index scale: writes data/benchmarks.csv.
python3 scripts/build.py          rebuild from archive/
python3 scripts/build.py --fetch  download first"""
import sys
from common import *
URLS={"edi_scores.csv":"https://epoch.ai/data/edi_scores.csv","eci_scores.csv":"https://epoch.ai/data/eci_scores.csv","processed_data_for_eci.csv":"https://epoch.ai/data/processed_data_for_eci.csv"}
if "--fetch" in sys.argv: fetch(URLS)
src=read("edi_scores.csv",["benchmark_name","benchmark_release_date","edi","estimated_slope_scaled"])
models=read("eci_scores.csv",["Model","date","eci"])
assert len(src)>=55 and len({r["benchmark_name"] for r in src})==len(src)
results={}
for r in read("processed_data_for_eci.csv",["benchmark","Model","date","performance"]):
    results.setdefault(r["benchmark"],[]).append((-float(r["performance"]),r["date"],r["Model"]))
assert not {r["benchmark_name"] for r in src}-set(results),"a test has no results"
models=sorted(((iso(m["date"]),-float(m["eci"]),m["Model"]) for m in models))
rows=[]
for r in src:
    d=float(r["edi"]); s=float(r["estimated_slope_scaled"]); assert s>0
    first=next(((dt,m) for dt,e,m in models if -e>=d),("",""))
    rows.append({"benchmark":r["benchmark_name"],"release_date":iso(r["benchmark_release_date"]),"difficulty":f"{d:.2f}","slope":f"{s:.4f}","first_model_at_level":first[1],"first_model_date":first[0],"best_mark_percent":f"{-100*min(results[r['benchmark_name']])[0]:.1f}","best_mark_model":min(results[r["benchmark_name"]])[2]})
rows.sort(key=lambda r:(float(r["difficulty"]),r["benchmark"]))
write("benchmarks.csv",list(rows[0]),rows)
