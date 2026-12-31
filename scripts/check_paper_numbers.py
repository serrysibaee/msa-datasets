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
c("tasks", r"Question answering is the largest task family \((\d+) records\), followed by text classification \((\d+)\), general-purpose resources \((\d+):[^)]*\), sequence labelling and information extraction \((\d+)\), machine translation \((\d+)\), summarisation \((\d+)\), and semantic analysis \((\d+)\)", *(R1["tasks"][k] for k in ("QA", "TC", "GP", "SL", "MT", "SUM", "SEM")))
_gp = [m for m in CAT if m["task"] == "GP"]; _has = lambda m, r: r in m["role"].split("/")
c("general-purpose records by role", r"general-purpose resources \((\d+): the (\d+) pre-training corpora, (\d+) of the (\d+) instruction-tuning datasets, (\d+) benchmarks, and (\d+) task-specific datasets\)",
  len(_gp), sum(_has(m, "PT") for m in _gp), sum(_has(m, "IT") for m in _gp), R1["role_counts"]["IT"], sum(m["role"] == "EB" for m in _gp), sum(m["role"] == "TS" for m in _gp))
assert sum(_has(m, "PT") for m in _gp) == R1["role_counts"]["PT"] and sum(_has(m, "PT") or _has(m, "IT") or m["role"] in ("EB", "TS") for m in _gp) == len(_gp), "the general-purpose records are no longer these four groups"
c("domains general / news / wikipedia", r"General or multi-genre text is the most frequent domain \((\d+) records\), followed by news \((\d+)\), Wikipedia \((\d+)\)", R1["domains"]["Gen"], R1["domains"]["News"], R1["domains"]["Wiki"])
c("NLP venue channels", r"Four channels of NLP conferences and workshops account for (\d+) records: (\d+) at main \*ACL conferences, (\d+) at Arabic-NLP venues[^;]*?, (\d+) at LREC, and (\d+) at other \*ACL workshops; (\d+) records are journal articles, (\d+) appeared at machine-learning.*?conferences, and (\d+) at other conferences", R1["nlp_venue_channels"], *(R1["channels"][k] for k in ("Main *ACL conferences", "Arabic-NLP venues", "LREC", "Other *ACL workshops", "Journals", "ML/AI & IR conferences", "Other conferences")))
c("size reported and comparable", r"A size is reported for (\d+) of the \d+ records, and a single comparable value with its unit is recorded for (\d+)", CO["share_detail"]["Size reported"]["met"], R1["n_with_size"])
c("multilingual size scope", r"Of the (\d+) records whose release contains other languages \(the (\d+) Arabic sections[^)]*?\), (\d+) give or allow counting the size of the Arabic section, (\d+) give an Arabic figure together with a total, and (\d+) give no figure for the Arabic section", sum(1 for m in CAT if m["variety"].startswith("ML") or m["variety"].endswith("+L")), R3["multilingual_records"]["count"], MLS["arabic"], MLS["arabic_and_total"], MLS["total"])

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
c("sample sizes", r"The samples ranged from (\d+) to (\d+) rows \(most often (\d+) or (\d+) rows; (\d+) records were sampled with fewer than 20 rows, which for (\d+) of them is a check[^)]*?while (\d+) rest on such a sample alone, and so do (\d+) more if only the Arabic rows of a mixed file are counted",
  SA["min"], SA["max"], SA["most_common"][0][0], SA["most_common"][1][0], SA["fewer_than_20"], SA["fewer_than_20"] - SA["fewer_than_20_sample_only"], SA["fewer_than_20_sample_only"], sum(1 for m in CAT if m["msa_evidence_code"] == "sample" and re.search(r"Arabic(?:-language)? rows among them (\d+)", m["msa_evidence"]["sample_size"]) and int(re.search(r"Arabic(?:-language)? rows among them (\d+)", m["msa_evidence"]["sample_size"]).group(1)) < 20))
assert SA["most_common"][1][1] > 2 * SA["most_common"][2][1], "a third sample size is now about as frequent as the two that the paper names"
c("whole files read", r"the whole file, or the whole Arabic set, was read for (\d+) records", len(SA["whole_file_refs"]))
CS = SA["conservative_share"]
assert CS["above_75_below_90_count"] + CS["exactly_90_count"] + CS["at_or_below_75_count"] == CS["at_or_below_90_count"]

# ---- RQ4 ----
c("origins existing datasets", r"Existing datasets are the most frequent origin \((\d+) records, (\d+\.\d) percent", R4["origin_counts"]["EXIST"], pct(R4["origin_counts"]["EXIST"], N))
c("origins other", r"ahead of web and news text \((\d+)\), Wikipedia or Wikidata \((\d+)\), text written for the dataset \((\d+)\), institutional records and examinations \((\d+)\), model-generated text \((\d+)\)",
  R4["origin_counts"]["WEB"], R4["origin_counts"]["WIKI"], R4["origin_counts"]["WRIT"], R4["origin_counts"]["INST"], R4["origin_counts"]["LLM"])
