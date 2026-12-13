"""Reporting-completeness score (nine indicators) on the recoded catalogue.
Run from the repository root:  python3 scripts/completeness.py
Writes completeness_stats.json and fig/rq5_completeness.(pdf|png).
The counting unit is the RECORD. Nothing is tied to a record count.

DEFINITIONS (the indicator functions live in msa_common.indicators)
 1 Size reported              size_rec.reported == 'yes' AND size_rec.arabic_figure_stated
                              is not False (any stated size; for multilingual or bilingual
                              resources a stated Arabic figure). Alternatives also output:
                              'reported only' (size_rec.reported == 'yes') and
                              'printed total' (size_rec.printed_total is True).
 2 Construction reported      constr != 'NR'
 3 Annotation method reported annot != 'NR'. NOT APPLICABLE when annot == 'None'
                              (unannotated corpus): the record is taken out of the
                              denominator of this indicator and of its own score.
 4 QC practice named          ref in HUM | IAA | other reliability statistic | FILT | AUTO | GUID
 5 MSA named explicitly       var3.q1 in ('yes', 'partly')
 6 Source named               sup_percode spec == 'Named source'
 7 Data location given        acc3.location_identified == 'yes'
 8 Standard licence           ref in LIC_STD | LIC_REPO
 9 Split information given    split_kind != 'none'

Indicator share   = records meeting the indicator / records to which it applies; the
                    denominator is stated for every indicator ('share_detail').
Score             = indicators met out of those applicable to the record: integer met,
                    integer applicable, and the percentage 100 * met / applicable.
Complete record   = meets all applicable indicators ('all9' keeps its name; the number of
                    these with nine applicable indicators is given).
Periods           = 2020-2023, 2024, 2025, 2026.
"""
import json, statistics as st, sys, os
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import numpy as np
c=json.load(open("data/catalogue.json")); by={m['ref']:m for m in c}; N=len(c)
P=json.load(open("data/sup_percode.json"))
qc=K.qc_sets(json.load(open("data/qc_sup.json")),c); A=K.access_sets(json.load(open("data/access_sup.json")),c)
IND=K.indicators(by,P,qc,A); NI=len(IND)
RO=K.role_list(c); rr=defaultdict(list)
for r in by:
    for x in K.roles(by[r]): rr[x].append(r)
r1=lambda x,d=1: round(x,d)+0.0      # +0.0 turns -0.0 into 0.0
# ---- per-record scores
met={r:K.score(IND,r)[0] for r in by}; app={r:K.score(IND,r)[1] for r in by}
pctr={r:100*met[r]/app[r] for r in by}
S={'n_records':N,'unit':'records','n_indicators':NI}
S['definitions']={n:d for n,_,_,_,d in IND}
# ---- indicator shares over eligible denominators
def detail(ind,refs):
    out={}
    for n,_,f,a,_ in ind:
        el=[r for r in refs if a(r)]; k=sum(1 for r in el if f(r))
        out[n]={'met':k,'eligible':len(el),'not_applicable':len(refs)-len(el),'share':K.pct(k,len(el)),
                'share_of_all_records':K.pct(k,len(refs))}
    return out
S['share_detail']=detail(IND,list(by))
S['share']={n:v['share'] for n,v in S['share_detail'].items()}
# size indicator: the rule used and the two alternatives
S['size_indicator']={'used: reported and Arabic figure stated where needed':sum(1 for m in c if K.size_reported_new(m)),
                     'alternative: reported only':sum(1 for m in c if K.size_reported_only(m)),
                     'alternative: printed total':sum(1 for m in c if K.size_printed_total(m)),
                     'n':N,
                     'not met under the rule used':[{'ref':m['ref'],'name':m['name']} for m in c if not K.size_reported_new(m)],
                     'met with size_rec.value null':[{'ref':m['ref'],'name':m['name']} for m in c if K.size_reported_new(m) and m['size_rec']['value'] is None]}
S['annotation_not_applicable']={'n':sum(1 for r in by if app[r]<NI),'by_role':{x:sum(1 for r in rr[x] if app[r]<NI) for x in RO},
                                'refs':sorted(r for r in by if app[r]<NI)}
