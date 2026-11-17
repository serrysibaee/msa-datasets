"""Per-class reference tables (Hajjaji style) from the audited catalogue."""
import json
c=json.load(open('data/catalogue.json')); km=json.load(open('data/keymap.json')); by={m['ref']:m for m in c}; N=len(c); refs=set(by)
qc={k:set(v)&refs for k,v in json.load(open('data/qc_sup.json')).items()}
org={k:set(v)&refs for k,v in json.load(open('data/origin_sup.json')).items()}
A={k:set(v)&refs for k,v in json.load(open('data/access_sup.json')).items()}
order=lambda S: sorted(S,key=lambda r:(int(by[r]['year']),by[r]['name'].lower()))
def cite(S,remaining=False):
    if remaining: return r'\textit{All remaining papers}'
    return r'\cite{'+','.join(dict.fromkeys(km[str(r)] for r in order(S)))+'}'
pc=lambda n: f"{100*n/N:.1f}"
def table(label,caption,head,spec,rows):
    out=[r'\begin{table}[!htbp]',r'\caption{'+caption+'}',r'\label{'+label+'}',r'\centering',r'\renewcommand{\arraystretch}{1.15}',r'\footnotesize',
         r'\begin{tabular}{@{}'+spec+'@{}}',r'\toprule',head,r'\midrule']+rows+[r'\bottomrule',r'\end{tabular}',r'\end{table}']
    return '\n'.join(out)+'\n'
# RQ2 QC
Q=[('Human validation','Expert, native-speaker, or second-annotator review of data or labels','HUM'),
   ('Inter-annotator agreement','An agreement statistic between annotators is reported','IAA'),
   ('Filtering / deduplication','Cleaning, filtering, deduplication, or overlap removal','FILT'),
   ('Automatic validation','Scripts, language identification, or model-based checks of the data','AUTO'),
   ('Annotation guidelines','Annotation guidelines or instructions written, used, or released','GUID')]
rows=[f"{a} & {b} & {len(qc[k])} & {pc(len(qc[k]))} & {cite(qc[k])} \\\\" for a,b,k in Q]
anyq=qc['HUM']|qc['IAA']|qc['FILT']|qc['AUTO']|qc['GUID']
rows+=[r'\midrule',f"No QC practice described & No check on the data or labels is described in the paper or the release & {len(qc['NONE'])} & {pc(len(qc['NONE']))} & {cite(qc['NONE'])} \\\\",r'\midrule',
       f"\\textit{{Any QC practice}} & At least one of the first five rows & {len(anyq)} & {pc(len(anyq))} & \\\\"]
assert len(anyq)+len(qc['NONE'])+len(qc['NR'])==N
t2=table('tab:rq2_qc','Quality-control practices reported by the '+str(N)+' papers, coded from the full texts and the data releases. A paper can report several practices, so the first five rows overlap.',
   r'\textbf{QC practice} & \textbf{Coding rule} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{2.6cm}P{3.9cm}rrP{6.9cm}',rows)
# RQ3 variety
V=[('MSA named, MSA only',lambda v:v=='MSA'),('MSA named alongside other Arabic varieties',lambda v:v=='MSA+V'),('MSA named alongside non-Arabic languages',lambda v:v=='MSA+L'),
   None,("``Arabic'' only, variety not named",lambda v:v=='Ar'),('Arabic in a bilingual or trilingual set',lambda v:v=='Ar+L'),('Arabic in a multilingual set',lambda v:v.startswith('ML')),('Classical Arabic, alone or with another language',lambda v:v.startswith('CAL'))]
rows=[];tot=0
for x in V:
    if x is None: rows.append(r'\midrule'); continue
    S={r for r in refs if x[1](by[r]['variety'])}; tot+=len(S)
    rows.append(f"{x[0]} & {len(S)} & {pc(len(S))} & {cite(S)} \\\\")
assert tot==N
rows+=[r'\midrule',f"Total & {N} & 100.0 & \\\\"]
t3=table('tab:rq3_variety','Documentation of language variety in the '+str(N)+' papers, as stated in each paper or the authors\' own dataset card. The first three rows name MSA explicitly; the remaining rows do not. Percentages are rounded to one decimal place and may therefore not sum exactly to 100.',
   r'\textbf{Variety documentation} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{4.4cm}rrP{9.6cm}',rows)
# RQ4 origins
O=[('Existing datasets','EXIST'),('Web and news text','WEB'),('Institutional records and exams','INST'),('Books, literary and religious texts','BOOK'),('Wikipedia or Wikidata','WIKI'),
   ('Written for the dataset','WRIT'),('LLM generation','LLM'),('Social media','SOC'),('Origin not determinable','NR')]
rows=[f"{a} & {len(org[k])} & {pc(len(org[k]))} & {cite(org[k])} \\\\" for a,k in O]
t4=table('tab:rq4_origins','Origin of the data in the '+str(N)+' papers. A paper can draw on several origins, so the rows overlap.',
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
t5=table('tab:rq5_access','Retrievability, licensing, and version identification of the '+str(N)+' datasets, verified against each paper and the authors\' data release in October 2026, with access re-checked on 3 November 2026. Within each block the rows are exclusive; the one dataset with both a version number and continuous updates is counted under version number.',
   r'\textbf{Condition} & \textbf{\textit{n}} & \textbf{\%} & \textbf{References} \\','P{4.6cm}rrP{9.4cm}',rows)
for n,t in (('rq2_qc',t2),('rq3_variety',t3),('rq4_origins',t4),('rq5_access',t5)): open(f'outputs/tab_{n}.tex','w').write(t)
print('ok', len(ver_upd_only), len(nover))