T = R4["trends"]["origin_existing_datasets_share"]
_T4 = [x for q in ("2020-2023", "2024", "2025", "2026") for x in (pct(T[q]["count"], T[q]["n"]), T[q]["count"], T[q]["n"])]
c("origin trend", r"The share of records that draw on existing datasets rises from (\d+\.\d) percent in 2020 to 2023 \((\d+) of (\d+)\) to (\d+\.\d) percent in 2024 \((\d+) of (\d+)\), and is (\d+\.\d) percent in 2025 \((\d+) of (\d+)\) and (\d+\.\d) percent in 2026 \((\d+) of (\d+)\)", *_T4)
c("reuse share by period (same records as the origin)", r"its share rises from (\d+\.\d) percent of the records of 2020 to 2023 \((\d+) of (\d+)\) to (\d+\.\d) percent in 2024 \((\d+) of (\d+)\), and is (\d+\.\d) percent in 2025 \((\d+) of (\d+)\) and (\d+\.\d) percent in 2026 \((\d+) of (\d+)\)", *_T4)
c("links, all verified", r"The (\d+) records contain (\d+) such links, all verified", N, R4["edges"])
c("every link verified", r"contain (\d+) such links, all verified", R4["verified_links"])
c("records with links", r"The links involve (\d+) records \((\d+\.\d) percent\)", R4["records_with_reuse"], pct(R4["records_with_reuse"], N))
EDG = json.load(open("provenance/reuse_edges.json")); _linked = {e["ref"] for e in EDG}
assert _linked == set(json.load(open("data/origin_sup.json"))["EXIST"]), "the records with a reuse link are no longer the records with the origin 'existing datasets'"
_nl_c = {k: sum(1 for m in CAT if m["ref"] not in _linked and m["constr"] == k) for k in ("Nat", "Mix", "Syn", "Tr", "Der")}
assert _nl_c["Der"] == 0, "a derived record without a reuse link"
c("records without a reuse link", r"and (\d+) records \((\d+\.\d) percent\) record no reuse", R4["records_without_reuse"], pct(R4["records_without_reuse"], N))
_per = {}
for e in EDG: _per.setdefault(e["ref"], []).append(e["resource_key"])
_top = max(_per, key=lambda r: len(_per[r])); _topm = next(m for m in CAT if m["ref"] == _top)
c("links per record", r"A record with reuse names (\d+\.\d) upstream datasets on average, and one instruction-tuning dataset names (\d+)", round(len(EDG) / len(_per), 1), len(_per[_top]))
assert "IT" in _topm["role"].split("/") and sorted(len(v) for v in _per.values())[-2] < len(_per[_top]), "the record with the most links is no longer one instruction-tuning dataset"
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
c("multilingual variety not identified", r"do not identify the variety of the Arabic section in (\d+) of the (\d+) multilingual records, and keep MSA and dialects in separate labelled parts in only (\d+)",
  sum(m["var3"]["q1"] == "no" for m in _ml), len(_ml), sum(str(m["var3"].get("release_separation", "")).startswith("yes, labelled") for m in _ml))
_sep = lambda v: sum(str(m["var3"].get("release_separation", "")).startswith(v) for m in _ml)
c("release separation", r"Of the (\d+) multilingual releases, (\d+) keep MSA and dialects in separate parts labelled by the authors, (\d+) separate them only by automatic language identification, and (\d+) have no separate parts",
  len(_ml), _sep("yes, labelled"), _sep("yes, by automatic"), _sep("no"))
c("manual annotation by role", r"manual annotation is the most frequent method for task-specific datasets \((\d+) of (\d+)\) and the majority method for benchmarks \((\d+) of (\d+)\)",
  R2["annot_by_role"]["TS"]["Man"], R1["role_counts"]["TS"], R2["annot_by_role"]["EB"]["Man"], R1["role_counts"]["EB"])
assert R2["annot_by_role"]["EB"]["Man"] * 2 > R1["role_counts"]["EB"] and R2["annot_by_role"]["TS"]["Man"] * 2 <= R1["role_counts"]["TS"], "the words 'majority' and 'most frequent' no longer fit the data"

# ---- sentences added to the check on 29 December 2026 (availability, readiness, completeness, ledger, abstract) ----
import csv
LED = list(csv.DictReader(open("logs/ledger_records.csv", encoding="utf-8")))
_obs = lambda m: m["acc3"]["observed_availability"] != "not observed"
_loc = lambda m: m["acc3"]["location_identified"] == "yes"
_noloc = [m for m in CAT if m["acc3"]["location_identified"] == "no"]
_nl = {k: sum(1 for m in _noloc if m["access"] == k) for k in ("Claim", "Restr", "NR")}
assert sum(_nl.values()) == len(_noloc), "a record without a location has an access code outside Claim, Restr, NR"
assert all(m["acc3"]["access_conditions"] == "on request" for m in _noloc if m["access"] == "Restr"), "a restricted record without a location is not 'on request'"
c("locations found by the reviewers / identified and not observed", r"since (\d+) observed locations were found by the reviewers rather than given by the paper, and (\d+) identified locations were not observed",
  sum(1 for m in CAT if _obs(m) and not _loc(m)), sum(1 for m in CAT if _loc(m) and not _obs(m)))