# ---- score
sc=list(met.values()); pc=list(pctr.values())
S['mean']=r1(st.mean(sc),2); S['median']=st.median(sc); S['dist']=dict(sorted(Counter(sc).items()))
S['mean_applicable']=r1(st.mean(app.values()),2)
S['mean_pct']=r1(st.mean(pc),1); S['median_pct']=r1(st.median(pc),1)
S['dist_met_of_applicable']={f"{m_}/{a_}":n for (a_,m_),n in sorted(Counter((app[r],met[r]) for r in by).items())}
S['dist_missing']=dict(sorted(Counter(app[r]-met[r] for r in by).items()))
assert sum(S['dist'].values())==N and sum(S['dist_met_of_applicable'].values())==N and sum(S['dist_missing'].values())==N
full=[r for r in by if met[r]==app[r]]
S['all9']=len(full)                                   # now: meets all applicable indicators
S['all_applicable']=len(full)
S['all_applicable_with_nine']=sum(1 for r in full if app[r]==NI)
S['all_applicable_list']=[{'ref':r,'name':by[r]['name'],'met':met[r],'applicable':app[r]} for r in sorted(full,key=lambda r:by[r]['name'].lower())]
S['ge7']=sum(1 for v in sc if v>=7); S['le4']=sum(1 for v in sc if v<=4)
S['max']=max(sc); S['at_max']=[by[r]['name'] for r in by if met[r]==max(sc)]
S['mean_by_role']={x:r1(st.mean(met[r] for r in rr[x]),2) for x in RO if rr[x]}
S['mean_pct_by_role']={x:r1(st.mean(pctr[r] for r in rr[x]),1) for x in RO if rr[x]}
S['median_pct_by_role']={x:r1(st.median(pctr[r] for r in rr[x]),1) for x in RO if rr[x]}
def role_shares(ind):
    return {x:{n:K.pct(sum(1 for r in rr[x] if a(r) and f(r)),sum(1 for r in rr[x] if a(r))) for n,_,f,a,_ in ind} for x in RO if rr[x]}
S['share_by_role']=role_shares(IND)
S['share_by_role_detail']={x:detail(IND,rr[x]) for x in RO if rr[x]}
RAW={x:{n:(100*sum(1 for r in rr[x] if a(r) and f(r))/sum(1 for r in rr[x] if a(r)) if any(a(r) for r in rr[x]) else float('nan')) for n,_,f,a,_ in IND} for x in RO}
per=lambda y:'2020-23' if K.period(y)=='2020-2023' else K.period(y)      # label of the first bin
pp=defaultdict(list); ppo=defaultdict(list); ppp=defaultdict(list)
for r in by:
    k=per(by[r]['year']); pp[k].append(met[r]); ppp[k].append(pctr[r])
PK=[per(p[:4]) for p in K.PERIODS]
S['median_by_period']={k:st.median(pp[k]) for k in PK if pp[k]}; S['mean_by_period']={k:r1(st.mean(pp[k]),2) for k in PK if pp[k]}
S['mean_pct_by_period']={p:r1(st.mean(ppp[per(p[:4])]),1) for p in K.PERIODS if ppp[per(p[:4])]}
S['median_pct_by_period']={p:r1(st.median(ppp[per(p[:4])]),1) for p in K.PERIODS if ppp[per(p[:4])]}
S['n_by_period']={p:len(ppp[per(p[:4])]) for p in K.PERIODS}
assert sum(S['n_by_period'].values())==N
S['missing_8']=[(by[r]['name'],[n for n,_,f,a,_ in IND if a(r) and not f(r)]) for r in by if app[r]-met[r]==1]   # one applicable indicator missing
# ---- effect of the not-applicable rule on the role comparison
# variants score every record out of nine: 'None' given the annotation point, or not given it
ann=[n for n,_,_,_,_ in IND].index('Annotation method reported')
def variant(r,none_gets_point):
    v=sum(1 for i,(n,_,f,a,_) in enumerate(IND) if i!=ann and f(r))
    if by[r]['annot']=='None': return v+(1 if none_gets_point else 0)
    return v+(1 if IND[ann][2](r) else 0)
rc={}
for x in RO:
    if not rr[x]: continue
    g=rr[x]
    rc[x]={'n':len(g),'annotation_not_applicable':sum(1 for r in g if app[r]<NI),
           
           'new_definitions_none_gets_point_mean_pct':r1(100*st.mean(variant(r,True) for r in g)/NI,1),
           'new_definitions_none_gets_no_point_mean_pct':r1(100*st.mean(variant(r,False) for r in g)/NI,1),
           'new_rule_mean_met':r1(st.mean(met[r] for r in g),2),'new_rule_mean_applicable':r1(st.mean(app[r] for r in g),2),
           'new_rule_mean_pct':r1(st.mean(pctr[r] for r in g),1)}
    # differences are taken on the unrounded means
    rc[x]['effect_of_not_applicable_rule_pct_points']=r1(st.mean(pctr[r] for r in g)-100*st.mean(variant(r,True) for r in g)/NI,1)
