# -*- coding: utf-8 -*-
"""独立复算：确定性 Halton 低差异序列(区别于原伪随机蒙特卡洛)，同一模型方程。
若 p50 与原实现容差内一致→支持 numerically_reproduced；否则如实报告偏差。"""
import json,os
def _halton(i,base):
    f=1.0;r=0.0
    while i>0:
        f/=base;r+=f*(i%base);i//=base
    return r
def _pts(n,dims,bases=(2,3,5,7,11,13)):
    return [[_halton(i,bases[d]) for d in range(dims)] for i in range(1,n+1)]
def _pct(xs,q):
    xs=sorted(xs);return xs[min(len(xs)-1,int(q*len(xs)))]

def _f(d,u):
    elec,h2e,capex,co2=u
    h2kwh=h2e*d["meoh_h2_kg_per_kg"]+d["meoh_elec_extra_kwh"]
    return h2kwh*elec/1000.0+capex*d["opex_frac"]/8000.0+d["co2_per_kg"]*co2/1000.0

def load():
    p=os.path.join(os.path.dirname(__file__),"..","data","params.example.json")
    return json.load(open(p,encoding="utf-8"))
def main():
    d=load(); N=20000
    rngs=[
    ("elec_price",d["elec_price"]["min"],d["elec_price"]["max"]),\n    ("h2_kwh_per_kg",d["h2_kwh_per_kg"]["min"],d["h2_kwh_per_kg"]["max"]),\n    ("capex_eur_per_tpa",d["capex_eur_per_tpa"]["min"],d["capex_eur_per_tpa"]["max"]),\n    ("co2_cost",d["co2_cost"]["min"],d["co2_cost"]["max"]),\n    ]
    xs=[_f(d,[lo+(hi-lo)*pt[i] for i,(lo,hi) in enumerate(rngs)]) for pt in _pts(N,len(rngs))]
    out={"method":"halton","p10":round(_pct(xs,.10),3),"p50":round(_pct(xs,.50),3),"p90":round(_pct(xs,.90),3),"N":N}
    print(json.dumps(out,ensure_ascii=False,indent=2));return out
if __name__=="__main__":
    main()
