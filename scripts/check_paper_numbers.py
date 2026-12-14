"""Check the numbers printed in the paper sources against the regenerated statistics.

Every check reads a number from the LaTeX sources in paper/ (sec_*.tex, main.tex) with an anchored
regular expression, and compares it with a value computed from outputs/*.json (written by the
analysis scripts) and, for the PRISMA flow, outputs/prisma_counts.json (recomputed from the ledger).
Nothing is typed in by hand: if the sources change, the check reads the new text; if the data change,
the check reads the new statistics. Exit status 0 means that every check passed.

Run from the repository root after the analysis scripts (run_all.sh does both):
    python3 scripts/check_paper_numbers.py
"""
import json, re, sys, glob

TEX = "\n".join(open(f).read() for f in sorted(glob.glob("paper/sec_*.tex")) + ["paper/main.tex"])
TEX = re.sub(r"(?<!\\)%.*", "", TEX)                       # drop LaTeX comments
TEX = TEX.replace("~", " ").replace("\\,", "")
J = lambda name: json.load(open(f"outputs/{name}"))
R1, R2, R3, R4, R5 = (J(f"rq{i}_stats.json") for i in range(1, 6))
CO, SE, IN, PR, SA = J("completeness_stats.json"), J("sensitivity_msa.json"), J("insights_stats.json"), J("prisma_counts.json"), J("sample_stats.json")
pct = lambda a, b: round(100 * a / b, 1)
CAT = json.load(open("data/catalogue.json"))
N = len(CAT)                                               # records in the catalogue
_tp = [m for m in CAT if str(m["msa_evidence_third_party_copy"]).startswith("yes")]
WORD = {57: "Fifty-seven", 58: "Fifty-eight", 59: "Fifty-nine", 60: "Sixty", 21: "Twenty-one"}
RECENT_EB = sum(1 for m in CAT if int(m["year"]) >= 2024 and "EB" in m["role"].split("/"))
_ml = [m for m in CAT if m["variety"].startswith("ML") or m["variety"].endswith("+L")]
MLS = {"arabic": sum(1 for m in _ml if m["size_rec"].get("scope") == "arabic"), "arabic_and_total": sum(1 for m in _ml if m["size_rec"].get("scope") == "arabic_and_total"), "total": sum(1 for m in _ml if m["size_rec"].get("scope") not in ("arabic", "arabic_and_total"))}
TE = {"downstream": sum(v for k, v in R4["translation_source_evidence_type"].items() if k.startswith("downstream")) + R4["translation_source_evidence_type"].get("stored quote", 0), "stored quote": R4["translation_source_evidence_type"].get("stored quote", 0), "upstream": sum(v for k, v in R4["translation_source_evidence_type"].items() if k.startswith("upstream")), "none": R4["translation_source_evidence_type"].get("", 0)}
TP = {"sample_only": sum(1 for m in _tp if m["msa_evidence_code"] == "sample"), "rule_based": sum(1 for m in _tp if "rule" in m["msa_evidence_code"])}
checks = []   # (label, regex with one group per expected value, expected values)

def c(label, pattern, *expected):
    checks.append((label, pattern, [str(v) for v in expected]))

# ---- PRISMA flow (Section 3.4 and Figure 1) ----
c("identified", r"(\d+) records were identified", PR["identified"])
c("identified by search / citation", r"(\d+) from the searches[^.]*?(\d+) from citation", PR["identified_by"]["search"], PR["identified_by"]["citation"])
c("duplicates and screened", r"(\d+) duplicates[^.]*?(\d+) records were screened", PR["duplicates"], PR["screened"])
c("excluded at title and abstract", r"(\d+) were excluded \(EC3: (\d+); IC4: (\d+); IC1: (\d+); EC1: (\d+); IC3: (\d+)\)", PR["excluded_title_abstract"], *(PR["excluded_title_abstract_by_criterion"][k] for k in ("EC3", "IC4", "IC1", "EC1", "IC3")))
c("full text assessed and excluded", r"The full texts of the remaining (\d+) records were all retrieved and assessed against every criterion, and (\d+) were excluded \(IC2: (\d+); EC3: (\d+); IC1: (\d+); EC1: (\d+); IC4: (\d+); IC3: (\d+); EC4: (\d+); IC5: (\d+)\)", PR["assessed"], PR["excluded_full_text"], *(PR["excluded_full_text_by_criterion"][k] for k in ("IC2", "EC3", "IC1", "EC1", "IC4", "IC3", "EC4", "IC5")))
c("included", r"The (\d+) included records comprise", PR["included"])
c("IC2 exclusions", r"IC2 (\d+)", PR["excluded_full_text_by_criterion"]["IC2"])
c("channels", r"(\d+) peer-reviewed publications, (\d+) preprint-only records, and (\d+) repository-only releases",
  R1["peer_reviewed"], R1["channels"]["Preprint only"], R1["channels"]["Data repository only"])