c("papers without a location", r"(\d+) papers give no location \((\d+) state that the data are or will be available, (\d+) offer them on request, and (\d+) say nothing about availability\)",
  len(_noloc), _nl["Claim"], _nl["Restr"], _nl["NR"])
c("locations not given by the paper", r"including (\d+) locations not given by the paper", R5["files_present_any_location_status"]["count"] - R5["location_identified_and_files_present"]["count"])
BR = R5["by_role"]
c("readiness by role", r"pre-training corpora have an identified location \((\d+) of (\d+)\) and often a version \((\d+) of \d+\) but rarely a split \((\d+) of \d+\); benchmarks and task-specific datasets have locations \((\d+) of (\d+) and (\d+) of (\d+)\) and splits \((\d+) and (\d+)\), but standard licences for only (\d+) and (\d+) of them and versions for (\d+) and (\d+)",
  BR["PT"]["location_identified"]["count"], BR["PT"]["location_identified"]["n"], BR["PT"]["version_identifier"]["count"], BR["PT"]["split_information"]["count"],
  BR["EB"]["location_identified"]["count"], BR["EB"]["location_identified"]["n"], BR["TS"]["location_identified"]["count"], BR["TS"]["location_identified"]["n"],
  BR["EB"]["split_information"]["count"], BR["TS"]["split_information"]["count"], BR["EB"]["standard_licence"]["count"], BR["TS"]["standard_licence"]["count"],
  BR["EB"]["version_identifier"]["count"], BR["TS"]["version_identifier"]["count"])
T5 = R5["trends"]; _p = lambda key, per: round(100 * T5[key][per]["share"], 1); _k = lambda key, per: T5[key][per]["count"]; _n = lambda key, per: T5[key][per]["n"]
_LF, _SL, _SP, _VI, _PI = "location_identified_and_files_present_share", "standard_licence_share", "split_information_share", "version_identifier_share", "persistent_identifier_share"
_PER = ["2020-2023", "2024", "2025", "2026"]
c("readiness trends", r"an identified location with files present rises from (\d+\.\d) percent of the records of 2020 to 2023 \((\d+) of (\d+)\) to (\d+\.\d) percent in 2025 \((\d+) of (\d+)\) and (\d+\.\d) percent in 2026 \((\d+) of (\d+)\), and a standard licence from (\d+\.\d) percent \((\d+) of \d+\) to (\d+\.\d) percent in 2025 \((\d+) of \d+\) and (\d+\.\d) percent in 2026 \((\d+) of \d+\); split information stays between (\d+\.\d) and (\d+\.\d) percent, a version identifier falls from (\d+\.\d) percent \((\d+) of \d+\) to (\d+\.\d) percent in 2025 \((\d+) of \d+\) and (\d+\.\d) percent in 2026 \((\d+) of \d+\), and a persistent identifier rises from (\d+) record of \d+ to (\d+) of \d+ in 2025 and (\d+) of \d+ in 2026",
  _p(_LF, "2020-2023"), _k(_LF, "2020-2023"), _n(_LF, "2020-2023"), _p(_LF, "2025"), _k(_LF, "2025"), _n(_LF, "2025"), _p(_LF, "2026"), _k(_LF, "2026"), _n(_LF, "2026"),
  _p(_SL, "2020-2023"), _k(_SL, "2020-2023"), _p(_SL, "2025"), _k(_SL, "2025"), _p(_SL, "2026"), _k(_SL, "2026"),
  min(_p(_SP, q) for q in _PER), max(_p(_SP, q) for q in _PER),
  _p(_VI, "2020-2023"), _k(_VI, "2020-2023"), _p(_VI, "2025"), _k(_VI, "2025"), _p(_VI, "2026"), _k(_VI, "2026"),
  _k(_PI, "2020-2023"), _k(_PI, "2025"), _k(_PI, "2026"))
SD = CO["share_detail"]
c("indicators that fail most often", r"the identification of MSA \((\d+) of \d+\), a standard licence \((\d+)\), and split information \((\d+)\)",
  SD["Source identifies MSA (Q1)"]["met"], SD["Standard licence"]["met"], SD["Split information given"]["met"])
_mr = CO["mean_pct_by_role"]
c("completeness by role", r"Pre-training corpora score lowest \((\d+\.\d) percent on average\)[^.]*?the three other roles score between (\d+\.\d) and (\d+\.\d) percent",
  _mr["PT"], min(_mr[k] for k in ("IT", "TS", "EB")), max(_mr[k] for k in ("IT", "TS", "EB")))
