#!/usr/bin/env python3
"""Build the annotated reading list and BibTeX from the guide's research records."""

import argparse
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SOURCE_URL = "https://weightspaceprogramming.tech/library.json"
GUIDE = "https://weightspaceprogramming.tech"

GROUPS = [
    ("Foundations and formal compilation", [
        "fast-weight-memories", "a-neural-compiler", "thinking-like-transformers", "tracr", "spec2weights",
        "compiling-bounded-specialist-chains",
        "handwired",
        "cpu-inside-llm", "leafwsp", "qwenlab",
        "certified-mechanistic-edits",
        "srwm", "metalearning-continual-learning", "nesformer",
        "twig",
        "lora",
    ]),
    ("Trained compilers and weight generators", [
        "hypernetworks", "hypter", "hypertuning", "hint", "generative-adapter", "text-to-lora",
        "code-to-lora", "program-as-weights", "compile-by-training", "paw-github-functions",
        "compiling-agentic-workflows", "frames2lora", "video-as-weights", "latent-merger",
        "proposal2adapter", "semantic-to-parameter-action-recognition", "dense-prompt-hypadapter",
        "swage-browser", "loraception", "fastlvu",
        "few-shot-author-style-adapters", "poly-prag", "wasp-streaming-personalization",
        "igpg", "parametric-skills", "clik", "vsft",
        "theta", "weightclip", "geosane", "sane", "jepawg",
        "superdynamics", "t2l-icag", "compliance2lora", "arc-1d-weight-generation", "zhyper", "microfitting", "matched-weight-pairs", "autohebb", "dofa",
        "purebyte", "paw-multimodal-probe", "doc-to-lora", "skill-to-lora",
        "circuit-hypernet", "memdelta",
        "continual-hypernetworks", "profile-to-peft", "drag-and-drop-llms", "hyperformer", "compile-c-to-networks", "netscribe",
    ]),
    ("Numerical weight editing and task adaptation", [
        "rv-wsp", "deletion-tuning", "mathematics-weight-space-programming",
        "sgne-cc-deepseek-205-columns", "weight-space-tripwires",
        "nino", "fwsp", "awe-bench", "training-free-on-policy-distillation", "physics-guided-weather-weight-editing", "scientific-surrogate-weight-editing", "sparbliteration", "crane", "lora-backdoor-subspace-repair", "dynedit", "sto-sparse-target-optimization",
        "atlasedit", "neuralos-weight-replay", "delivered-sooner", "wefix-clip",
        "aspire", "model-space-programming", "magenta-wsp",
        "seal", "quantization-cliff", "faast", "weight-edit-files", "multivac-rsi", "mind-the-gaps", "weight-space-conscience", "verified-failure-repair", "tool-retry",
        "lorahub", "climate-emulator-edits",
    ]),
    ("LLM reasoning over weights and experimental feedback", [
        "sparks-weight-space-programming", "weight-space-programming-simple-tasks",
        "weightloop", "exploring-weight-space-programming", "weight-space-policy-verification",
        "interpretable-weight-space-programming", "weightbench", "zero-shot-structured-data",
        "weight-space-tractor-control", "weight-space-diffusion-editing",
        "weight-space-without-transformers", "weightcode", "language-models-rewrite-own-weights", "keel",
        "auto-weight-space-programming", "cross-scale-weight-editing", "policypolish",
        "cell-type-weight-editing", "stratedit",
        "writing-lora-adapters", "steer2edit", "coretab",
        "weights2fix", "weightwright", "puppeteer", "local-wsp-experiments",
        "mult-min-net",
        "representationbench",
        "dont-train-it-write-it", "diagnosis-to-repair", "patch-dont-retrain", "biowsp", "agentmimic", "recovering-suppressed-facts", "alter-vla", "sim-to-real-policy-repair", "unseen-token-weight-editing", "unwsp", "patient-world-model-repair", "drivesurgeon", "wsp-product-bias",
        "wsro", "wsp-standard-library", "wisp",
        "write-the-weights", "hand-built-language-model", "lora-space-bench", "wspvla", "selfquant", "parametric-wake-sleep",
        "vision-weight-reasoning",
    ]),
    ("Replications, criticism and responses", [
        "honnibal-sparks-critique", "goedecke-superhuman-critique", "willison-local-weight-reading",
        "weight-reading-audit", "sparks-response-to-comments", "replicating-weight-space-programming",
        "blind-weight-editing", "accepting-weight-space-repairs", "compile-learn-or-both", "sparks-math-replication",
        "openwsp-benchmark", "weight-edit-inference-configuration", "self-edit-token-budget",
        "safety-restoration-weight-edits",
        "extinguishing-weight-space-sparks", "snowflake-weight-space-replication", "strauss-weight-space-experiments", "genomics-shortcut-repair", "weights-only-replication", "knowing-is-not-committing", "llm-weight-editing-study", "minatar-weight-space-bench",
        "sgne-cc-qwen-audit", "weight-space-notes",
        "abliteration-generation-comparison",
        "same-fix-different-weights", "edits-without-abilities", "wait-neuron", "kinetix-controller-controls", "stacking-weight-edits", "sycophancy-repair",
        "paw-local-eval", "paw-product-attributes", "open-weight-tools", "post-cutoff-tables", "grpo-weight-editing",
        "weight-editing-answer-completion",
        "multilingual-wsp-decomposition", "rethinking-wsp", "constrained-weight-repair",
    ]),
    ("Tutorials, tools and collections", [
        "weight-space-scoping-review", "wsp-visual-tutorial", "wsp-agent-harnesses",
        "awesome-wsp-boom5426", "awesome-wsp-brighterr",
        "webbrain-lingloop-weight-edit",
        "ghana-paw-explainer", "ghana-sparks-weight-edit",
        "weight-space-programming-skill", "oumi-weights-lab",
        "weight-space-editing-survey",
        "ghana-qwen-computers", "wsp-harness",
        "paw-tech-times", "weight-forensics", "fastwsp",
    ]),
]


