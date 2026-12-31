"""Sample statistics for Sections 3.5 and 9.3: the sizes of the release samples, the whole-file readings, and the
records whose sampled MSA share is 90 percent or less (a released statistic that the paper does not quote).

Size. The size of a sample is the number of rows read. Where the size cell records a larger set of which only the
first rows were read ("120 random lines, first 25 read"; "96 (all); first 25 read"), the size is the number read (25).

Conservative share. The conservative share of a sampled record is the number in the MSA cell of the
sample divided by the Arabic rows read, so every row that the reader did not class as MSA (dialect, Classical, and
the mixed rows listed apart from the MSA count) counts against the record. The denominator is the set that the MSA
count refers to: the set named in the MSA cell ("16 of 16 text rows"), the Arabic rows where the size cell gives
them ("first 25 read; Arabic rows among them 11"), the text cells where the count is in cells, otherwise the rows
read. Rows in other languages are outside the denominator, as IC2 says. Two samples were measured by characters and
have no row share; both are above 90 percent by their recorded figures and are listed apart.
This share is not the one on which inclusion was decided: for inclusion a mixed row takes the class of its dominant
variety, and a record may also rest on the authors' counts or on a source rule."""
import json, re, collections
M = json.load(open('data/catalogue.json'))
def lead(s):
    m = re.match(r'\s*(\d[\d,]*)', str(s)); return int(m.group(1).replace(',', '')) if m else None
def rows_read(s):
    m = re.match(r'\s*\d+ (?:random(?: lines)?|\(all\))[,;] first (\d+) read', str(s)); return int(m.group(1)) if m else lead(s)
def whole(s):
    """The size cell says that the whole file, or the whole Arabic set, was read (and not only its first rows or the pages opened)."""
    m = re.search(r'\((all|the whole)[^)]*\)', s)
    return bool(m) and 'first' not in s and 'pages read' not in m.group(0)
def conservative_share(e):
    size = str(e['sample_size']); msa = str(e['sample_msa'])
    if 'character' in size: return None, None, 'characters'
    m = re.match(r'\s*(\d+) of (\d+)', msa)
    if m: return int(m.group(1)), int(m.group(2)), 'set named in the MSA cell'
    if 'cells' in msa: return lead(msa), int(re.search(r'(\d+) text cells', size).group(1)), 'text cells'
    a = re.search(r'Arabic(?:-language)? rows among them (\d+)', size)
    return lead(msa), (int(a.group(1)) if a else rows_read(size)), 'Arabic rows among the rows read' if a else 'rows read'
S = [m for m in M if 'sample' in m['msa_evidence_code']]
sizes = []; nonnum = []; whole_refs = []; rows = []; by_char = []
for m in S:
    e = m['msa_evidence']; n = rows_read(e['sample_size'])
    if n is None: nonnum.append(m['ref'])
    else: sizes.append((m['ref'], n, m['msa_evidence_code']))
    if whole(str(e['sample_size'])): whole_refs.append(m['ref'])
    k, den, unit = conservative_share(e)
    if k is None: by_char.append({'ref': m['ref'], 'name': m['name'], 'recorded': str(e['sample_msa'])[:120]}); continue
    assert 0 < den and 0 <= k <= den, (m['ref'], k, den)
    rows.append({'ref': m['ref'], 'name': m['name'], 'evidence': m['msa_evidence_code'], 'msa': k, 'of': den, 'unit': unit, 'share': round(100 * k / den, 1)})
def band(lo, hi, lo_incl, hi_incl):
    def ok(r):
        x = r['msa'] / r['of']
        return (x > lo or (lo_incl and x == lo)) and (x < hi or (hi_incl and x == hi))
    return sorted((r for r in rows if ok(r)), key=lambda r: (r['share'], r['ref']))
le75 = band(-1, 0.75, False, True); mid = band(0.75, 0.90, False, False); eq90 = [r for r in rows if r['msa'] * 10 == r['of'] * 9]
le90 = band(-1, 0.90, False, True)
assert len(le90) == len(le75) + len(mid) + len(eq90)
cnt = collections.Counter(n for _, n, _ in sizes)
out = {'sampled_records': len(S), 'numeric_sizes': len(sizes), 'non_numeric_size_refs': nonnum,
       'min': min(n for _, n, _ in sizes), 'max': max(n for _, n, _ in sizes),
       'most_common': cnt.most_common(4), 'fewer_than_20': sum(1 for _, n, _ in sizes if n < 20),
       'fewer_than_20_sample_only': sum(1 for _, n, c in sizes if n < 20 and c == 'sample'),
       'whole_file_refs': whole_refs, 'whole_file_count': len(whole_refs),
       'conservative_share': {'records_with_a_row_share': len(rows), 'measured_by_characters': by_char,
                              'at_or_below_90_count': len(le90), 'at_or_below_90_sample_only': sum(1 for r in le90 if r['evidence'] == 'sample'),
                              'above_75_below_90_count': len(mid), 'exactly_90_count': len(eq90), 'at_or_below_75_count': len(le75),
                              'above_90_count': len(rows) - len(le90) + len(by_char),
                              'at_or_below_75': le75, 'above_75_below_90': mid, 'exactly_90': eq90}}
json.dump(out, open('outputs/sample_stats.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'conservative_share'}, ensure_ascii=False))
print(json.dumps({k: v for k, v in out['conservative_share'].items() if k.endswith('count') or k.endswith('only') or k == 'records_with_a_row_share'}, ensure_ascii=False))
