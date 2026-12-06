import argparse
import math
import statistics
def p95(values: list[float]) -> float:
    if not values or any(v<0 or not math.isfinite(v) for v in values): raise ValueError("Valid non-negative samples required")
    ordered=sorted(values)
    return ordered[math.ceil(.95*len(ordered))-1]
def evaluate(values: list[float], target: float):
    if target<=0: raise ValueError("Target must be positive")
    observed=p95(values)
    return {"p95_ms":observed,"target_ms":target,"excess_ms":max(0,observed-target),"breach":observed>target}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("samples",nargs="+",type=float)
    p.add_argument("--target",type=float,default=250)
    a=p.parse_args()
    print(evaluate(a.samples,a.target))
if __name__=="__main__": main()
