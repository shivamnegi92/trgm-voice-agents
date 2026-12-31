# TRG(M): a reporting framework for real-time voice agents

[**English**](README.md) | [简体中文](README.zh-CN.md)

[![CI](https://github.com/shivamnegi92/trgm-voice-agents/actions/workflows/validate.yml/badge.svg)](https://github.com/shivamnegi92/trgm-voice-agents/actions/workflows/validate.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22924302.svg)](https://doi.org/10.5281/zenodo.22924302)
[![arXiv](https://img.shields.io/badge/arXiv-2609.30798-b31b1b.svg)](https://arxiv.org/abs/2609.30798)
[![HF Space](https://img.shields.io/badge/%F0%9F%A4%97%20Space-TRG%20demo-blue)](https://huggingface.co/spaces/shivamnegi92/trg-voice-agent-eval)
[![License: CC BY 4.0 (data) / MIT (code)](https://img.shields.io/badge/license-CC--BY--4.0%20%2F%20MIT-lightgrey)](#licence)
[![GitHub stars](https://img.shields.io/github/stars/shivamnegi92/trgm-voice-agents?style=social)](https://github.com/shivamnegi92/trgm-voice-agents/stargazers)

**TRG(M) is a reporting framework for real-time voice agents.** Bring the
benchmark or test harness you already use. Use the report template, checklist,
validator and reference protocol to make the results inspectable.

**Timing. Recovery. Grounded outcome. Multiparty, where applicable.** Report the
axes separately rather than hiding them behind a composite score. A checker pass
confirms reporting requirements—not measurement truth, agent quality or safety.

**Start here**

| I want to... | Go to |
|---|---|
| Add a reporting checklist to my own paper or benchmark | [`trg/TRG_CHECKLIST.md`](trg/TRG_CHECKLIST.md): Markdown and LaTeX blocks to paste in |
| Check a filled-in report automatically | [`trg/trg_report_template.yaml`](trg/trg_report_template.yaml) + `python3 scripts/validate_trg.py` |
| Understand the measurement landscape and supporting evidence | [`BENCHMARKS.md`](BENCHMARKS.md) and [research provenance](#research-and-provenance) |
| Cite this work | [Citing](#citing) |

**Try it without installing anything:** [Hugging Face Space](https://huggingface.co/spaces/shivamnegi92/trg-voice-agent-eval)

[![Watch the TRG(M) reporting-framework walkthrough](assets/product-demo/trgm-product-walkthrough.jpg)](assets/product-demo/trgm-product-walkthrough.mp4)

**[Watch the 64-second product preview](assets/product-demo/trgm-product-walkthrough.mp4)** · [English captions](assets/product-demo/trgm-product-walkthrough.vtt)

The video shows an unreleased report-builder preview using illustrative software-test
data. It does not announce a hosted deployment or demonstrate real agent performance.
The released workflow below remains available.

<details><summary>Released command-line workflow</summary>

![TRG validator and comparison-table CLI demonstration](assets/demo.gif)

Recorded with [VHS](https://github.com/charmbracelet/vhs); regenerate with `vhs assets/demo.tape`.

</details>

---

## Why this exists

A fast reply can still leave the wrong booking in a calendar. A correction can
sound successful while the old action still goes through. TRG(M) keeps these
outcomes visible in separate reporting axes.

The framework organizes what to report and checks whether required information is
present. It does not replace your benchmark, run a live agent for you, or turn
incomparable evaluations into a leaderboard score. The research collection and
benchmark map provide traceable evidence for the reporting requirements.

## Framework components

- **Report template and checklist:** [fill a report](trg/trg_report_template.yaml) and [check what to disclose](trg/TRG_CHECKLIST.md).
- **Validator:** check reporting requirements with the [command-line tool](scripts/validate_trg.py).
- **Reference protocol:** use the optional [measurement and offline-analysis protocol](protocol/README.md).
- **Browser checker:** inspect reports in the [hosted Space](https://huggingface.co/spaces/shivamnegi92/trg-voice-agent-eval); the product video above is a separate preview.

<details><summary>Repository layout and supporting evidence</summary>

```
BENCHMARKS.md                generated benchmark map (scripts/build_benchmark_map.py)
corpus/                     optional local research archive; ignored, not shipped
  voice_agent_corpus.csv     140 artifacts, 19 fields
  voice_agent_corpus.json    same data, machine-readable
  schema.md                  field definitions
  reconciliation.md          how the counts add up, and where the gaps are
  licence_audit.csv          per-source redistribution status
  leaderboard.md/.csv        generated TRG baseline comparison (see below)
trg_eval/                    the pipeline as an installable Python package
  validator.py                 TRG compliance checks
  leaderboard.py                builds the comparison table
  cli.py                        console-script entry points
scripts/
  fetch_corpus.py            rebuild your local PDF set, hash-verified
  validate_trg.py            check a TRG report for compliance (CLI wrapper)
  build_leaderboard.py       regenerate corpus/leaderboard.md + .csv
  build_benchmark_map.py     regenerate BENCHMARKS.md from the corpus CSV
trg/
  TRG_CHECKLIST.md                 copy-paste checklist (Markdown + LaTeX)
  trg_report_template.yaml         fill this in for your own system
  trg_example_nemotron.yaml        worked example, self-reported figures
  trg_example_openai_realtime.yaml worked example, third-party benchmarked
  trg_example_gemini_live.yaml     worked example, third-party benchmarked
  trg_example_grok_voice.yaml      worked example, third-party benchmarked
hf_space/                    Static Pyodide page mirrored to the Hugging Face Space
assets/                      demo.gif + demo.tape (the VHS script that recorded it)
pyproject.toml              pip-installable package (trg-validate, trg-leaderboard)
```

</details>

## Reproducible measurements (TRG-Ref 0.1 preview)

[**TRG-Ref 0.1**](protocol/README.md) is an optional companion protocol with
starter sandbox tasks, client-playout clock anchors, a matched clean/interrupted
schedule, external-state/action checks, no-action cases and uncertainty rules.
It does not narrow the flexible TRG reporting standard.

```bash
python -m trg_eval.protocol protocol/synthetic_smoke.jsonl > /tmp/trg-smoke.json
python -m unittest discover -s tests -v
```

The included log is **synthetic software-test data, not agent performance**.
The offline analyzer rejects incomplete matched panels and reports per-condition
T/R/G metrics, failure denominators and paired case-cluster bootstrap intervals.
It does not run agents or authenticate evidence. No fresh multi-system experiment
or independent adoption is claimed. Live adapters, frozen speech assets and real
runs remain necessary; [the protocol](protocol/README.md) specifies that gate.

Want to apply or challenge it? See [CONTRIBUTING.md](CONTRIBUTING.md) for a
reproduction checklist, independent-use evidence requirements and a pilot invitation.

## Research and provenance

The framework is backed by a versioned research collection and benchmark map.
The corpus is optional local research data: it is ignored and is not included in
current source snapshots or packages. The framework, templates, example reports
and reference protocol work without it. Historical data remains available in the
[archived v1.2.0 snapshot](https://github.com/shivamnegi92/trgm-voice-agents/tree/v1.2.0/corpus);
existing releases and Git history have not been rewritten.

For a framework-only checkout, run `python scripts/verify_release.py --framework`.
This verifies required framework assets and explicitly does **not** verify the
corpus. Full archive verification without that flag requires the complete local
research snapshot. Do not force-add research files to this repository.

**Archived research release v1.2.0 (2026-11-16): 140 artifacts = 136 primary + 3 positioning +
1 methodological source**, cutoff October 2, 2026. Includes 91 evaluation and
11 meta-evaluation works, two-axis coding, TRG report version 2, and the optional
TRG-Ref 0.1 measurement protocol/analyzer. Metadata and provenance match the
prepared replacement manuscript. See [release notes](CHANGELOG.md).

**arXiv replacement pending author upload.** The live preprint still predates
this release; do not assume it contains these revisions. The original Zenodo
concept archive may also lag the GitHub release. Use the exact
[v1.2.0 release](https://github.com/shivamnegi92/trgm-voice-agents/releases/tag/v1.2.0)
and its checksum manifest for this snapshot. See [release status](RELEASE_STATUS.md).
Use the concept DOI [10.5281/zenodo.22924302](https://doi.org/10.5281/zenodo.22924302)
to discover the release family. For a reproducible study, record the exact
version DOI, tag or commit used; a moving concept link does not freeze inputs.

Companion resource to [*Evaluating Real-Time Voice Agents: A Survey from
Component Quality to Grounded Outcomes*](https://arxiv.org/abs/2609.30798) (arXiv:2609.30798).

## No PDFs here, by design

The archived research snapshot contains **metadata only**, not source PDFs. PDF-text scanning finds explicit
paper-scoped grants among 140 artifacts (two grants found). The other 138 state no paper-scoped grant in the PDF;
that does not establish their host licence. Dataset or model licence mentions
do not grant rights on the paper. No PDFs are redistributed, irrespective of
classification (see `corpus/licence_audit.csv`).

The optional archive records **SHA-256 hashes** instead of redistributing source
papers. After supplying the historical metadata locally, the research commands
below fetch originals and check whether their bytes match the analyzed artifact.
They are not required to install or use the framework:

```bash
python3 scripts/fetch_corpus.py           # fetch all 140, verify each hash
python3 scripts/fetch_corpus.py --verify-only   # re-check an existing copy
```

Behind a corporate proxy, the standard variables are honoured:

```bash
export HTTPS_PROXY=http://your-proxy:8080
python3 scripts/fetch_corpus.py
```

A hash mismatch is not necessarily corruption: arXiv serves the newest
version, so an author revision changes the bytes legitimately. It means you
do not have the exact artefact analysed, which is the useful thing to know.

## TRG: Timing - Recovery - Grounded

A minimum reporting standard. A real-time voice agent should be characterised
on all applicable axes, not on whichever one is most flattering:

| Axis | Requirement |
|---|---|
| **T** Timing appropriateness | Latency with clock anchors, units and statistics; context-sensitive floor appropriateness and its protocol where applicable. |
| **R** Recovery | Restoration of conversational/task state after an observed disruption, separate from undisturbed performance. |
| **G** Grounded outcome | Externally verified authorised outcomes, including justified no-action with an eligibility policy and action/state evidence. |
| **M** Multiparty *(conditional)* | Appropriate speech and silence, missed interventions, and authority-aware disclosure/action where multiple participants are legitimate. |

![TRG dimensions: Timing, Recovery and Grounded outcomes, with Multiparty when applicable.](assets/trg-axis-map.svg)

The new template declares `reporting_version: 2`. Missing or version-1 reports
retain the original rules, so historical examples are not retroactively credited
with timing appropriateness or no-action measurements. Version 2 requires shared
language, accent, noise, speaker, load and evaluator disclosures; untested
conditions may be explicitly recorded as `not reported`. Applicable measurement
values cannot use that placeholder. Inapplicable appropriateness/no-action
blocks require a justification. The checker tests reporting structure, not the
truth of evidence, score quality, or complete safety/governance coverage.

TRG is deliberately weak. It prescribes which **axes** must appear, not which
metric to use on each; fixing metrics would ossify a literature whose best
instruments are all under two years old. The claim is only that a report
silent on an applicable axis leaves the system uncharacterised, however strong
its remaining numbers.

```bash
cp trg/trg_report_template.yaml my_report.yaml
# fill it in
python3 scripts/validate_trg.py my_report.yaml
```

Exit code is 0 when compliant and 1 when not, so it drops into CI.

### Install as a package

```bash
pip install -e .
trg-validate my_report.yaml
trg-leaderboard          # generates ignored local comparison files; no archive input required
```

The four worked examples remain legacy reports populated from their original
sources. Their existing warnings and benchmark comparability remain visible;
no version-2 measurements have been invented to fill gaps.

### Baseline leaderboard

Three of the four worked examples (`trg_example_openai_realtime.yaml`,
`trg_example_gemini_live.yaml`, `trg_example_grok_voice.yaml`) are populated
from a **single third-party benchmark** - tau-Voice (arXiv:2603.13686) -
which tested all three commercial systems under identical conditions and
verified task success against final database state. That is a stronger
comparison than stitching together three vendors' self-reported numbers,
each measured a different way, which is exactly the problem TRG exists to
surface.

[Archived generated comparison table](https://github.com/shivamnegi92/trgm-voice-agents/blob/v1.2.0/corpus/leaderboard.md).
`trg-leaderboard` can generate a local table from the example reports without the
research archive; its legacy outputs under the ignored local research directory
are generated reports, not a restored or verified 140-source archive.

TRG deliberately does not rank these into a single score. It reports which
axes are covered and with what values, so *you* compare like-for-like
instead of trusting whichever axis a vendor chose to publish.

## Corpus at a glance

**136 primary sources** across six stable legacy categories, plus 3 positioning
surveys and 1 methodological source:

| Category | n |
|---|---|
| End-to-end speech-to-speech | 10 |
| Cascaded and hybrid pipelines | 6 |
| Turn-taking and voice activity projection | 13 |
| Conversational benchmarks | 82 |
| Agentic and tool-use evaluation | 19 |
| Streaming synthesis and neural codecs | 6 |

Every count is reconciled in `corpus/reconciliation.md`, including where the
repo's own bookkeeping had gaps.

## Provenance and integrity

- 140/140 PDFs passed first-page identity verification, confirming each file
  contains the paper it claims to.
- 140/140 carry a SHA-256; no duplicates.
- Filename-to-BibTeX pairings that were not unambiguous were confirmed by
  reading page 1 of each PDF, recorded in `join_overrides.yaml`.

This matters more than it sounds. During construction, one widely-circulated
arXiv identifier turned out to point at an unrelated robotics paper. Automated
matching alone would have propagated that error into the corpus.

The search combines supplied candidates, targeted primary-source
snowballing, an evaluation-focused search of logged arXiv queries with
backward and forward citation snowballing, and an ACL Anthology search, all under one October 2, 2026
cutoff; it is not an exhaustive database census.
`corpus/join_overrides.yaml` records explicit artifact-type groups,
verification dates and reviewed revision totals; `corpus/taxonomy_coding.yaml`
codes each source on two axes (capability exercised; evaluation conditions and
grading instruments).
CI checks these totals, full CSV/JSON agreement, identifiers and unique hashes.
The PDF prohibition remains unchanged.

## Citing

**Status:** the companion paper is an arXiv preprint, not yet peer reviewed
or accepted anywhere. Please cite it as such; this entry will be updated if
and when it appears in a venue.

```bibtex
@misc{negi2026voiceagents,
  title         = {Evaluating Real-Time Voice Agents: A Survey from Component
                   Quality to Grounded Outcomes},
  author        = {Negi, Shivam and Rawat, Arpit and Jain, Rashi},
  year          = {2026},
  eprint        = {2609.30798},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI},
  note          = {Preprint, not yet peer reviewed}
}
```

Plain text:

> S. Negi, A. Rawat, and R. Jain. 2026. Evaluating Real-Time Voice Agents: A
> Survey from Component Quality to Grounded Outcomes. arXiv:2609.30798.
> Preprint, not yet peer reviewed.

If you use TRG in a paper, cite the paper above and paste the
[TRG checklist](trg/TRG_CHECKLIST.md) into an appendix.

To cite the corpus or TRG tooling specifically, cite the Zenodo archive and
record the exact version you used:

```bibtex
@misc{negi2026voiceagentcorpus,
  title     = {Voice Agent Evaluation Corpus and the {TRG} Reporting Standard},
  author    = {Negi, Shivam},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.22924302},
  note      = {Concept DOI; cite the version DOI for a frozen release}
}
```

`CITATION.cff` carries the same metadata (GitHub's "Cite this repository"
button renders it). Its paper title will change to the "A Survey" form at
the next tagged release, because the file is checksummed in the v1.2.0 manifest.

## Licence

- **Data** (`corpus/`): CC-BY-4.0, see `LICENSE`
- **Code** (`scripts/`, `trg_eval/`, tests and demo tooling): MIT, see `LICENSE-CODE`

Licences cover *this* metadata and tooling. The papers themselves remain under
their original terms, which is precisely why they are not included here.

## Using this in your own work

If you adopt TRG as a reporting standard, add your own system with
`trg/trg_report_template.yaml`, or find a gap in the corpus, that's exactly
the kind of use this was built for - a PR, a corpus correction, or a filled-in
TRG report for a system not yet listed are all welcome, see
[Discussions](https://github.com/shivamnegi92/trgm-voice-agents/discussions)
for a low-stakes place to start.

If this saved you time, a star or link may help others discover it. Stars are
not evidence of scientific adoption; verifiable applications and corrections
are much more useful.

[![Star History Chart](https://api.star-history.com/svg?repos=shivamnegi92/trgm-voice-agents&type=Date)](https://star-history.com/#shivamnegi92/trgm-voice-agents&Date)