assert _mr["PT"] < min(_mr[k] for k in ("IT", "TS", "EB")), "pre-training corpora no longer score lowest"
_sp = lambda v: re.search(r"\(([\d.]+)%\)", v).group(1)
c("sensitivity: completeness, location, licence", r"a mean completeness of (\d+\.\d) percent against (\d+\.\d) percent[^;]*; the data-location rate \((\d+\.\d) against (\d+\.\d) percent\) and the standard-licence rate \((\d+\.\d) against (\d+\.\d) percent\)",
  SE["authors"]["completeness mean %"], SE["all"]["completeness mean %"], _sp(SE["authors"]["data location"]), _sp(SE["all"]["data location"]), _sp(SE["authors"]["std licence"]), _sp(SE["all"]["std licence"]))
_ex = set(json.load(open("data/origin_sup.json"))["EXIST"]); _au = [m for m in CAT if "statement" in m["msa_evidence_code"] or "counts" in m["msa_evidence_code"]]
c("sensitivity: reuse of existing datasets", r"more of them build on an existing dataset \((\d+\.\d) against (\d+\.\d) percent\)", pct(sum(m["ref"] in _ex for m in _au), len(_au)), pct(len(_ex), N))
_q1 = [round(100 * R3["trends"]["names_msa_share"][q]["share"], 1) for q in _PER]
c("discussion: retrievability over time", r"An identified location with files present rises from (\d+\.\d) percent of the records of 2020 to 2023 to (\d+\.\d) percent of those of 2025, and a standard licence from (\d+\.\d) to (\d+\.\d) percent, but a version identifier is given for between (\d+\.\d) and (\d+\.\d) percent of the records of each period, split information for between (\d+\.\d) and (\d+\.\d) percent, and the identification of MSA for between (\d+\.\d) and (\d+\.\d) percent",
  _p(_LF, "2020-2023"), _p(_LF, "2025"), _p(_SL, "2020-2023"), _p(_SL, "2025"), min(_p(_VI, q) for q in _PER), max(_p(_VI, q) for q in _PER),
  min(_p(_SP, q) for q in _PER), max(_p(_SP, q) for q in _PER), min(_q1), max(_q1))
c("conclusion: third finding", r"an identified location with files present for (\d+\.\d) percent of the 2025 records and a standard licence for (\d+\.\d) percent, although (\d+) of the (\d+) records lack one\), while the information needed to compare results on them has not: split information for (\d+\.\d) percent of the records, a version identifier for (\d+\.\d) percent, an agreement statistic for (\d+\.\d) percent of the records to which it applies, and a version of the reused upstream data for (\d+\.\d) percent of the reuse links\. Among the (\d+) records whose availability was observed, (\d+) meet all four",
  _p(_LF, "2025"), _p(_SL, "2025"), N - R5["standard_licence"]["count"], N, round(100 * R5["split_information"]["share"], 1), round(100 * R5["version_identifier"]["share"], 1), _sp(SE["all"]["IAA among manual or semi-automatic"]),
  round(100 * R4["versions_stated_share"]["share"], 1), F["all records"]["count"], len(R5["funnel_final_records"]["new_rule"]))
# the ledger
_rows = {}
for r in LED:
    if r["catalogue_ref"].strip(): _rows.setdefault(int(r["catalogue_ref"]), []).append(r)
_cit = lambda r: r["route"].startswith("citation")
_rt = lambda m: {("citation" if _cit(r) else "search") for r in _rows[m["ref"]]}
MR = PR["multilingual_records_by_route"]      # rows of one paper are joined through duplicate_of (scripts/prisma_counts.py)
c("multilingual records by route", r"of the (\d+) multilingual records, (\d+) were found by the searches alone, (\d+) by citation searching alone, and (\d+) by both",
  len(_ml), MR["search only"], MR["citation only"], MR["both"])
assert MR["total"] == len(_ml)
c("ledger: reading notes", r"and a reading note for (\d+) records", sum(1 for r in LED if r["reading"].strip()))
assert all(r["criterion"].strip() for r in LED if r["stage"] != "included"), "an exclusion without a criterion in the ledger"
_srch = [r for r in LED if not _cit(r)]
c("ledger: query and source of the search records", r"for (\d+) of the (\d+) records found by search the ledger does not record which query returned the record \(and for (\d+) of them, which source\)",
  sum(1 for r in _srch if not r["query"].strip()), len(_srch), sum(1 for r in _srch if "query and source not recorded" in r["route"]))
c("ledger: three search rows in the flow sentence", r"the ledger records the query and source per record for (\d+) of them", sum(1 for r in _srch if r["query"].strip()))
_byid = {r["id"]: r for r in LED}
def _root(i):
    while _byid[i]["duplicate_of"]: i = _byid[i]["duplicate_of"]
    return i