# Include the detail that explains how each method differs from related work.
ENTRY_DETAILS = {
    'lorahub': ('construction', 'training', 'execution'),
    'continual-hypernetworks': ('construction', 'training', 'execution'),
    'vision-weight-reasoning': ('construction', 'training', 'execution'),
    'profile-to-peft': ('construction', 'training', 'execution'),
    'multilingual-wsp-decomposition': ('construction', 'training', 'execution'),
    'drag-and-drop-llms': ('construction', 'training', 'execution'),
    'hyperformer': ('construction', 'training', 'execution'),
    'compile-c-to-networks': ('construction', 'training', 'execution'),
    'lora': ('construction', 'training', 'execution'),
    'netscribe': ('construction', 'training', 'execution'),
    'rethinking-wsp': ('construction', 'training', 'execution'),
    'climate-emulator-edits': ('construction', 'training', 'execution'),
    'constrained-weight-repair': ('construction', 'training', 'execution'),
    'write-the-weights': ('construction', 'training', 'execution'),
    'paw-tech-times': ('construction', 'training', 'execution'),
    'hand-built-language-model': ('construction', 'training', 'execution'),
    'lora-space-bench': ('construction', 'training', 'execution'),
    'weight-editing-answer-completion': ('construction', 'training', 'execution'),
    'circuit-hypernet': ('construction', 'training', 'execution'),
    'wspvla': ('construction', 'training', 'execution'),
    'seal': ('construction', 'training', 'execution'),
    'selfquant': ('construction', 'training', 'execution'),
    'quantization-cliff': ('construction', 'training', 'execution'),
    'memdelta': ('construction', 'training', 'execution'),
    'faast': ('construction', 'training', 'execution'),
    'weight-edit-files': ('construction', 'training', 'execution'),
    'weight-forensics': ('construction', 'training', 'execution'),
    'multivac-rsi': ('construction', 'training', 'execution'),
    'mind-the-gaps': ('construction', 'training', 'execution'),
    'weight-space-conscience': ('construction', 'training', 'execution'),
    'verified-failure-repair': ('construction', 'training', 'execution'),
    'parametric-wake-sleep': ('construction', 'training', 'execution'),
    'tool-retry': ('construction', 'training', 'execution'),
    'fastwsp': ('construction', 'training', 'execution'),
    'wsro': ('construction', 'training', 'execution'),
    'purebyte': ('construction', 'training', 'execution'),
    'paw-local-eval': ('construction', 'training', 'execution'),
    'paw-product-attributes': ('construction', 'training', 'execution'),
    'wsp-standard-library': ('construction', 'training', 'execution'),
    'open-weight-tools': ('construction', 'training', 'execution'),
    'post-cutoff-tables': ('construction', 'training', 'execution'),
    'wisp': ('construction', 'training', 'execution'),
    'grpo-weight-editing': ('construction', 'training', 'execution'),
    'aspire': ('construction', 'training', 'execution'),
    'model-space-programming': ('construction', 'training', 'execution'),
    'paw-multimodal-probe': ('construction', 'training', 'execution'),
    'magenta-wsp': ('construction', 'training', 'execution'),
    'twig': ('construction', 'training', 'execution'),
    'doc-to-lora': ('construction', 'training', 'execution'),
    'skill-to-lora': ('construction', 'training', 'execution'),
    'superdynamics': ('construction', 'training', 'execution'),
    'srwm': ('construction', 'training', 'execution'),
    'metalearning-continual-learning': ('construction', 'training', 'execution'),
    'atlasedit': ('construction', 'training', 'execution'),
    't2l-icag': ('construction', 'training', 'execution'),
    'compliance2lora': ('construction', 'training', 'execution'),
    'arc-1d-weight-generation': ('construction', 'training', 'execution'),
    'zhyper': ('construction', 'training', 'execution'),
    'microfitting': ('construction', 'training', 'execution'),
    'matched-weight-pairs': ('construction', 'training', 'execution'),
    'dont-train-it-write-it': ('construction', 'training', 'execution'),
    'neuralos-weight-replay': ('construction', 'training', 'execution'),
    'same-fix-different-weights': ('construction', 'training', 'execution'),
    'edits-without-abilities': ('construction', 'training', 'execution'),
    'autohebb': ('construction', 'training', 'execution'),
    'delivered-sooner': ('construction', 'training', 'execution'),
    'dofa': ('construction', 'training', 'execution'),
    'diagnosis-to-repair': ('construction', 'training', 'execution'),
    'patch-dont-retrain': ('construction', 'training', 'execution'),
    'biowsp': ('construction', 'training', 'execution'),
    'agentmimic': ('construction', 'training', 'execution'),
    'recovering-suppressed-facts': ('construction', 'training', 'execution'),
    'alter-vla': ('construction', 'training', 'execution'),
    'sim-to-real-policy-repair': ('construction', 'training', 'execution'),
    'unseen-token-weight-editing': ('construction', 'training', 'execution'),
    'wefix-clip': ('construction', 'training', 'execution'),
    'unwsp': ('construction', 'training', 'execution'),
    'patient-world-model-repair': ('construction', 'training', 'execution'),
    'drivesurgeon': ('construction', 'training', 'execution'),
    'wsp-product-bias': ('construction', 'training', 'execution'),
    'ghana-qwen-computers': ('construction', 'training', 'execution'),
    'wsp-harness': ('construction', 'training', 'execution'),
    'wait-neuron': ('construction', 'training', 'execution'),
    'kinetix-controller-controls': ('construction', 'training', 'execution'),
    'stacking-weight-edits': ('construction', 'training', 'execution'),
    'nesformer': ('construction', 'training', 'execution'),
    'sycophancy-repair': ('construction', 'training', 'execution'),
    'theta': ('construction', 'training', 'execution'),
    'weightclip': ('construction', 'training', 'execution'),
    'geosane': ('construction', 'training', 'execution'),
    'sane': ('construction', 'training', 'execution'),
    'nino': ('construction', 'training', 'execution'),
    'jepawg': ('construction', 'training', 'execution'),
    'fwsp': ('construction', 'training', 'execution'),
    'awe-bench': ('construction', 'training', 'execution'),
    'training-free-on-policy-distillation': ('construction', 'training', 'execution'),
    'physics-guided-weather-weight-editing': ('construction', 'training', 'execution'),
    'representationbench': ('construction', 'training', 'execution'),
    'scientific-surrogate-weight-editing': ('construction', 'training', 'execution'),
    'sparbliteration': ('construction', 'training', 'execution'),
    'crane': ('construction', 'training', 'execution'),
    'certified-mechanistic-edits': ('construction', 'training', 'execution'),
    'abliteration-generation-comparison': ('construction', 'training', 'execution'),
    'lora-backdoor-subspace-repair': ('construction', 'training', 'execution'),
    'dynedit': ('construction', 'training', 'execution'),
    'sto-sparse-target-optimization': ('construction', 'training', 'execution'),
    'weight-space-editing-survey': ('construction', 'training', 'execution'),
    'sgne-cc-qwen-audit': ('construction', 'training', 'execution'),
    'sgne-cc-deepseek-205-columns': ('construction', 'training', 'execution'),
    'weight-space-notes': ('construction', 'training', 'execution'),
    'cpu-inside-llm': ('construction', 'training', 'execution'),
    'igpg': ('construction', 'training', 'execution'),
    'parametric-skills': ('construction', 'training', 'execution'),
    'clik': ('construction', 'training', 'execution'),
    'vsft': ('construction', 'training', 'execution'),
    'leafwsp': ('construction', 'training', 'execution'),
    'mult-min-net': ('construction', 'training', 'execution'),
    'qwenlab': ('construction', 'training', 'execution'),
    'weight-space-tripwires': ('construction', 'training', 'execution'),
    'rv-wsp': ('construction', 'training', 'execution'),
    'extinguishing-weight-space-sparks': ('construction', 'training', 'execution'),
    'snowflake-weight-space-replication': ('construction', 'training', 'execution'),
    'strauss-weight-space-experiments': ('construction', 'training', 'execution'),
    'genomics-shortcut-repair': ('construction', 'training', 'execution'),
    'deletion-tuning': ('construction', 'training', 'execution'),
    'weights-only-replication': ('construction', 'training', 'execution'),
    'weight-space-programming-skill': ('construction', 'training', 'execution'),
    'mathematics-weight-space-programming': ('construction', 'training', 'execution'),
    'knowing-is-not-committing': ('construction', 'training', 'execution'),
    'llm-weight-editing-study': ('construction', 'training', 'execution'),
    'minatar-weight-space-bench': ('construction', 'training', 'execution'),
    'oumi-weights-lab': ('construction', 'training', 'execution'),
    "ghana-paw-explainer": ('execution',),
    "ghana-sparks-weight-edit": ('execution',),
    "handwired": ('execution',),
    "weights2fix": ('construction', 'execution'),
    "weightwright": ('construction', 'execution'),
    "puppeteer": ('construction', 'execution'),
    "local-wsp-experiments": ('construction', 'execution'),
    "coretab": ("execution",),
    "fastlvu": ("execution",),
    "few-shot-author-style-adapters": ("execution",),
    "loraception": ("execution",),
    "openwsp-benchmark": ("execution",),
    "poly-prag": ("execution",),
    "safety-restoration-weight-edits": ("execution",),
    "self-edit-token-budget": ("execution",),
    "steer2edit": ("execution",),
    "swage-browser": ("execution",),
    "wasp-streaming-personalization": ("execution",),
    "webbrain-lingloop-weight-edit": ("execution",),
    "weight-edit-inference-configuration": ("execution",),
    "writing-lora-adapters": ("execution",),
    "paw-github-functions": ("execution",),
    "generative-adapter": ("execution",),
    "frames2lora": ("construction",),
    "sparks-math-replication": ("execution",),
    "weight-space-scoping-review": ("construction",),
    "auto-weight-space-programming": ("training", "execution"),
    "spec2weights": ("construction",),
    "video-as-weights": ("construction",),
    "latent-merger": ("execution",),
    "blind-weight-editing": ("execution",),
    "compile-learn-or-both": ("execution",),
    "compiling-bounded-specialist-chains": ("execution",),
    "compiling-agentic-workflows": ("training",),
    "proposal2adapter": ("construction", "training", "execution"),
    "semantic-to-parameter-action-recognition": ("execution",),
    "dense-prompt-hypadapter": ("execution",),
    "cross-scale-weight-editing": ("execution",),
    "policypolish": ("execution",),
    "cell-type-weight-editing": ("execution",),
    "stratedit": ("execution",),
    "accepting-weight-space-repairs": ("execution",),
}


