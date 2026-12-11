---
name: book-enrichment-topic-web
description: >-
  Audit a textbook or reference book in ME REVIEW/SOURCES/ against TOPIC OUTLINE.md
  and Topic Web Roadmap.md to grow the Topic Web, identify reading-pack enrichments,
  and locate extractable exercises, writing to ME REVIEW/GEMINI-OUT/enrichment/<batch-id>/.
---

# Book Enrichment & Self-Evolving Topic Web (Gemini Chat)

Use this skill for textbook audits in `ME REVIEW/SOURCES/` (or legacy `GEMINI-READING-PACKS-BUNDLE/04-SOURCES/`).

## Reference Files on Google Drive (`ME REVIEW/`)
- `ME REVIEW/READINGS/Topic Web Roadmap.md`
- `ME REVIEW/QBANK/TOPIC OUTLINE.md`
- `ME REVIEW/QBANK/TOPIC WEB.md`
- Relevant course folder(s) in `ME REVIEW/READINGS/`

## What to Do
1. **Map the book's structure:** Read the Table of Contents and chapter summaries/headings (with page numbers).
2. **Self-Evolving Topic Web (new topics/subtopics):**
   - Compare the book's chapters against `Topic Web Roadmap.md` and `TOPIC OUTLINE.md`.
   - List any important ME board-exam or undergrad-curriculum topics covered in depth by this book that are **missing** from the current Topic Web.
   - Propose ready-to-paste `TOPIC WEB.md` lines in the exact format:
     `- <Course> | <New Plain-Title Topic> | needs: <Existing Pack Title 1>, <Existing Pack Title 2>`
3. **Reading-Pack Enrichment (existing packs):**
   - For topics that already have a reading pack in `ME REVIEW/READINGS/`, identify specific chapters/pages in this book that offer deeper physical intuition, better derivations, reference tables/charts, or stronger worked examples not yet in the current pack.
   - Give exact chapter/page ranges and what to add.
4. **Extractable Practice / Exercise Sets:**
   - Note whether the book has chapter-end problems **with printed answers** worth routing to `source-extraction-and-verify` later (list exact chapter/page ranges and approximate item count). Remember: textbook worked examples go into reading packs, never into bank cards.

## Output Format (`ME REVIEW/GEMINI-OUT/enrichment/<batch-id>/`)
Write `ME REVIEW/GEMINI-OUT/enrichment/<batch-id>/enrichment-report.md` with sections:
1. Book Metadata & Chapter Map
2. Proposed New Topic Web Nodes (`TOPIC WEB.md` format)
3. Enrichment Opportunities for Existing Reading Packs
4. Extractable Exercise Sets (with printed answers)
5. Handoff line: `Ready for QBANK REMOTE: Pull and process ME REVIEW/GEMINI-OUT/enrichment/<batch-id>/.`