# ---- RQ1 ----
c("since 2024", r"(\d+) records \((\d+\.\d) percent\) are from 2024 or later", R1["since2024"], pct(R1["since2024"], R1["n_records"]))
c("role counts", r"Counting a record under every role it holds, (\d+) records are evaluation benchmarks, (\d+) are task-specific datasets, (\d+) are pre-training corpora, and (\d+) are instruction-tuning datasets; (\d+) records hold two roles", R1["role_counts"]["EB"], R1["role_counts"]["TS"], R1["role_counts"]["PT"], R1["role_counts"]["IT"], R1["multi_role"])
c("tasks", r"Question answering is the largest task family \((\d+) records\), followed by text classification \((\d+)\), general-purpose resources \((\d+),[^)]*\), sequence labelling and information extraction \((\d+)\), machine translation \((\d+)\), summarisation \((\d+)\), and semantic analysis \((\d+)\)", *(R1["tasks"][k] for k in ("QA", "TC", "GP", "SL", "MT", "SUM", "SEM")))
c("domains general / news / wikipedia", r"General or multi-genre text is the most frequent domain \((\d+) records\), followed by news \((\d+)\), Wikipedia \((\d+)\)", R1["domains"]["Gen"], R1["domains"]["News"], R1["domains"]["Wiki"])
c("ACL Anthology and channels", r"ACL Anthology hosts (\d+) records: (\d+) at main \*ACL conferences, (\d+) at Arabic-NLP venues[^;]*?, (\d+) at LREC, and (\d+) at other \*ACL workshops; (\d+) records are journal articles, (\d+) appeared at machine-learning.*?conferences, and (\d+) at other conferences", R1["acl_anthology"], *(R1["channels"][k] for k in ("Main *ACL conferences", "Arabic-NLP venues", "LREC", "Other *ACL workshops", "Journals", "ML/AI & IR conferences", "Other conferences")))
c("size reported and comparable", r"A size is reported for (\d+) of the \d+ records, and a single comparable value with its unit is recorded for (\d+)", CO["share_detail"]["Size reported"]["met"], R1["n_with_size"])
c("multilingual size scope", r"Of the (\d+) records whose release contains other languages \(the (\d+) Arabic sections[^)]*?\), (\d+) give or allow counting the size of the Arabic section, (\d+) give an Arabic figure together with a total, and (\d+) give only a total", sum(1 for m in CAT if m["variety"].startswith("ML") or m["variety"].endswith("+L")), R3["multilingual_records"]["count"], MLS["arabic"], MLS["arabic_and_total"], MLS["total"])