S['role_comparison']=rc
S['role_ranking_new_rule']=sorted(rc,key=lambda x:-rc[x]['new_rule_mean_pct'])
_n=[st.mean(pctr[r] for r in rr[x]) for x in rc]; _i=[100*st.mean(variant(r,True) for r in rr[x])/NI for x in rc]
S['role_gap_max_minus_min_pct_points']={'new_definitions_none_gets_point':r1(max(_i)-min(_i),1),'new_rule':r1(max(_n)-min(_n),1)}
json.dump(S,open('outputs/completeness_stats.json','w'),indent=1); print(json.dumps(S,indent=1))
# figure
INK,INK2,GRID="#0b0b0b","#52514e","#e4e3df"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":7.5,"axes.edgecolor":INK2,"xtick.color":INK2,"ytick.color":INK2,"axes.linewidth":0.6,"pdf.fonttype":42})
fig=plt.figure(figsize=(6.8,3.0)); gs=fig.add_gridspec(1,2,width_ratios=[1.55,1],wspace=0.32)
a=fig.add_subplot(gs[0])
M=np.array([[RAW[x][n] for x in RO] for n,_,_,_,_ in IND])
from matplotlib.colors import LinearSegmentedColormap
cm=LinearSegmentedColormap.from_list('b',['#eef4fd','#2a78d6','#123f7a'])
a.imshow(np.ma.masked_invalid(M),cmap=cm,vmin=0,vmax=100,aspect='auto')
rnd=lambda v:int(v+0.5+1e-9)
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        if np.isnan(M[i,j]): a.text(j,i,"n/a",ha='center',va='center',fontsize=6.6,color=INK2); continue
        a.text(j,i,f"{rnd(M[i,j])}%",ha='center',va='center',fontsize=6.6,color='white' if M[i,j]>55 else INK)
a.set_xticks(range(len(RO))); a.set_xticklabels([f"{x}\n(n={len(rr[x])})" for x in RO],fontsize=6.8)
D=S['share_detail']
a.set_yticks(range(NI)); a.set_yticklabels([f"{n}{'*' if D[n]['not_applicable'] else ''} [{q}] ({rnd(100*D[n]['met']/D[n]['eligible'])}%)" for n,q,_,_,_ in IND],fontsize=6.6)
a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
a.set_title("(a) Records meeting each indicator, by lifecycle role",loc='left',fontsize=8,color=INK,x=-0.75)
na=[(n,D[n]['not_applicable']) for n,_,_,_,_ in IND if D[n]['not_applicable']]
if na: a.text(-0.75,-0.12,"* share of the records to which the indicator applies ("+"; ".join(f"{k} unannotated records excluded" for _,k in na)+")",transform=a.transAxes,fontsize=5.6,color=INK2,ha='left',va='top')
b=fig.add_subplot(gs[1]); xs=list(range(0,NI+1))
yfull=[sum(1 for r in by if met[r]==x and met[r]==app[r]) for x in xs]; yrest=[S['dist'].get(x,0)-f for x,f in zip(xs,yfull)]
b.bar(xs,yrest,color="#2a78d6",width=0.7); b.bar(xs,yfull,bottom=yrest,color="#eb6834",width=0.7,label="all applicable indicators met")
for x,y in zip(xs,[p+q for p,q in zip(yrest,yfull)]):
    if y: b.text(x,y+0.012*max(S['dist'].values())+0.3,str(y),ha='center',fontsize=6.6,color=INK)
b.set_xticks(xs); b.set_xlabel(f"Indicators met (of {NI}; of {NI-1} where annotation does not apply)" if na else f"Indicators met (of {NI})",fontsize=6.6); b.set_ylabel("Records")
b.spines[['top','right']].set_visible(False); b.grid(axis='y',color=GRID,lw=0.6); b.set_axisbelow(True)
b.set_ylim(0,1.24*max(S['dist'].values())); b.legend(frameon=False,fontsize=6.0,loc='upper left',borderaxespad=0.1)
b.set_title("(b) Reporting-completeness score",loc='left',fontsize=8,color=INK)
fig.savefig('outputs/fig/rq5_completeness.pdf',bbox_inches='tight'); fig.savefig('outputs/fig/rq5_completeness.png',dpi=170,bbox_inches='tight')
