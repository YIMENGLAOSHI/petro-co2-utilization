# -*- coding: utf-8 -*-
"""CO2+绿氢→甲醇 可复算脚手架。纯 stdlib,固定种子;报 p10/p50/p90(防 SID-F8)。参数占位非一手。"""
import json,random,statistics,os
def load():
    p=os.path.join(os.path.dirname(__file__),'..','data','params.example.json')
    return json.load(open(p,encoding='utf-8'))
def rng_range(rng,d,key):
    v=d[key]; return rng.uniform(v['min'],v['max']) if isinstance(v,dict) else v
def pct(xs,q):
    xs=sorted(xs); return xs[min(len(xs)-1,int(q*len(xs)))]
def SAMPLE(rng,d):
    elec=rng_range(rng,d,"elec_price"); h2e=rng_range(rng,d,"h2_kwh_per_kg")
    capex=rng_range(rng,d,"capex_eur_per_tpa"); co2=rng_range(rng,d,"co2_cost")
    h2_kwh=h2e*d["meoh_h2_kg_per_kg"]+d["meoh_elec_extra_kwh"]
    elec_cost=h2_kwh*elec/1000.0
    fixed=capex*d["opex_frac"]/8000.0
    co2c=d["co2_per_kg"]*co2/1000.0
    return elec_cost+fixed+co2c

def VERDICT(o,d):
    return "占位参数下甲醇 LCOx p50=%.2f EUR/kg，为化石甲醇(%.2f)的约 %.1f×；参数偏乐观,真实PtX区间更高 —— 演示脚手架,非事实"%(o["p50"],d["baseline_fossil_meoh"],o["p50"]/d["baseline_fossil_meoh"])

def main():
    d=load(); rng=random.Random(d['seed'])
    xs=[SAMPLE(rng,d) for _ in range(d['n_monte'])]
    out={'p10':round(pct(xs,.10),3),'p50':round(pct(xs,.50),3),'p90':round(pct(xs,.90),3),'mean':round(statistics.mean(xs),3),'unit':d['unit'],'seed':d['seed'],'n_monte':d['n_monte']}
    out['verdict']=VERDICT(out,d)
    print(json.dumps(out,ensure_ascii=False,indent=2)); return out
if __name__=='__main__':
    main()