# ---- RQ2 ----
c("construction", r"Of the \d+ records, (\d+) \((\d+\.\d) percent\) were collected natively, (\d+) \((\d+\.\d) percent\) were derived.*?, (\d+) \((\d+\.\d) percent\) were translated or adapted into Arabic, (\d+) \((\d+\.\d) percent\) were generated.*?, and (\d+) \((\d+\.\d) percent\) mix these methods", *[x for k in ("Nat", "Der", "Tr", "Syn", "Mix") for x in (R2["constr"][k], pct(R2["constr"][k], N))])
c("annotation", r"Manual annotation is reported for (\d+) records \((\d+\.\d) percent\), automatic annotation for (\d+) \((\d+\.\d) percent\), semi-automatic annotation.*?, for (\d+) \((\d+\.\d) percent\), and model-assisted annotation without systematic human correction for (\d+) \((\d+\.\d) percent\); (\d+) records carry no label layer", *[x for k in ("Man", "Auto", "Semi", "LLM") for x in (R2["annot"][k], pct(R2["annot"][k], N))], R2["annot"]["None"])
c("any QC practice", r"At least one quality-control practice is described for (\d+) records \((\d+\.\d) percent\), and (\d+) records describe more than one; (\d+) describe none", R2["qc_status"]["Any"], pct(R2["qc_status"]["Any"], N), R2["qc_more_than_one"], R2["qc_status"]["None"])
c("QC practices", r"Human validation or review is the most frequent practice \((\d+) records\), followed by filtering or deduplication \((\d+)\), automatic checks or model-based scoring \((\d+)\), annotation guidelines \((\d+)\), and an agreement statistic between annotators \((\d+)\)", *(R2["qc_practices"][k] for k in ("HUM", "FILT", "AUTO", "GUID", "IAA")))
c("IAA among manual", r"(\d+) of the (\d+) manually annotated records", R2["iaa_among_manual"], R2["n_manual"])

# ---- RQ3 ----
EG = R3["evidence_groups"]; EK = R3["evidence_kinds"]; EC = R3["evidence_codes"]
c("evidence groups", r"For (\d+) records \((\d+\.\d) percent\) the authors themselves document the variety: (\d+) records carry an authors' statement[^.]*?(\d+) print counts by variety \((\d+) carry both\)",
  EG["authors"]["count"], pct(EG["authors"]["count"], N), EK["statement"]["count"], EK["counts"]["count"], sum(v["count"] for k, v in EC.items() if "statement" in k and "counts" in k))
c("rule group", r"For (\d+) records \((\d+\.\d) percent\) MSA is not named by the authors[^.]*?(\d+) of these \d+ were also confirmed by a sample",
  EG["rule"]["count"], pct(EG["rule"]["count"], N), sum(v["count"] for k, v in EC.items() if "rule" in k and "sample" in k and "statement" not in k and "counts" not in k))
c("sample-only group", r"For the remaining (\d+) records \((\d+\.\d) percent\) inclusion rests on a sample", EG["sample only"]["count"], pct(EG["sample only"]["count"], N))
c("sampled in all", r"In all, (\d+) records \((\d+\.\d) percent\) were sampled", EK["sample"]["count"], pct(EK["sample"]["count"], N))
c("third-party copies", r"for (\d+) of them \((\d+) sample-only and (\d+) rule-based records\) the sample was read from a public copy", R3["evidence_third_party_copy"]["count"], TP["sample_only"], TP["rule_based"])
c("q1 yes / partly", r"The answer is yes for (\d+) records \((\d+\.\d) percent\) and partly for (\d+) \((\d+\.\d) percent\)", R3["q1"]["yes"]["count"], pct(R3["q1"]["yes"]["count"], N), R3["q1"]["partly"]["count"], pct(R3["q1"]["partly"]["count"], N))
c("names MSA by group", r"(\d+) of the (\d+) records with authors' evidence identify MSA[^.]*?none of the (\d+) rule-based records does, and (\d+) of the (\d+) sample-only records do",
  R3["names_msa_by_evidence_group"]["authors"]["count"], EG["authors"]["count"], EG["rule"]["count"], R3["names_msa_by_evidence_group"]["sample only"]["count"], EG["sample only"]["count"])
c("multilingual records", r"([A-Z][a-z]+(?:-[a-z]+)?) records \((\d+\.\d) percent\) are the Arabic section of a multilingual release", WORD[R3["multilingual_records"]["count"]], pct(R3["multilingual_records"]["count"], N))
c("sensitivity TS vs EB", r"Benchmarks lead in the broad catalogue \((\d+) against (\d+)\) and among the records published since 2024 \((\d+) of (\d+) hold the benchmark role\), whereas task-specific datasets outnumber benchmarks among the (\d+) records whose authors document the variety \((\d+) against (\d+)\) and among the (\d+) records with authors' evidence or a source rule \((\d+) against (\d+)\)", R1["role_counts"]["EB"], R1["role_counts"]["TS"], RECENT_EB, IN["recent_n"], SE["_meta"]["subset_sizes"]["authors"], SE["authors"]["role TS"].split()[0], SE["authors"]["role EB"].split()[0], SE["_meta"]["subset_sizes"]["authors_or_rule"], SE["authors_or_rule"]["role TS"].split()[0], SE["authors_or_rule"]["role EB"].split()[0])
c("sensitivity sizes", r"on the (\d+) records whose MSA coverage is documented by their own authors[^.]*?on the (\d+) records with an authors' statement, counts, or a source rule; the remaining (\d+) records",
  SE["_meta"]["subset_sizes"]["authors"], SE["_meta"]["subset_sizes"]["authors_or_rule"], N - SE["_meta"]["subset_sizes"]["authors_or_rule"])
