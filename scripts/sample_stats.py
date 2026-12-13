"""Sample statistics for Section 3.5 and 9.3: sizes of the release samples, whole-file readings, and
records whose sampled MSA share lies between 75 and 90 percent. Band share is the conservative one: MSA rows / all sampled rows,
so every row not classed MSA (dialect, classical, mixed, other) counts against the record."""
import json, re, collections
M = json.load(open('data/catalogue.json'))
def lead(s):
    m = re.match(r'\s*(\d+)', str(s)); return int(m.group(1)) if m else None
sizes = []; whole = []; band = []; nonnum = []
for m in M:
    if 'sample' not in m['msa_evidence_code']: continue
    e = m['msa_evidence']; n = lead(e['sample_size'])
    if n is None: nonnum.append(m['ref']); continue
    sizes.append(n)
    if re.search(r'\b(all|whole)\b', e['sample_size']) and 'first' not in e['sample_size']: whole.append(m['ref'])
    k = lead(e['sample_msa']); d = lead(e['sample_dialect']) or 0; o = lead(e['sample_other']) or 0
    # conservative share: every sampled row not classed MSA (dialect, classical, mixed, other) counts against the record
    if k is not None and k + d + o > 0:
        sh = k / (k + d + o)
        if 0.75 < sh < 0.90: band.append((m['ref'], m['name'], k, d, o, round(sh, 3)))
out = {'sampled_records': sum(1 for m in M if 'sample' in m['msa_evidence_code']), 'numeric_sizes': len(sizes),
       'non_numeric_size_refs': nonnum, 'min': min(sizes), 'max': max(sizes),
       'most_common': collections.Counter(sizes).most_common(3), 'fewer_than_20': sum(1 for s in sizes if s < 20),
       'whole_file_refs': whole, 'band_75_90': band, 'band_75_90_count': len(band)}
json.dump(out, open('outputs/sample_stats.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False)[:900])
