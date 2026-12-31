"""Per-class reference tables (every row lists the references of its records) from the coded catalogue.
Run from the repository root:  python3 scripts/reftables.py
Writes tab_rq2_qc.tex, tab_rq3_variety.tex, tab_rq4_origins.tex, tab_rq5_access.tex (existing
names) and two NEW tables, tab_rq3_questions.tex and tab_rq5_access3.tex.
The counting unit is the RECORD: captions say 'records'. Percentages are over all
N records. Nothing is tied to a record count.

DEFINITIONS
tab_rq2_qc         IAA = agreement between annotators only (exclusion list in msa_common:
                   no record of the present catalogue is on it); an excluded record is listed in the separate row
                   'Other reliability statistic'. 'Any QC practice' = at least one of the six
                   practice rows .
tab_rq3_variety    variety code.
tab_rq3_questions  The three questions of var3: q1 (source identifies MSA in the
                   released data: yes / partly / no), q2 (other varieties present),
                   q3 (varieties distinguishable in the record or, for a multilingual
                   resource, in its Arabic section). Rows within a block are
                   exclusive and sum to N.
tab_rq5_access     access-code table (Repo, Proj, Restr, Paper, Claim, NR; licence;
                   version), kept.
tab_rq5_access3    The three access fields of acc3 reported separately (location
                   identified, access conditions, observed availability; each block sums to
                   N) and the persistent identifiers of the data release by host (all hosts;
                   a record with two hosts is listed under each).
"""
import json, sys, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
c=json.load(open("data/catalogue.json")); km=json.load(open("data/keymap.json")); by={m['ref']:m for m in c}; N=len(c); refs=set(by)
qc=K.qc_sets(json.load(open("data/qc_sup.json")),c)
org={k:set(v)&refs for k,v in json.load(open("data/origin_sup.json")).items()}
A={k:set(v)&refs for k,v in json.load(open("data/access_sup.json")).items()}
order=lambda S: sorted(S,key=lambda r:(int(by[r]['year']),by[r]['name'].lower()))
def cite(S,remaining=False):
    if remaining: return r'\textit{All remaining records}'
    if not S: return r'\textit{none}'
    return r'\cite{'+','.join(dict.fromkeys(km[str(r)] for r in order(S)))+'}'
pc=lambda n: f"{100*n/N:.1f}"
def table(label,caption,head,spec,rows):
    out=[r'\begin{table}[!htbp]',r'\caption{'+caption+'}',r'\label{'+label+'}',r'\centering',r'\renewcommand{\arraystretch}{1.15}',r'\footnotesize',
         r'\begin{tabular}{@{}'+spec+'@{}}',r'\toprule',head,r'\midrule']+rows+[r'\bottomrule',r'\end{tabular}',r'\end{table}']
    return '\n'.join(out)+'\n'
# RQ2 QC
Q=[('Human validation','Expert, native-speaker, or second-annotator review of data or labels','HUM'),
   ('Inter-annotator agreement','An agreement statistic between annotators is reported','IAA'),
   ('Other reliability statistic','A consistency statistic that is not agreement between annotators (e.g. Cronbach\'s alpha)','OTHER_REL'),
   ('Filtering / deduplication','Cleaning, filtering, deduplication, or overlap removal','FILT'),
   ('Automatic validation','Scripts, language identification, or model-based checks of the data','AUTO'),
   ('Annotation guidelines','Annotation guidelines or instructions written, used, or released','GUID')]
rows=[f"{a} & {b} & {len(qc[k])} & {pc(len(qc[k]))} & {cite(qc[k])} \\\\" for a,b,k in Q]
anyq=qc['ANY']
rows+=[r'\midrule',f"No QC practice described & No check on the data or labels is described in the paper or the release & {len(qc['NONE'])} & {pc(len(qc['NONE']))} & {cite(qc['NONE'])} \\\\",r'\midrule',
       f"\\textit{{Any QC practice}} & At least one of the practice rows above & {len(anyq)} & {pc(len(anyq))} & \\\\"]
assert len(anyq)+len(qc['NONE'])+len(qc['NR'])==N
t2=table('tab:rq2_qc','Quality-control practices reported for the '+str(N)+' records, coded from the full texts and the data releases. A record can report several practices, so the practice rows overlap.',
   r'\textbf{QC practice} & \textbf{Coding rule} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{2.6cm}P{3.9cm}rrP{6.9cm}',rows)