c("sample sizes", r"The samples ranged from (\d+) to (\d+) rows \(most often (\d+), (\d+), or (\d+) rows; (\d+) records were sampled with fewer than 20 rows",
  SA["min"], SA["max"], SA["most_common"][0][0], SA["most_common"][1][0], SA["most_common"][2][0], SA["fewer_than_20"])
c("whole files read", r"the whole file, or the whole Arabic set, was read for (\d+) records", len(SA["whole_file_refs"]))
c("band 75 to 90", r"would move at most the (\d+) sampled records whose sample share", SA["band_75_90_count"])

# ---- RQ4 ----
c("origins existing datasets", r"Existing datasets are the most frequent origin \((\d+) records, (\d+\.\d) percent", R4["origin_counts"]["EXIST"], pct(R4["origin_counts"]["EXIST"], N))
c("origins other", r"ahead of web and news text \((\d+)\), Wikipedia or Wikidata \((\d+)\), text written for the dataset \((\d+)\), institutional records and examinations \((\d+)\), model-generated text \((\d+)\)",
  R4["origin_counts"]["WEB"], R4["origin_counts"]["WIKI"], R4["origin_counts"]["WRIT"], R4["origin_counts"]["INST"], R4["origin_counts"]["LLM"])
T = R4["trends"]["origin_existing_datasets_share"]
c("origin trend", r"rises from (\d+\.\d) percent in 2020 to 2023 \((\d+) of (\d+)\) to (\d+\.\d) percent in 2024 \((\d+) of (\d+)\) and (\d+\.\d) percent in 2025 \((\d+) of (\d+)\)",
  pct(T["2020-2023"]["count"], T["2020-2023"]["n"]), T["2020-2023"]["count"], T["2020-2023"]["n"], pct(T["2024"]["count"], T["2024"]["n"]), T["2024"]["count"], T["2024"]["n"], pct(T["2025"]["count"], T["2025"]["n"]), T["2025"]["count"], T["2025"]["n"])
c("links, all verified", r"The (\d+) records contain (\d+) such links, all verified", N, R4["edges"])
c("every link verified", r"contain (\d+) such links, all verified", R4["verified_links"])
c("records with links", r"The links involve (\d+) records \((\d+\.\d) percent\)", R4["records_with_reuse"], pct(R4["records_with_reuse"], N))
c("records without reuse", r"and (\d+) records \((\d+\.\d) percent\) record no reuse", R4["records_without_reuse"], pct(R4["records_without_reuse"], N))
c("distinct upstream and reused by two", r"The (\d+) links point to (\d+) distinct upstream resources, and (\d+) resources are reused by two or more records", R4["edges"], R4["distinct_upstream"], R4["upstream_reused_by_2plus"])
c("modes and translation sources", r"The modes split into (\d+) links of filtering, sampling, or recombination, (\d+) translations, and (\d+) links that add an annotation layer[^.]*?\. Translation links are concentrated in benchmarks \((\d+) of (\d+)\) and instruction-tuning datasets \((\d+)\), and (\d+) of the (\d+) translate from English, (\d+) from a multilingual source that includes English, and (\d+) from Chinese", R4["modes"]["F"], R4["modes"]["T"], R4["modes"]["A"], R4["mode_by_role_links"]["T"]["EB"], R4["modes"]["T"], R4["mode_by_role_links"]["T"]["IT"], R4["translation_source_language"]["English"], R4["translation_links"], R4["translation_source_language"]["multilingual including English"], R4["translation_source_language"]["Chinese"])
c("in-catalogue links", r"Fifty-\w+ links join two reviewed records and involve (\d+) of them", R4["in_catalogue_records_involved"])
c("in-catalogue link count", r"(Fifty-\w+) links join two reviewed records", WORD[R4["in_catalogue_links"]])
c("versions on links", r"The version or snapshot of the upstream resource is stated for (\d+) of the (\d+) links \((\d+\.\d) percent\)", R4["versions_stated"], R4["edges"], pct(R4["versions_stated"], R4["edges"]))
c("translation evidence", r"For the (\d+) translation links, the evidence for the source language is the downstream paper in (\d+) cases \(with a stored quotation for (\d+) of them\) and the upstream resource's own description in (\d+), and for (\d+) links", R4["translation_links"], TE["downstream"], TE["stored quote"], TE["upstream"], TE["none"])

