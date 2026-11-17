"""Reporting-completeness score on the audited catalogue."""
import json, statistics as st
from collections import Counter, defaultdict
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import numpy as np
c=json.load(open('data/catalogue.json')); by={m['ref']:m for m in c}; N=len(c)
P=json.load(open('data/sup_percode.json'))
qc={k:set(v) for k,v in json.load(open('data/qc_sup.json')).items()}; A={k:set(v) for k,v in json.load(open('data/access_sup.json')).items()}
anyq=qc['HUM']|qc['IAA']|qc['FILT']|qc['AUTO']|qc['GUID']
loc=A['REPO']|A['PROJ']; lic=A['LIC_STD']|A['LIC_REPO']
IND=[('Size reported','RQ1',lambda r:P[str(r)]['size']=='Quantity reported'),
     ('Construction reported','RQ2',lambda r:by[r]['constr']!='NR'),
     ('Annotation method reported','RQ2',lambda r:by[r]['annot']!='NR'),
     ('QC practice named','RQ2',lambda r:r in anyq),
     ('MSA named explicitly','RQ3',lambda r:by[r]['variety'] in('MSA','MSA+V','MSA+L')),
     ('Source named','RQ4',lambda r:P[str(r)]['spec']=='Named source'),
     ('Data location given','RQ5',lambda r:r in loc),
     ('Standard licence','RQ5',lambda r:r in lic),
     ('Split information given','RQ5',lambda r:by[r]['split_kind']!='none')]
score={r:sum(f(r) for _,_,f in IND) for r in by}
S={}
S['share']={n:round(100*sum(f(r) for r in by)/N,1) for n,_,f in IND}
sc=list(score.values()); S['mean']=round(st.mean(sc),2); S['median']=st.median(sc); S['dist']=dict(sorted(Counter(sc).items()))
S['all9']=sum(1 for v in sc if v==9); S['ge7']=sum(1 for v in sc if v>=7); S['le4']=sum(1 for v in sc if v<=4)
S['max']=max(sc); S['at_max']=[by[r]['name'] for r in by if score[r]==max(sc)]
RO=['PT','IT','TS','EB']; rr=defaultdict(list)
for r in by:
    for x in by[r]['role'].split('/'): rr[x].append(r)
S['mean_by_role']={x:round(st.mean(score[r] for r in rr[x]),2) for x in RO}
S['share_by_role']={x:{n:round(100*sum(f(r) for r in rr[x])/len(rr[x]),1) for n,_,f in IND} for x in RO}
RAW={x:{n:100*sum(f(r) for r in rr[x])/len(rr[x]) for n,_,f in IND} for x in RO}
per=lambda y:'2020-23' if y<=2023 else str(y)
pp=defaultdict(list)
for r in by: pp[per(int(by[r]['year']))].append(score[r])
S['median_by_period']={k:st.median(v) for k,v in sorted(pp.items())}; S['mean_by_period']={k:round(st.mean(v),2) for k,v in sorted(pp.items())}
S['missing_8']=[(by[r]['name'],[n for n,_,f in IND if not f(r)]) for r in by if score[r]==8]
json.dump(S,open('outputs/completeness_stats.json','w'),indent=1); print(json.dumps(S,indent=1))
# figure
INK,INK2,GRID="#0b0b0b","#52514e","#e4e3df"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":7.5,"axes.edgecolor":INK2,"xtick.color":INK2,"ytick.color":INK2,"axes.linewidth":0.6,"pdf.fonttype":42})
fig=plt.figure(figsize=(6.8,3.0)); gs=fig.add_gridspec(1,2,width_ratios=[1.55,1],wspace=0.32)
a=fig.add_subplot(gs[0])
M=np.array([[RAW[x][n] for x in RO] for n,_,_ in IND])
from matplotlib.colors import LinearSegmentedColormap
cm=LinearSegmentedColormap.from_list('b',['#eef4fd','#2a78d6','#123f7a'])
a.imshow(M,cmap=cm,vmin=0,vmax=100,aspect='auto')
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        a.text(j,i,f"{int(M[i,j]+0.5+1e-9)}%",ha='center',va='center',fontsize=6.6,color='white' if M[i,j]>55 else INK)
a.set_xticks(range(4)); a.set_xticklabels([f"{x}\n(n={len(rr[x])})" for x in RO],fontsize=6.8)
a.set_yticks(range(len(IND))); a.set_yticklabels([f"{n} [{q}] ({int(100*sum(f(r) for r in by)/N+0.5+1e-9)}%)" for n,q,f in IND],fontsize=6.6)
a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
a.set_title("(a) Papers meeting each indicator, by lifecycle role",loc='left',fontsize=8,color=INK,x=-0.75)
b=fig.add_subplot(gs[1]); xs=list(range(0,10)); ys=[S['dist'].get(x,0) for x in xs]
b.bar(xs,ys,color=["#2a78d6" if x<9 else "#eb6834" for x in xs],width=0.7)
for x,y in zip(xs,ys):
    if y: b.text(x,y+0.6,str(y),ha='center',fontsize=6.6,color=INK)
b.set_xticks(xs); b.set_xlabel("Indicators met (of 9)"); b.set_ylabel("Papers")
b.spines[['top','right']].set_visible(False); b.grid(axis='y',color=GRID,lw=0.6); b.set_axisbelow(True)
b.set_title("(b) Reporting-completeness score",loc='left',fontsize=8,color=INK)
fig.savefig('outputs/fig/rq5_completeness.pdf',bbox_inches='tight'); fig.savefig('outputs/fig/rq5_completeness.png',dpi=170,bbox_inches='tight')