# RQ3 variety
V=[('MSA named, MSA only',lambda v:v=='MSA'),('MSA named alongside other Arabic varieties',lambda v:v=='MSA+V'),('MSA named alongside non-Arabic languages',lambda v:v=='MSA+L'),
   None,("``Arabic'' only, variety not named",lambda v:v=='Ar'),('Arabic in a bilingual or trilingual set',lambda v:v=='Ar+L'),('Arabic in a multilingual set',lambda v:v.startswith('ML')),('Classical Arabic, alone or with another language',lambda v:v.startswith('CAL'))]
V=[x for x in V if x is None or x[0]!='Classical Arabic, alone or with another language' or any(x[1](by[r]['variety']) for r in refs)]   # an empty category is not listed
rows=[];tot=0
for x in V:
    if x is None: rows.append(r'\midrule'); continue
    S={r for r in refs if x[1](by[r]['variety'])}; tot+=len(S)
    rows.append(f"{x[0]} & {len(S)} & {pc(len(S))} & {cite(S)} \\\\")
assert tot==N
rows+=[r'\midrule',f"Total & {N} & 100.0 & \\\\"]
t3=table('tab:rq3_variety','Variety code of the '+str(N)+' records, as stated in each paper or the authors\' own dataset card. The first three rows carry a variety code that names MSA; the remaining rows do not. Whether the source identifies MSA in the released data is coded separately (Table~\\ref{tab:rq3_questions}). Percentages are rounded to one decimal place and may therefore not sum exactly to 100.',
   r'\textbf{Variety documentation} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{4.4cm}rrP{9.6cm}',rows)
# RQ4 origins
O=[('Existing datasets','EXIST'),('Web and news text','WEB'),('Institutional records and exams','INST'),('Books, literary and religious texts','BOOK'),('Wikipedia or Wikidata','WIKI'),
   ('Written for the dataset','WRIT'),('LLM generation','LLM'),('Social media','SOC'),('Origin not determinable','NR')]
O+=[(k,k) for k in sorted(org) if k not in {x for _,x in O}]   # any other origin code present
rows=[f"{a} & {len(org[k])} & {pc(len(org[k]))} & {cite(org[k])} \\\\" for a,k in O if k in org]
t4=table('tab:rq4_origins','Origin of the data in the '+str(N)+' records. A record can draw on several origins, so the rows overlap.',
   r'\textbf{Origin of the data} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{4.4cm}rrP{9.6cm}',rows)
# RQ5 access/licence/version
def sec(title,items,last_remaining=False):
    r=[r'\multicolumn{4}{@{}l}{\textit{'+title+'}} \\\\']
    for i,(a,S) in enumerate(items): r.append(f"\\quad {a} & {len(S)} & {pc(len(S))} & {cite(S, last_remaining and i==len(items)-1)} \\\\")
    return r
ver_upd_only=A['VER_UPD']-A['VER_NUM']-A['VER_YEAR']
nover=refs-A['VER_NUM']-A['VER_YEAR']-A['VER_UPD']
rows=sec('Retrievability',[('Data repository',A['REPO']),('Project or lab website',A['PROJ']),('Restricted (form, gated, or on request)',A['RESTR']),('Paper or publisher page only',A['PAPER']),('Stated as available, no location',A['CLAIM']),('Not reported',A['ACC_NR'])])
rows+=[r'\midrule']+sec('Licensing terms',[('Standard licence stated in the paper',A['LIC_STD']),('Standard licence in the repository only',A['LIC_REPO']),('Non-standard terms',A['LIC_VAGUE']),('No licence found',A['LIC_NR'])])
rows+=[r'\midrule']+sec('Version identification',[('Version number',A['VER_NUM']),('Edition year in name or dated release',A['VER_YEAR']),('Continuously updated, no identifier',ver_upd_only),('No version information',nover)],last_remaining=True)
for grp in (['REPO','PROJ','RESTR','PAPER','CLAIM','ACC_NR'],['LIC_STD','LIC_REPO','LIC_VAGUE','LIC_NR']):
    assert sum(len(A[k]) for k in grp)==N,grp
both=len(A['VER_UPD']&(A['VER_NUM']|A['VER_YEAR'])); bothnum=len(A['VER_UPD']&A['VER_NUM'])
vid='version number' if both==bothnum else 'version identifier'
both_txt=('' if both==0 else f' the one dataset with both a {vid} and continuous updates is counted under {vid}.' if both==1 else f' the {both} datasets with both a {vid} and continuous updates are counted under {vid}.')
t5=table('tab:rq5_access','Retrievability, licensing, and version identification of the '+str(N)+' records, coded against each paper and the release that the paper or the authors\' card points to. The retrievability block is the summary stated-availability code; location, access conditions, and observed availability are reported separately in Table~\\ref{tab:rq5_access3}. A standard licence in the repository counts only when that repository is the release named by the paper or card. Within each block the rows are exclusive and sum to '+str(N)+'.'+both_txt,
   r'\textbf{Condition} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{4.6cm}rrP{9.4cm}',rows)