# ---- RQ5 ----
OA = R5["observed_availability"]; F = R5["funnel"]["observed_only"]["stages"]; FA = R5["funnel"]["new_rule"]["stages"]
c("location identified", r"A location of the data is identified by the paper or the authors' card for (\d+) records \((\d+\.\d) percent", R5["location_identified"]["yes"]["count"], pct(R5["location_identified"]["yes"]["count"], N))
c("observed availability", r"observed at the release for (\d+) records[^.]*?data files were present for (\d+) records, the location was reachable but held no data files for (\d+), and the location was unreachable for (\d+); the remaining (\d+) records \((\d+\.\d) percent\) were not observed",
  N - OA["not observed"]["count"], OA["data files present"]["count"], OA["location reachable, no data files"]["count"], OA["location unreachable"]["count"], OA["not observed"]["count"], pct(OA["not observed"]["count"], N))
c("files found anywhere vs location+files", r"data files were found for (\d+) records \((\d+\.\d) percent\)[^.]*?whereas (\d+) records \((\d+\.\d) percent\) have both an identified location and files present",
  R5["files_present_any_location_status"]["count"], pct(R5["files_present_any_location_status"]["count"], N), R5["location_identified_and_files_present"]["count"], pct(R5["location_identified_and_files_present"]["count"], N))
c("funnel observed", r"to the (\d+) records whose availability was observed: (\d+) \((\d+\.\d) percent\) have an identified location with files present, (\d+) of these \((\d+\.\d) percent\) also have a standard licence, (\d+) \((\d+\.\d) percent\) also give split information, and (\d+) \((\d+\.\d) percent\) also carry a version identifier",
  F["all records"]["count"], F["location"]["count"], round(100 * F["location"]["share"], 1), F["and standard licence"]["count"], round(100 * F["and standard licence"]["share"], 1), F["and split information"]["count"], round(100 * F["and split information"]["share"], 1), F["and version identifier"]["count"], round(100 * F["and version identifier"]["share"], 1))
c("funnel all records", r"Over all \d+ records the same stages are (\d+), (\d+), (\d+), and (\d+) \((\d+\.\d), (\d+\.\d), (\d+\.\d), and (\d+\.\d) percent\)",
  FA["location"]["count"], FA["and standard licence"]["count"], FA["and split information"]["count"], FA["and version identifier"]["count"], round(100 * FA["location"]["share"], 1), round(100 * FA["and standard licence"]["share"], 1), round(100 * FA["and split information"]["share"], 1), round(100 * FA["and version identifier"]["share"], 1))