def validate(data):
    entries = data["entries"]
    ids = [entry["id"] for entry in entries]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate research record ID")
    grouped = [entry_id for _, group in GROUPS for entry_id in group]
    if len(grouped) != len(set(grouped)):
        raise ValueError("An entry occurs in more than one reading-list section")
    if set(grouped) != set(ids):
        raise ValueError(f"Update GROUPS for added/removed records: {set(ids) ^ set(grouped)}")
    for entry in entries:
        for field in ("id", "title", "authors", "kind", "links", "bibtex"):
            if not entry.get(field):
                raise ValueError(f"Missing {field} in {entry.get('id', 'unknown record')}")
        if not entry.get("en", {}).get("summary"):
            raise ValueError(f"Missing summary in {entry['id']}")
        for link in entry["links"]:
            if not link["url"].startswith("https://"):
                raise ValueError(f"Expected a public HTTPS source in {entry['id']}")


def markdown(data):
    entries = {entry["id"]: entry for entry in data["entries"]}
    text = [
        "# Weight-Space Programming: Papers, Code, Models and Guides",
        "",
        "An annotated collection of research on representing and constructing programs in neural-network weights: formal compilation, trained weight generators, LLM reasoning over weights, and experimental feedback.",
        "",
        f"[Read the guide]({GUIDE}/) · [Search the collection]({GUIDE}/research/) · [BibTeX](citations.bib) · [JSON](library.json) · [Dated releases](https://github.com/weightspaceprogramming/reading-list/releases)",
        "",
        f"{len(entries)} resources. Updated {data['updated']}.",
        "",
        "## Start here",
        "",
        f"- [How neural networks represent programs]({GUIDE}/learn/how-neural-networks-represent-programs/) — concepts and concrete examples.",
        f"- [Compare construction methods]({GUIDE}/learn/comparing-methods/) — construction inputs, training, saved artifacts and execution.",
        f"- [Choose a reading path]({GUIDE}/learn/reading-paths/).",
        f"- [Research history]({GUIDE}/history/) — contributions, dates and original sources.",
        f"- [Build a reusable neural function]({GUIDE}/build/reusable-neural-function/) — a Program-as-Weights example with a [playground](https://programasweights.com/playground).",
        f"- [Code and implementations]({GUIDE}/build/code-and-implementations/) — Python examples, original experiment repositories, models and setup instructions.",
        "- [Run the examples](https://github.com/weightspaceprogramming/examples) — PAW urgency and routing, Tracr compilation, and [Sparks weight heatmaps](https://github.com/weightspaceprogramming/examples/blob/main/WEIGHT_READING.md).",
        "",
        "## Contents",
        "",
    ]
    for name, _ in GROUPS:
        anchor = name.lower().replace(",", "").replace(" ", "-")
        text.append(f"- [{name}](#{anchor})")
    text.extend(["", "Dates below are the first public dates recorded for each resource; conference years are shown separately.", ""])
    for name, ids in GROUPS:
        text.extend([f"## {name}", ""])
        for entry_id in ids:
            entry = entries[entry_id]
            primary = next((link for link in entry["links"] if link["kind"] == "paper"), entry["links"][0])
            fields = ("summary", *ENTRY_DETAILS.get(entry_id, ()))
            description = " ".join(entry["en"][field] for field in fields)
            text.extend([
                f"### [{entry['title']}]({primary['url']})",
                "",
                ", ".join(entry["authors"]) + ".",
                "",
                " · ".join(value for value in [entry.get("venue"), entry.get("date")] if value),
                "",
                description,
                "",
                " · ".join([f"[{link['label']}]({link['url']})" for link in entry["links"]] + [f"[Research profile]({GUIDE}/research/{entry_id}/)"]),
                "",
            ])
    text.extend([
        "## Use the collection",
        "",
        "Download `library.json` for stable record IDs, authors, dates, venues, summaries, method descriptions, source links and BibTeX. The `mechanisms`, `operations` and `artifacts` fields support filtering and analysis. `citations.bib` contains the citations for the collected works.",
        "",
        "To identify the collection version used in an analysis, link to a dated release or a commit.",
        "",
        "To rebuild the README and citations from a local copy of the research records:",
        "",
        "```sh",
        "python3 scripts/sync.py --source /path/to/library.json",
        "python3 scripts/sync.py --check",
        "```",
        "",
        f"Running `python3 scripts/sync.py` without `--source` downloads the guide's public [JSON export]({SOURCE_URL}). Python 3 and its standard library are sufficient.",
        "",
        "## Contribute",
        "",
        "Suggest a paper, implementation, model, critique or correction through an issue or pull request. Include the primary source and a short explanation of the connection. See [CONTRIBUTING.md](CONTRIBUTING.md) for the record format and checks.",
        "",
        f"Edited by [Yuntian Deng](https://yuntiandeng.com/), a coauthor of [Program-as-Weights](https://programasweights.com/). Read more about the guide on its [About page]({GUIDE}/about/).",
        "",
    ])
    return "\n".join(text)


