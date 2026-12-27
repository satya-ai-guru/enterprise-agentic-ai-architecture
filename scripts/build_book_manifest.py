#!/usr/bin/env python3
"""
Merge parsed manuscripts, Chapter 39, 196 bespoke Knowledge Check questions, and
54 verified multi-cloud (AWS, Azure, GCP) & industry deep-dive resources into:
  - Enriched per-chapter JSON files in public/data/chapters/<slug>.json
  - Unified public/data/manifest.json for the web application & PDF generator
"""
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from chapter_quizzes_part1 import QUIZZES_PART_1
from chapter_quizzes_part2 import QUIZZES_PART_2
from resources_catalog import RESOURCES, pick_resources_for_chapter

REPO_DIR = "/home/antigravity/satya-ai-guru/enterprise-agentic-ai-architecture"
DATA_DIR = os.path.join(REPO_DIR, "public/data")
CH_DIR = os.path.join(DATA_DIR, "chapters")
SCRATCH_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/2f589c62-8a2c-4f5e-9212-497982dff948/scratch"

def main():
    all_quizzes = {**QUIZZES_PART_1, **QUIZZES_PART_2}
    idx = json.load(open(os.path.join(SCRATCH_DIR, "parsed_index.json"), encoding="utf-8"))

    manifest_chapters = []
    all_figures = []
    total_words = 0
    total_questions = 0
    total_figures = 0

    for meta in idx["chapters"]:
        slug = meta["slug"]
        order = meta["order"]
        ch_path = os.path.join(CH_DIR, f"{slug}.json")
        ch = json.load(open(ch_path, encoding="utf-8"))

        quiz = all_quizzes.get(order, [])
        assert len(quiz) >= 4, f"Missing quiz questions for order={order} ({slug})"
        resources = pick_resources_for_chapter(order, max_items=6)

        ch["quiz"] = quiz
        ch["resources"] = resources

        with open(ch_path, "w", encoding="utf-8") as f:
            json.dump(ch, f, ensure_ascii=False)

        total_words += ch["wordCount"]
        total_questions += len(quiz)
        total_figures += len(ch["figures"])

        for fig in ch["figures"]:
            all_figures.append(fig)

        manifest_chapters.append({
            "slug": ch["slug"],
            "order": ch["order"],
            "chapterNumber": ch["chapterNumber"],
            "kind": ch["kind"],
            "label": ch["label"],
            "partId": ch["partId"],
            "partLabel": ch["partLabel"],
            "title": ch["title"],
            "subtitle": ch["subtitle"],
            "wordCount": ch["wordCount"],
            "readingTimeMinutes": ch["readingTimeMinutes"],
            "figureCount": len(ch["figures"]),
            "questionCount": len(quiz),
            "resourceCount": len(resources),
            "learningObjectives": ch["learningObjectives"][:4],
            "summary": ch["summary"],
            "pdfUrl": ch["pdfUrl"],
        })

    manifest = {
        "book": {
            "title": "Enterprise Agentic AI Architecture",
            "subtitle": "Designing, Building, Securing, Monitoring, Evaluating, and Operating Production AI Agents at Enterprise Scale",
            "edition": "Interactive Living Edition · Complete 12-Part Reference",
            "coverArt": "assets/artwork/book-cover-art.webp",
            "heroArt": "assets/artwork/hero-architecture.webp",
            "multiCloudArt": "assets/artwork/multicloud-architecture.webp",
            "repoUrl": "https://github.com/satya-ai-guru/enterprise-agentic-ai-architecture",
            "liveUrl": "https://satya-ai-guru.github.io/enterprise-agentic-ai-architecture/",
            "stats": {
                "chapters": 46,
                "totalDocuments": len(manifest_chapters),
                "parts": 12,
                "words": total_words,
                "figures": total_figures,
                "questions": total_questions,
                "resources": len(RESOURCES),
                "labs": 5,
            },
        },
        "author": {
            "name": "Satya Gunampalli",
            "role": "AI Transformation Leader · Enterprise Program Executive · Author & Architect",
            "organization": "G5 InfoTech",
            "photo": "brand/satya-gunampalli.jpg",
            "logo": "brand/g5infotech-logo.png",
            "bio": "Enterprise AI Transformation Leader, Technical Program Executive, and author of multiple interactive engineering and strategy books on AI systems, agentic architectures, and AI-native organizations.",
            "portfolioUrl": "https://satya-ai-guru.github.io/profile/",
            "githubUrl": "https://github.com/satya-ai-guru",
            "email": "satya@G5infotech.com",
        },
        "parts": idx["parts"],
        "chapters": manifest_chapters,
        "resources": RESOURCES,
        "figures": all_figures,
    }

    with open(os.path.join(DATA_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False)

    print(
        f"Manifest built successfully!\n"
        f"  Documents: {len(manifest_chapters)} (46 chapters + Preface + Blueprint + Master Reference)\n"
        f"  Total words: {total_words:,}\n"
        f"  Total figures: {total_figures}\n"
        f"  Total quiz questions: {total_questions}\n"
        f"  Verified multi-cloud & industry resources: {len(RESOURCES)}"
    )

if __name__ == "__main__":
    main()