c("all four conditions", r"The (\d+) records that meet all four conditions", len(R5["funnel_final_records"]["new_rule"]))
c("licence classes", r"applies to (\d+) records \((\d+\.\d) percent\), but it is stated in the paper for only (\d+) \((\d+\.\d) percent\); for (\d+) records it appears only in the repository[^.]*?\. Twenty-one records carry non-standard or vague terms, and for (\d+) records \((\d+\.\d) percent\) no licence", R5["licence_class"]["Std"]["count"] + R5["licence_class"]["Std*"]["count"], pct(R5["licence_class"]["Std"]["count"] + R5["licence_class"]["Std*"]["count"], N), R5["licence_class"]["Std"]["count"], pct(R5["licence_class"]["Std"]["count"], N), R5["licence_class"]["Std*"]["count"], R5["licence_class"]["NR"]["count"], pct(R5["licence_class"]["NR"]["count"], N))
c("vague licences", r"(Twenty-one) records carry non-standard or vague terms", WORD[R5["licence_class"]["Vague"]["count"]])
c("persistent identifiers", r"exists for (\d+) records \((\d+\.\d) percent\)", R5["persistent_identifiers"]["records_with_identifier"]["count"], pct(R5["persistent_identifiers"]["records_with_identifier"]["count"], N))
c("completeness mean", r"The records meet (\d+\.\d) of the applicable indicators on average \((\d+\.\d) percent; median (\d+\.\d) percent\)", round(CO["mean"], 1), CO["mean_pct"], CO["median_pct"])
c("completeness all / ge7 / le4", r"(\d+) records \((\d+\.\d) percent\) meet every applicable indicator, (\d+) meet at least seven, and (\d+) meet four or fewer", CO["all_applicable"], pct(CO["all_applicable"], N), CO["ge7"], CO["le4"])
c("annotation not applicable", r"applicable to the (\d+) records with a label layer", N - CO["annotation_not_applicable"]["n"])

# ---- Discussion insights ----
c("recent sample-only and multilingual", r"Of the (\d+) records published since 2024, (\d+) rest on a sample alone for their MSA coverage, against (\d+) of the (\d+) earlier records; (\d+) of the \d+ are the Arabic section of a multilingual release, and (\d+) of those \d+ are sample-only", IN["recent_n"], IN["recent_sample_only"], IN["evidence_by_period"]["2020-2023"]["sample"], R1["period_counts"]["2020-2023"], IN["recent_multilingual"], IN["recent_multilingual_and_sample_only"])
c("recent translated and sample-only", r"(\d+) of the \d+ recent records build on a translated upstream, and (\d+) of these \d+ are also sample-only", IN["recent_translated"], IN["recent_sample_only_and_translated"])

# ---- statements corrected on 14 December 2026 ----
_so = [m for m in CAT if m["msa_evidence_code"] == "sample"]
_isml = lambda m: m["variety"].startswith("ML")
_ish = lambda m, r: r in m["role"].split("/")
c("sample-only composition", r"comes from the (\d+) records that rest on a sample of the release alone: (\d+) of them are benchmarks, and (\d+) are the Arabic section of a multilingual release whose variety the authors do not describe, (\d+) of these being multilingual benchmarks",
  len(_so), sum(_ish(m, "EB") for m in _so), sum(_isml(m) for m in _so), sum(_isml(m) and _ish(m, "EB") for m in _so))
_ml = [m for m in CAT if _isml(m)]
c("multilingual variety not identified", r"do not identify the variety of the Arabic section in (\d+) of the (\d+) multilingual records, and label it as a separate part of the release in only (\d+)",
  sum(m["var3"]["q1"] == "no" for m in _ml), len(_ml), sum(str(m["var3"].get("release_separation", "")).startswith("yes, labelled") for m in _ml))
c("manual annotation by role", r"manual annotation is the most frequent method for task-specific datasets \((\d+) of (\d+)\) and the majority method for benchmarks \((\d+) of (\d+)\)",
  R2["annot_by_role"]["TS"]["Man"], R1["role_counts"]["TS"], R2["annot_by_role"]["EB"]["Man"], R1["role_counts"]["EB"])
assert R2["annot_by_role"]["EB"]["Man"] * 2 > R1["role_counts"]["EB"] and R2["annot_by_role"]["TS"]["Man"] * 2 <= R1["role_counts"]["TS"], "the words 'majority' and 'most frequent' no longer fit the data"

# ---- run ----
fails = []; passed = 0
for label, pattern, expected in checks:
    m = re.search(pattern, TEX, re.S)
    if not m:
        fails.append(f"NOT FOUND  {label}: pattern did not match the paper sources"); continue
    got = [g for g in m.groups()]
    if got != expected:
        fails.append(f"MISMATCH   {label}: paper {got} vs data {expected}")
    else:
        passed += 1
print(f"{passed} of {len(checks)} checks passed")
for f in fails: print(f)
sys.exit(1 if fails else 0)