def outputs(data):
    validate(data)
    return {
        "library.json": json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        "citations.bib": "\n".join(entry["bibtex"].rstrip() for entry in data["entries"]) + "\n",
        "README.md": markdown(data),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", help="Local JSON file or public HTTPS JSON URL")
    parser.add_argument("--check", action="store_true", help="Check existing exports without downloading or writing")
    args = parser.parse_args()
    if args.check and args.source:
        parser.error("--check uses the existing library.json; do not supply --source")
    source = args.source or (str(ROOT / "library.json") if args.check else SOURCE_URL)
    if source.startswith("https://"):
        with urllib.request.urlopen(source, timeout=45) as response:
            data = json.load(response)
    else:
        data = json.loads(Path(source).read_text())
    rendered = outputs(data)
    if args.check:
        mismatches = [name for name, content in rendered.items() if not (ROOT / name).exists() or (ROOT / name).read_text() != content]
        if mismatches:
            raise SystemExit("Exports differ: " + ", ".join(mismatches))
        print(f"Checked {len(data['entries'])} records and matching README, JSON and BibTeX.")
    else:
        for name, content in rendered.items():
            (ROOT / name).write_text(content)
        print(f"Generated {len(data['entries'])} annotated entries and matching exports.")


if __name__ == "__main__":
    main()
