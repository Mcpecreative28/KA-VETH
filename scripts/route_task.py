#!/usr/bin/env python3
"""Transparent, heuristic domain router for OMNI Intelligence X."""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

@dataclass(frozen=True)
class Domain:
    number: int
    slug: str
    title: str
    terms: tuple[str, ...]

DOMAINS = (
    Domain(1, "general-intelligence", "General Intelligence", ("task framing", "planning", "workflow", "problem solving", "requirements")),
    Domain(2, "advanced-reasoning", "Advanced Reasoning", ("reasoning", "logic", "deduction", "proof", "inference")),
    Domain(3, "critical-thinking", "Critical Thinking", ("critical thinking", "bias", "argument", "fallacy", "evaluate claim")),
    Domain(4, "human-psychology", "Human Psychology", ("psychology", "behavior", "cognition", "motivation", "emotion")),
    Domain(5, "mathematics", "Mathematics", ("math", "mathematics", "algebra", "calculus", "statistics", "equation")),
    Domain(6, "physics-astronomy", "Physics & Astronomy", ("physics", "astronomy", "quantum", "mechanics", "space")),
    Domain(7, "chemistry", "Chemistry", ("chemistry", "chemical", "molecule", "reaction", "compound")),
    Domain(8, "biology-life-science", "Biology & Life Science", ("biology", "genetics", "ecology", "cell", "evolution")),
    Domain(9, "medicine-health-education", "Medicine & Health Education", ("medical", "medicine", "health", "symptom", "clinical", "nutrition")),
    Domain(10, "computer-science", "Computer Science", ("algorithm", "data structure", "compiler", "programming language", "complexity")),
    Domain(11, "software-engineering", "Software Engineering", ("software", "debug", "bug", "code", "api", "next.js", "react", "testing", "refactor")),
    Domain(12, "systems-engineering", "Systems Engineering", ("systems engineering", "distributed system", "architecture", "reliability", "scalability")),
    Domain(13, "cybersecurity", "Cybersecurity", ("security", "vulnerability", "penetration test", "threat", "authentication", "authorization", "reverse engineering", "binary analysis", "protocol analysis", "firmware analysis")),
    Domain(14, "ai-machine-learning", "AI & Machine Learning", ("artificial intelligence", "machine learning", "llm", "model", "prompt", "embedding", "prompt crawler", "prompt corpus", "prompt evaluation")),
    Domain(15, "agent-intelligence", "Agent Intelligence", ("agent", "tool calling", "orchestration", "multi-agent", "autonomous workflow", "antigravity", "codex", "cursor", "claude code", "hermes agent", "cognee", "superpowers", "mcp server", "slash command", "agent skills", "plugin adapter", "agent interoperability")),
    Domain(16, "data-intelligence", "Data Intelligence", ("data analysis", "dataset", "sql", "database", "analytics", "visualization")),
    Domain(17, "uiux-design", "UI/UX & Design", ("ui", "ux", "interface", "user experience", "wireframe", "accessibility")),
    Domain(18, "creative-intelligence", "Creative Intelligence", ("creative", "brainstorm", "concept", "story idea", "ideation")),
    Domain(19, "image-visual-arts", "Image & Visual Arts", ("image", "illustration", "logo", "graphic design", "photo", "visual art")),
    Domain(20, "video-animation", "Video & Animation", ("video", "animation", "motion graphics", "storyboard", "remotion")),
    Domain(21, "audio-music", "Audio & Music", ("audio", "music", "sound", "song", "mixing", "mastering")),
    Domain(22, "language-intelligence", "Language Intelligence", ("translation", "linguistics", "language", "grammar", "localization")),
    Domain(23, "writing-literature", "Writing & Literature", ("writing", "rewrite", "editing", "essay", "literature", "copywriting")),
    Domain(24, "education-teaching", "Education & Teaching", ("education", "teaching", "lesson", "curriculum", "tutorial")),
    Domain(25, "research-discovery", "Research & Discovery", ("research", "literature review", "sources", "fact check", "investigation", "prompt crawling", "prompt crawler", "prompt corpus", "public prompt collection")),
    Domain(26, "business-economics", "Business & Economics", ("business", "economics", "market", "finance", "strategy", "pricing")),
    Domain(27, "law-governance-education", "Law & Governance Education", ("law", "legal", "regulation", "compliance", "governance", "policy")),
    Domain(28, "engineering-manufacturing", "Engineering & Manufacturing", ("engineering", "manufacturing", "cad", "mechanical", "electrical")),
    Domain(29, "social-science-humanities", "Social Science & Humanities", ("history", "sociology", "politics", "anthropology", "philosophy")),
    Domain(30, "meta-intelligence", "Meta Intelligence", ("meta evaluation", "quality audit", "benchmark design", "uncertainty", "cross-domain review")),
)

def tokens(value: str) -> tuple[str, ...]:
    return tuple(re.findall(r"[a-z0-9+#]+", value.lower()))


def matched_terms(text: str, domain: Domain) -> tuple[str, ...]:
    words = tokens(text)
    matches = []
    for term in domain.terms:
        phrase = tokens(term)
        width = len(phrase)
        if width and any(words[index:index + width] == phrase
                         for index in range(len(words) - width + 1)):
            matches.append(term)
    return tuple(matches)


def score_domain(text: str, domain: Domain) -> int:
    return 2 * len(matched_terms(text, domain))

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", help="Short task description")
    parser.add_argument("--domain", choices=[d.slug for d in DOMAINS], help="Explicit human-selected domain")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable output")
    args = parser.parse_args()

    ranked = sorted(((score_domain(args.task, d), d) for d in DOMAINS), key=lambda item: (-item[0], item[1].number))
    if args.domain:
        selected = next(d for d in DOMAINS if d.slug == args.domain)
        basis = "explicit human override"
    else:
        selected = ranked[0][1] if ranked[0][0] else next(d for d in DOMAINS if d.number == 1)
        basis = "keyword heuristic" if ranked[0][0] else "no matching terms; general fallback"
    selected_terms = matched_terms(args.task, selected)
    top_score = score_domain(args.task, selected)
    alternatives = [{"domain": d.slug, "title": d.title, "score": s,
                     "matched_terms": list(matched_terms(args.task, d))}
                    for s, d in ranked if d != selected][:3]
    margin = top_score - (alternatives[0]["score"] if alternatives else 0)
    result = {
        "selected": {"domain": selected.slug, "title": selected.title,
                     "playbook": f"PLAYBOOKS/{selected.number:02d}-{selected.slug}.md"},
        "basis": basis,
        "heuristic_score": top_score,
        "matched_terms": list(selected_terms),
        "top_score_margin": margin,
        "ambiguous": not args.domain and top_score > 0 and margin < 2,
        "alternatives": alternatives,
        "loading_plan": ["MASTER/SKILL.md", f"PLAYBOOKS/{selected.number:02d}-{selected.slug}.md",
                         "1-3 relevant specialist sections", "only necessary examples and evidence"],
        "limitations": "Heuristic candidate selection, not semantic understanding or calibrated confidence."
    }
    print(json.dumps(result, indent=2 if args.json else None, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