_grpL = {}
for r in LED: _grpL.setdefault(_root(r["id"]), []).append(r)
_later = lambda r: any(x["stage"] in ("excluded at full text", "included") for x in _grpL[_root(r["id"])])       # another row of the same paper reached the full text
_derived = {_root(r["id"]) for r in LED if "derived, decision not recorded" in r["criterion"] and not _later(r)}
_attr = {_root(r["id"]) for r in LED if "attributed from extraction cells" in r["criterion"]}
c("ledger: derived and attributed criteria", r"For (\d+) records excluded at title and abstract the criterion \(EC3\) is derived[^.]*?and for (\d+) records excluded at full text the criterion \(IC1\) is attributed", len(_derived), len(_attr))
c("ledger: search records with source, note and date", r"Only (\d+) of the records found by search are logged with a source, a search note, and a date", sum(1 for r in _srch if r["query"].strip()))
_rb = [m for m in CAT if int(m["year"]) >= 2024 and "EB" in m["role"].split("/")]
assert "The authors of most recent benchmarks do not document the variety" in TEX and sum(not ("statement" in m["msa_evidence_code"] or "counts" in m["msa_evidence_code"]) for m in _rb) * 2 > len(_rb), "the first heading of Section 9.1 no longer fits the data"
_doc = [m for m in CAT if "statement" in m["msa_evidence_code"] or "counts" in m["msa_evidence_code"]]
c("figure 2 caption: roles by evidence", r"not among the (\d+) records whose authors document the variety \((\d+) task-specific against (\d+)\)", len(_doc), sum("TS" in m["role"].split("/") for m in _doc), sum("EB" in m["role"].split("/") for m in _doc))
c("domain class Finance", r"and finance \((\d+)\)", R1["domains"]["Fin"])
# abstract and highlights (main.tex)
c("abstract: screened and catalogued", r"screened (\d+) records and catalogued (\d+) Arabic dataset records", PR["screened"], N)
c("abstract: benchmark role", r"Evaluation benchmarks dominate the recent growth \((\d+) of the (\d+) records published since 2024\), but their overall lead \((\d+) of (\d+)\) depends on the evidence", RECENT_EB, IN["recent_n"], R1["role_counts"]["EB"], N)
assert sum(_ish(m, "EB") for m in CAT if int(m["year"]) >= 2024 and ("statement" in m["msa_evidence_code"] or "counts" in m["msa_evidence_code"])) == 30, "the lead of the recent benchmarks among the author-documented records has changed"
assert R1["role_counts"]["EB"] == max(R1["role_counts"].values()) and RECENT_EB * 2 > IN["recent_n"], "the words 'dominate the recent growth' no longer fit the data"
c("abstract: sample-only benchmarks", r"(\d+) of the (\d+) records whose coverage could be established only by sampling the release are benchmarks", sum(_ish(m, "EB") for m in _so), len(_so))
c("abstract: MSA identified", r"Only (\d+)\\% of the records identify MSA in their own documentation, multilingual", round(pct(R3["q1"]["yes"]["count"] + R3["q1"]["partly"]["count"], N)))
c("highlights: records", r"\\item A systematic review of (\d+) Arabic dataset records", N)
c("highlights: benchmarks", r"\\item Benchmarks lead overall \((\d+) of (\d+)\)", R1["role_counts"]["EB"], N)
c("highlights: MSA identified", r"\\item Only (\d+)\\% of the records identify MSA", round(pct(R3["q1"]["yes"]["count"] + R3["q1"]["partly"]["count"], N)))
c("highlights: reuse conditions", r"\\item Among (\d+) records with observed availability, (\d+) meet all four reuse conditions", F["all records"]["count"], len(R5["funnel_final_records"]["new_rule"]))

# ---- sentences added to the check on 30 December 2026 (evidence, readings, shares by role and period, limitations) ----
_code = lambda m: m["msa_evidence_code"]
_ic = lambda m: m["msa_evidence"]["independent_checks"]
ORG = json.load(open("data/origin_sup.json")); QC = json.load(open("data/qc_sup.json"))
_W = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 9: "nine"}
_period = lambda m: "2020-2023" if int(m["year"]) <= 2023 else str(m["year"])
_NP = {q: sum(1 for m in CAT if _period(m) == q) for q in _PER}
def _by_period(test): return [x for q in _PER for x in (pct(sum(1 for m in CAT if _period(m) == q and test(m)), _NP[q]), sum(1 for m in CAT if _period(m) == q and test(m)), _NP[q])]
_NR = {r: sum(1 for m in CAT if _has(m, r)) for r in ("PT", "IT", "TS", "EB")}
_role = lambda test, r: sum(1 for m in CAT if _has(m, r) and test(m))
# evidence and samples (Sections 3.5 and 9.3)
_ruleonly = [m for m in CAT if _code(m) == "rule"]
c("rule-based records without a sample", r"(nine) records rest on a source rule without a sample", _W.get(len(_ruleonly)))
_llm = [m for m in CAT if m["ref"] in set(ORG["LLM"])]
c("model-generated text: sampled or stated", r"Of the (\d+) records whose text originates in model generation[^,]*, (\d+) were sampled and (\d+) rest on the authors' statement",
  len(_llm), sum("sample" in _code(m) for m in _llm), sum("sample" not in _code(m) and "statement" in _code(m) for m in _llm))
