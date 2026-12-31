"""PRISMA 2020 counts recomputed from the screening ledger (logs/ledger_records.csv).
Each ledger row is one identified record. Rows that point to another row through 'duplicate_of'
belong to the same paper; a paper's stage is the furthest stage reached by any of its rows. The
ledger carries, for every row, the route by which it was identified and the stage at which it left
the review, for every exclusion its criterion, and a reading note where one was recorded. Also counts the routes by which
the multilingual records were identified. Writes outputs/prisma_counts.json."""
import csv, json, collections
R = list(csv.DictReader(open('logs/ledger_records.csv'))); byid = {r['id']: r for r in R}
RANK = {'removed as duplicate': -1, 'excluded at title and abstract': 0, 'not retrieved': 1, 'excluded at full text': 2, 'included': 3}
def root(i):
    while byid[i]['duplicate_of']: i = byid[i]['duplicate_of']
    return i
groups = collections.OrderedDict()
for r in R: groups.setdefault(root(r['id']), []).append(r)
papers = []
for k, mem in groups.items():
    live = [r for r in mem if r['stage'] != 'removed as duplicate']
    best = max(live, key=lambda r: RANK[r['stage']])
    papers.append(dict(stage=best['stage'], criterion=best['criterion'].split(' ')[0], ref=best['catalogue_ref'] if best['stage'] == 'included' else ''))
C = collections.Counter(p['stage'] for p in papers)
ident = len(R); screened = len(papers); dups = ident - screened; ta = C['excluded at title and abstract']
sought = screened - ta; nr = C['not retrieved']; assessed = sought - nr; ftx = C['excluded at full text']; inc = C['included']
route = collections.Counter('citation' if r['route'].startswith('citation') else 'search' for r in R)
out = dict(identified=ident, identified_by=dict(route), duplicates=dups, screened=screened, excluded_title_abstract=ta,
           excluded_title_abstract_by_criterion=dict(collections.Counter(p['criterion'] for p in papers if p['stage'] == 'excluded at title and abstract')),
           reports_sought=sought, not_retrieved=nr, assessed=assessed, excluded_full_text=ftx,
           excluded_full_text_by_criterion=dict(collections.Counter(p['criterion'] for p in papers if p['stage'] == 'excluded at full text')),
           included=inc)
refs = collections.Counter(p['ref'] for p in papers if p['stage'] == 'included')
assert all(v == 1 for v in refs.values()) and ident - dups == screened and screened - ta == sought and assessed - ftx == inc
cat = {m['ref'] for m in json.load(open('data/catalogue.json'))}
assert {int(r) for r in refs} == cat, 'included ledger records and catalogue differ'
# Routes by which the papers of the multilingual records were identified (Section 9.3). A paper found by a search and
# again by citation searching has a row for each route; the rows are joined through 'duplicate_of' as above.
CAT = {m['ref']: m for m in json.load(open('data/catalogue.json'))}
ml = collections.Counter()
for k, mem in groups.items():
    refs = {int(r['catalogue_ref']) for r in mem if r['stage'] == 'included' and r['catalogue_ref']}
    if not refs or not str(CAT[next(iter(refs))]['variety']).startswith('ML'): continue
    routes = {'citation' if r['route'].startswith('citation') else 'search' for r in mem}
    ml['both' if len(routes) == 2 else routes.pop() + ' only'] += 1
out['multilingual_records_by_route'] = dict(ml, total=sum(ml.values()))
assert out['multilingual_records_by_route']['total'] == sum(1 for m in CAT.values() if str(m['variety']).startswith('ML'))
json.dump(out, open('outputs/prisma_counts.json', 'w'), indent=1)
print(json.dumps(out))