# ---- NEW: RQ3 three questions
def block(title,key,order,labels,skip_if_empty=()):
    cnt=K.counts(c,key,order); assert sum(cnt.values())==N,title
    items=[(labels.get(v,v),{m['ref'] for m in c if key(m)==v}) for v in cnt if cnt[v] or v not in skip_if_empty]   # a value listed in skip_if_empty is printed only when a record carries it
    return sec(title,items)
rows=block('Q1. Does the source identify MSA in the released data?',lambda m:m['var3']['q1'],K.Q1_ORDER,{'yes':'Yes','partly':'Partly','no':'No'})
rows+=[r'\midrule']+block('Q2. Are other varieties present?',lambda m:m['var3']['q2'],K.Q2_ORDER,{'yes, stated':'Yes, stated by the source','yes, evident':'Yes, evident from the data or its sources','no, stated':'No, stated by the source','not stated':'Not stated'})
rows+=[r'\midrule']+block('Q3. Can users distinguish the varieties in the record (for a multilingual resource, in its Arabic section)?',lambda m:m['var3']['q3'],K.Q3_ORDER,{'yes':'Yes','no':'No','not determined':'Not determined','not applicable':'Not applicable'})
t3q=table('tab:rq3_questions','Variety documentation of the '+str(N)+' records as three separate questions. Within each block the rows are exclusive and sum to '+str(N)+'. For multilingual resources, the three questions describe the Arabic section; whether the whole release keeps MSA and dialects apart is reported in the text (RQ3, point~2). Percentages are rounded to one decimal place and may therefore not sum exactly to 100.',
   r'\textbf{Question and answer} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{4.6cm}rrP{9.4cm}',rows)
# ---- NEW: RQ5 three access fields and persistent identifiers by host
cap=lambda s:s[:1].upper()+s[1:]
rows=block('Location identified',lambda m:m['acc3']['location_identified'],K.LOC_ID_ORDER,{'yes':'Yes','no':'No','not established':'Not established'},skip_if_empty=('not established',))
rows+=[r'\midrule']+block('Access conditions',lambda m:m['acc3']['access_conditions'],K.ACC_COND_ORDER,{v:cap(v) for v in K.ACC_COND_ORDER})
rows+=[r'\midrule']+block('Observed availability of the data files',lambda m:m['acc3']['observed_availability'],K.OBS_AVAIL_ORDER,{v:cap(v) for v in K.OBS_AVAIL_ORDER})
hosts=Counter(h for m in c for h in (m['acc3'].get('pid_host') or []))
pid_any={m['ref'] for m in c if m['acc3'].get('pid_host')}
rows+=[r'\midrule']+sec('Persistent identifier of the data release, by host',[(h,{m['ref'] for m in c if h in (m['acc3'].get('pid_host') or [])}) for h,_ in sorted(hosts.items(),key=lambda kv:(-kv[1],kv[0]))]+[('Any persistent identifier',pid_any)])
dates=sorted({m['acc3'].get('observed_date','') for m in c}-{''})
MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December']
def _fmt_dates(ds):
    # '2026-11-03','2026-11-22','2026-11-24' -> '3, 22, or 24 November 2026' (ISO dates kept if months differ)
    if len({d[:7] for d in ds})!=1: return ', '.join(ds)
    dd=[str(int(d[8:10])) for d in ds]; tail=MONTHS[int(ds[0][5:7])-1]+' '+ds[0][:4]
    return (dd[0] if len(dd)==1 else (' or '.join(dd) if len(dd)==2 else ', '.join(dd[:-1])+', or '+dd[-1]))+' '+tail
t5b=table('tab:rq5_access3','Access to the data of the '+str(N)+' records, reported as three separate fields: whether a location of the data is identified, the access conditions, and the availability of the data files observed on the inspection dates ('+_fmt_dates(dates)+'). Within each of the first three blocks the rows are exclusive and sum to '+str(N)+'. The last block counts persistent identifiers of the data release at every host; a record with identifiers at two hosts is listed under each.',
   r'\textbf{Field and value} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{4.6cm}rrP{9.4cm}',rows)
for n,t in (('rq2_qc',t2),('rq3_variety',t3),('rq4_origins',t4),('rq5_access',t5),('rq3_questions',t3q),('rq5_access3',t5b)): open(f'outputs/tab_{n}.tex','w').write(t)
print('ok', len(ver_upd_only), len(nover))