_cond = lambda m: m["acc3"]["access_conditions"]; _oa = lambda m: m["acc3"]["observed_availability"]
_r_req = [m for m in _ruleonly if _cond(m) in ("on request", "registration or form")]
_r_files = [m for m in _ruleonly if _oa(m) == "data files present"]
_r_none = [m for m in _ruleonly if m not in _r_req and m not in _r_files]
assert all(_oa(m) in ("location reachable, no data files", "not observed") for m in _r_none)
c("the nine rule-based records by reason", r"(Nine) rule-based records were not sampled: the data of (two) are released only on request or through a form, the release location of (four) held no data files or showed no content, and the files of (three) are present but were not read",
  _W.get(len(_ruleonly), "").capitalize(), _W.get(len(_r_req)), _W.get(len(_r_none)), _W.get(len(_r_files)))
# the readings of Section 3.7 (data/catalogue.json, msa_evidence.independent_checks; the same text as the sheet Evidence of the workbook)
assert "the changes this produced are recorded in the change logs of the repository." in TEX and all(json.load(open("logs/" + f)) for f in ("change_log.json", "change_log_2026-12-13.json", "change_log_2026-12-14.json", "change_log_2026-12-29.json")), "Section 3.7 points to the change logs"
c("boundary records read blind", r"the (\d+) records closest to the threshold were re-read blind by a third reader \(agreement on (\d+)\)", *[sum("blind reading of the boundary records" in _ic(m) for m in CAT) + 1] * 2)
assert all("disagrees" not in p for m in CAT for p in _ic(m).split("; ") if p.startswith("blind reading of the boundary records")), "a boundary reading disagrees"
c("full-record audit: records", r"audited the full record of (\d+) of the included records", sum("full record audited independently" in _ic(m) for m in CAT))
c("samples read by a second reader", r"and read a new sample of (\d+);", sum(("new random sample by a second reader" in _ic(m)) or ("random sample of the release by a second reader" in _ic(m)) for m in CAT))
_bl = [p for m in CAT for p in _ic(m).split("; ") if p.startswith("blind reading of the paper and card")]
c("blind reading of paper and card", r"the (\d+) records with no earlier independent reading[^.]*?who confirmed the recorded evidence for (\d+)[^.]*?could not open (\d+) papers, and judged (\d+) records to need a sample of the files",
  len(_bl), sum("agrees with the recorded evidence" in p for p in _bl), sum("could not be opened" in p for p in _bl), sum("would require a sample" in p for p in _bl))
