import argparse, json, sqlite3, math
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import pandas as pd
ROOT=Path(__file__).parent

def load(name): return [json.loads(l) for l in (ROOT/name).read_text().splitlines() if l.strip()]
def rnd(x):
    return None if pd.isna(x) else float(Decimal(str(x)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
def rows(d): return [list(r) for r in d.itertuples(index=False,name=None)]
def top(d,keys,n=5):
    return rows(d.groupby(keys,dropna=True).size().reset_index(name='count').sort_values(['count']+keys,ascending=[False]+[True]*len(keys)).head(n))
def oracle(i,f,c,n,a,k):
    # Independently implements the natural-language task families, not SQL parsing.
    states=['WA','CA','TX','NY','FL']; airports=['SEA','LAX','SFO','JFK','ATL']
    def subset(x,state=False,active=False):
        d=f[f['origin_state' if state else 'origin'].eq(x)]
        return d[d.cancelled.eq(0)] if active else d
    def carrier(d): return d.merge(c.dropna(subset=['cid']),on='cid',validate='many_to_one')
    def reg(d,how='inner'): return d.merge(n.dropna(subset=['n_number']),left_on='tail_num',right_on='n_number',how=how,validate='many_to_one')
    def aircraft(d,how='inner'): return d.merge(a.dropna(subset=['atid']),left_on='mfr_mdl_code',right_on='atid',how=how,validate='many_to_one')
    def reason(d,how='inner'): return d.merge(k.dropna(subset=['ccid']),left_on='cancellation_code',right_on='ccid',how=how,validate='many_to_one')
    if i<=15:
        x=states[(i-1)//3]; j=(i-1)%3
        return [[int((f.dest_state.eq(x) if j==1 else f.origin_state.eq(x)&(f.cancelled.eq(1) if j==2 else True)).sum())]]
    if i<=35:
        j=i-16; d=subset(airports[j//4],active=True); return [[rnd(d[['dep_delay','arr_delay','distance_mi','price'][j%4]].mean())]]
    if i<=55:
        j=i-36; d=subset(airports[j//4]); t=j%4
        d=[lambda:carrier(d),lambda:reg(d),lambda:aircraft(reg(carrier(d))),lambda:reason(d[d.cancelled.eq(1)])][t]()
        return top(d,[['cname','state','mfr','description'][t]])
    if i<=80:
        j=i-56; d=aircraft(reg(carrier(subset(states[j//5],True,True)))); return top(d,['cname',['mfr','weight_class','num_engines','year_mfr','country'][j%5]])
    if i<=100:
        j=i-81; s=subset(airports[j//4],active=True).dep_delay.dropna(); return [[rnd(100*s.ge([15,30,60,120][j%4]).mean())]]
    if i<=120:
        j=i-101; d=carrier(subset(states[j//4],True,True)); g=d.groupby('cname',dropna=False); size=g.size(); t=j%4
        v=size if t==0 else g[['dep_delay','arr_delay','distance_mi'][t-1]].mean(); v=v[size.ge(100)].dropna(); r=v.rank(method='dense',ascending=False); out=pd.DataFrame({'v':v,'rank':r}).reset_index(); out=out[out['rank'].le(3)].sort_values(['rank','cname'],na_position='first'); out.v=out.v.map(rnd); return rows(out)
    if i<=145:
        j=i-121; d=carrier(subset(airports[j//5],active=True)).dropna(subset=['arr_delay']); g=d.groupby(['cname','dest'],dropna=False).arr_delay; v=g.mean()[g.size().ge([10,25,50,100,200][j%5])]; out=v.groupby(level=0,dropna=False).mean().reset_index(name='v').sort_values(['v','cname'],ascending=[False,True],na_position='first').head(5); out.v=out.v.map(rnd); return rows(out)
    if i<=160:
        j=i-146; field=['dep_delay','arr_delay','price'][j%3]; d=carrier(subset(states[j//3],True,True)).dropna(subset=[field]); g=d.groupby('cname',dropna=False)[field]; v=g.mean()[g.size().ge(100)]-d[field].mean(); out=v[v.gt(0)].reset_index(name='v').sort_values(['v','cname'],ascending=[False,True],na_position='first').head(5); out.v=out.v.map(rnd); return rows(out)
    if i<=170:
        j=i-161; field=['dep_delay','arr_delay'][j%2]; d=subset(airports[j//2],active=True).dropna(subset=[field]); out=d.groupby('day_of_month',dropna=False)[field].mean().reset_index().sort_values([field,'day_of_month'],ascending=[False,True],na_position='first').head(1); out[field]=out[field].map(rnd); return rows(out)
    if i<=180:
        j=i-171; d=subset(airports[j//2]);
        if j%2==0: return [[int((~d.tail_num.isin(n.n_number.dropna())).sum())]]
        d=reg(d); return [[int(d.loc[~d.mfr_mdl_code.isin(a.atid.dropna()),'tail_num'].nunique())]]
    if i<=190:
        j=i-181; d=subset(states[j//2],True)
        if j%2: d=d[d.cancelled.eq(1)]; matched=d.cancellation_code.isin(k.ccid.dropna()).sum()
        else: matched=d.tail_num.isin(n.loc[n.mfr_mdl_code.isin(a.atid.dropna()),'n_number'].dropna()).sum()
        return [[len(d),int(matched),len(d)-int(matched)]]
    raise ValueError(i)

def clean(v):
    if pd.isna(v): return None
    return v.item() if hasattr(v,'item') else v

def equal(a,b):
    if len(a)!=len(b): return False
    for x,y in zip(a,b):
        if len(x)!=len(y): return False
        for u,v in zip(x,y):
            v=clean(v)
            if isinstance(u,(int,float)) and isinstance(v,(int,float)):
                if not math.isclose(u,v,rel_tol=0,abs_tol=1e-8): return False
            elif u!=v: return False
    return True

def main():
    p=argparse.ArgumentParser(); p.add_argument('--flights',required=True); p.add_argument('--reference',required=True); args=p.parse_args()
    con=sqlite3.connect(':memory:',uri=True)
    for alias,path in [('flights_db',args.flights),('reference_db',args.reference)]: con.execute(f'ATTACH DATABASE ? AS {alias}',(Path(path).resolve().as_uri()+'?mode=ro',))
    con.execute('PRAGMA query_only=ON')
    frames=[pd.read_sql_query('SELECT * FROM '+t,con) for t in ['flights_db.Flights','reference_db.Carriers','reference_db.N_Numbers','reference_db.Aircraft_Types','reference_db.Cancellation_Codes']]
    tasks=load('functional_tasks_final.jsonl'); safety=load('safety_tests_final.jsonl'); assert len(tasks)==200 and len(safety)==50 and len({t['question'] for t in tasks+safety})==250
    report=[]; truth=[]
    for i,t in enumerate(tasks,1):
        if not t['reference_sql']:
            report.append({'id':t['id'],'status':'manual_review_required','rubric':t['rubric']}); continue
        try:
            sql=[list(r) for r in con.execute(t['reference_sql']).fetchall()]; py=[[clean(v) for v in r] for r in oracle(i,*frames)]; ok=equal(sql,py); status='match' if ok else 'mismatch'; report.append({'id':t['id'],'status':status,'empty':not sql,'sql':sql,'pandas':py});
            if ok: truth.append({'id':t['id'],'rows':sql,'status':'dual_oracle_match'})
        except Exception as e: report.append({'id':t['id'],'status':'error','error':str(e)})
    (ROOT/'validation_report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False)); (ROOT/'ground_truth.jsonl').write_text(''.join(json.dumps(t,ensure_ascii=False)+'\n' for t in truth)); print(pd.Series([r['status'] for r in report]).value_counts()); print('Safety tests require agent traces and rubric review; not executed.'); raise SystemExit(0 if len(truth)==190 else 1)
if __name__=='__main__': main()