c("kept on the recorded evidence", r"and the other (\d+) are kept on their recorded evidence", sum("kept on the recorded evidence" in _ic(m) for m in CAT))
# the two coverage sentences of Section 3.7: every record included on a sample alone lists an independent check, and the records with no independent reading are those whose paper could not be opened
assert all(_ic(m).strip() for m in _so), "a record included on a sample alone lists no independent check"
_NOSAMPLE = ("full record audited independently", "blind reading of the paper and card", "whole-file character count")   # checks that do not read the sample again
_other5 = [m for m in _so if all(p.startswith(_NOSAMPLE) for p in _ic(m).split("; "))]
_reread = [m for m in _so if m not in _other5]
assert sorted(next(k for k in _NOSAMPLE if _ic(m).startswith(k)) for m in _other5) == sorted(_NOSAMPLE[:1] * 2 + _NOSAMPLE[1:2] * 2 + _NOSAMPLE[2:]), "the five records are no longer two audits, two readings of paper and card, and one character count"
c("sample-only records whose sample was re-read (3.5)", r"and for (\d+) of the (\d+) records whose inclusion rests on a sample alone an independent reader re-read the sample or read a new one; the other (\d+) were checked by", len(_reread), len(_so), len(_other5))
c("sample-only records whose sample was re-read (3.7)", r"and for (\d+) of the (\d+) records whose inclusion rests on a sample alone an independent reader re-read the sample or read a new one\.", len(_reread), len(_so))
c("sample-only records whose sample was re-read (9.3)", r"the independent second reading of (\d+) of the (\d+) sample-only records limits reader error", len(_reread), len(_so))
_W14 = {10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen"}
c("public copies (3.5)", r"(ten|eleven|twelve|thirteen|fourteen|fifteen) records were sampled in this way", _W14.get(R3["evidence_third_party_copy"]["count"]))
c("public copies (9.3)", r"(\d+) samples were read from a public copy of the release", R3["evidence_third_party_copy"]["count"])
c("records without an independent reading", r"Every record except the (\d+) whose paper the reader could not open therefore received at least one independent reading of its evidence",
  sum(all("could not be opened" in p for p in _ic(m).split("; ")) for m in CAT))
# availability not observed, by reason (Sections 3.7 and 8.1)
_no = [m for m in CAT if _oa(m) == "not observed"]
_no_a = [m for m in _no if _cond(m) in ("registration or form", "on request")]
_no_b = [m for m in _no if m not in _no_a and m["acc3"]["location_identified"] == "no"]
_no_c = [m for m in _no if m not in _no_a and m not in _no_b]
c("not observed, by reason (3.7)", r"for (\d+) it was not observed, because the release is behind a registration, a form, or a request \((\d+)\), the paper gives no location to visit \((\d+)\), or the location was visited but its files were not recorded \((\d+)\)",
  len(_no), len(_no_a), len(_no_b), len(_no_c))
c("not observed, by reason (8.1)", r"were not observed because the release is behind a registration, a form, or a request \((\d+)\), the paper gives no location \((\d+)\), or the location was visited but its files were not recorded \((\d+)\)",
  len(_no_a), len(_no_b), len(_no_c))
_ac = lambda v: sum(1 for m in CAT if _cond(m) == v)
c("access conditions", r"The access conditions are open for (\d+) records \((\d+\.\d) percent\), gated by an automatic click-through for (\d+), by a registration or form for (\d+), and on request for (\d+); (\d+) releases are open only under a restrictive licence, and no condition is stated for (\d+) records",
  _ac("open"), pct(_ac("open"), N), _ac("gated (automatic)"), _ac("registration or form"), _ac("on request"), _ac("restricted licence only"), _ac("not stated"))
# bundles (Section 3.8)
_sl = sum(" / " in m["name"] for m in CAT); _amp = sum(m["name"] == "GATmath & GATLc" for m in CAT)
c("records that bundle two releases", r"(five) records bundle two closely related releases described in one paper \((four) are marked with a slash", _W.get(_sl + _amp), _W.get(_sl))
# shares by role and period (Sections 5, 6 and 7)
c("translation and mixing by role", r"benchmarks hold the largest numbers of translated \((\d+) of (\d+)\) and mixed \((\d+) of \d+\) records; by share, both methods are more frequent among the (\d+) instruction-tuning datasets \((\d+) and (\d+)\)",
  _role(lambda m: m["constr"] == "Tr", "EB"), _NR["EB"], _role(lambda m: m["constr"] == "Mix", "EB"), _NR["IT"], _role(lambda m: m["constr"] == "Tr", "IT"), _role(lambda m: m["constr"] == "Mix", "IT"))
for _k in ("Tr", "Mix"):
    _cnt = {r: _role(lambda m: m["constr"] == _k, r) for r in _NR}
    assert _cnt["EB"] == max(_cnt.values()) and _cnt["IT"] / _NR["IT"] > _cnt["EB"] / _NR["EB"], f"construction {_k}: the wording on counts and shares by role no longer fits"
c("manual annotation by period", r"the share of manual annotation is (\d+\.\d) percent of the records of 2020 to 2023 \((\d+) of (\d+)\) and (\d+\.\d) percent of those of 2024 \((\d+) of (\d+)\), and falls to (\d+\.\d) percent in 2025 \((\d+) of (\d+)\) and (\d+\.\d) percent in 2026 \((\d+) of (\d+)\)", *_by_period(lambda m: m["annot"] == "Man"))
_elig = lambda r: [m for m in CAT if _has(m, r) and m["annot"] in ("Man", "Semi")]; _iaa = set(QC["IAA"])
_ag = {r: (sum(m["ref"] in _iaa for m in _elig(r)), len(_elig(r))) for r in ("IT", "TS", "EB")}
c("agreement by role", r"Agreement is reported for (\d+) of the (\d+) eligible task-specific records \((\d+\.\d) percent\) but for only (\d+) of the (\d+) eligible benchmarks \((\d+\.\d) percent\)[^.]*?\(of the (\d+) eligible instruction-tuning datasets, (\d+) reports it\)",
  _ag["TS"][0], _ag["TS"][1], pct(*_ag["TS"]), _ag["EB"][0], _ag["EB"][1], pct(*_ag["EB"]), _ag["IT"][1], _ag["IT"][0])
_q2 = lambda v: sum(1 for m in CAT if m["var3"]["q2"] == v); _pres = [m for m in CAT if m["var3"]["q2"].startswith("yes")]
c("other varieties (Q2)", r"Other varieties are stated by the authors for (\d+) records and are evident from the data or its source list for (\d+) more, so (\d+) records \((\d+\.\d) percent\) contain[^;]*; (\d+) records state that no other variety is present, and (\d+) \((\d+\.\d) percent\) say nothing",
  _q2("yes, stated"), _q2("yes, evident"), len(_pres), pct(len(_pres), N), _q2("no, stated"), _q2("not stated"), pct(_q2("not stated"), N))
c("varieties told apart (Q3)", r"this is possible in (\d+) records and not possible in (\d+), and it could not be determined for the remaining (\d+)",
  sum(m["var3"]["q3"] == "yes" for m in _pres), sum(m["var3"]["q3"] == "no" for m in _pres), sum(m["var3"]["q3"] == "not determined" for m in _pres))
assert sum(1 for m in CAT if m not in _pres and m["var3"]["q3"] == "not determined") == 1 and all(m["var3"]["q3"] in ("yes", "no", "not determined") for m in _pres)
c("multilingual share by period", r"their share is (\d+\.\d) percent of the records of 2020 to 2023 \((\d+) of (\d+)\), (\d+\.\d) percent in 2024 \((\d+) of (\d+)\), (\d+\.\d) percent in 2025 \((\d+) of (\d+)\), and (\d+\.\d) percent in 2026 \((\d+) of (\d+)\)", *_by_period(_isml))
c("sample-only records that are multilingual", r"of the (\d+) records whose inclusion rests on a sample alone, (\d+) are multilingual", len(_so), sum(_isml(m) for m in _so))
_wr = set(ORG["WRIT"]); _wk = set(ORG["WIKI"])
c("written text and Wikipedia by role", r"the benchmarks hold the largest numbers of records that draw on text written for the dataset \((\d+) of (\d+)\) and on Wikipedia \((\d+)\); by share, written text is more frequent among the instruction-tuning datasets \((\d+) of (\d+)\)",
  _role(lambda m: m["ref"] in _wr, "EB"), _NR["EB"], _role(lambda m: m["ref"] in _wk, "EB"), _role(lambda m: m["ref"] in _wr, "IT"), _NR["IT"])
assert all(_role(lambda m: m["ref"] in S, "EB") == max(_role(lambda m: m["ref"] in S, r) for r in _NR) for S in (_wr, _wk)) and _role(lambda m: m["ref"] in _wr, "IT") / _NR["IT"] > _role(lambda m: m["ref"] in _wr, "EB") / _NR["EB"]
_grp = lambda m: "authors" if ("statement" in _code(m) or "counts" in _code(m)) else ("rule" if "rule" in _code(m) else "sample")
c("multilingual records by evidence group", r"(\d+) of the (\d+) multilingual records rest on a source rule and (\d+) on a sample alone", sum(_grp(m) == "rule" for m in _ml), len(_ml), sum(_grp(m) == "sample" for m in _ml))
c("multilingual records without authors' evidence", r"would let the other (\d+) records be used as MSA data", sum(_grp(m) != "authors" for m in _ml))
# translation links (Sections 9.1 and 9.2)
_tl = {e["ref"] for e in EDG if e["mode"] == "T"}; _idm = lambda m: m["var3"]["q1"] in ("yes", "partly"); _tm = [m for m in CAT if m["ref"] in _tl]
c("records with a translation link", r"Over all \d+ records, (\d+) have at least one translation link; the source identifies MSA for (\d+) of them and not for (\d+), and the version of the translated upstream is stated for (\d+)",
  len(_tm), sum(_idm(m) for m in _tm), sum(not _idm(m) for m in _tm), len({e["ref"] for e in EDG if e["mode"] == "T" and e["version_stated"] is True}))
c("statement given less often for translated records", r"less often than in the catalogue as a whole \((\d+) of (\d+) against (\d+) of (\d+)\)", sum(_idm(m) for m in _tm), len(_tm), sum(_idm(m) for m in CAT), N)
assert sum(_idm(m) for m in _tm) / len(_tm) < sum(_idm(m) for m in CAT) / N
c("discussion: versions on the links", r"a version of the reused upstream data by (\d+\.\d) percent of the reuse links", pct(R4["versions_stated"], R4["edges"]))
c("recommendation 2: translated records", r"the source does not identify MSA for (\d+) of the (\d+) records with a translation link", sum(not _idm(m) for m in _tm), len(_tm))
c("recommendation 3: versions", r"the version of the upstream data \((\d+) of (\d+) links\)", R4["versions_stated"], R4["edges"])
assert sum(1 for e in EDG if e["version_stated"] is True) == R4["versions_stated"] and all(bool(e.get("version_label")) == (e["version_stated"] is True) for e in EDG)
# conclusion, second finding
c("conclusion: second finding", r"Second, the authors document the variety for only (\d+\.\d) percent of the records; for (\d+\.\d) percent it follows from the stated sources, and for (\d+\.\d) percent it could be established only by reading a sample of the release\. The source identifies MSA, fully or partly, for (\d+\.\d) percent of the records \(fully for (\d+\.\d) percent\)",
  pct(EG["authors"]["count"], N), pct(EG["rule"]["count"], N), pct(EG["sample only"]["count"], N), pct(R3["q1"]["yes"]["count"] + R3["q1"]["partly"]["count"], N), pct(R3["q1"]["yes"]["count"], N))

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
