# Skill Thêm Giải Ngữ cho văn bản

A Claude Code skill that annotates English words/phrases embedded in Vietnamese text with an inline Vietnamese gloss in parentheses — without altering the original content in any other way.

**Example**

Input:
> Tuần này team mình cần review lại toàn bộ backlog, ưu tiên fix các bug ảnh hưởng đến performance trước khi release version mới.

Output:
> Tuần này team (đội nhóm) mình cần review (rà soát) lại toàn bộ backlog (danh sách công việc tồn đọng), ưu tiên fix (sửa) các bug (lỗi) ảnh hưởng đến performance (hiệu năng) trước khi release (phát hành) version (phiên bản) mới.

## Install

Copy this repo into your Claude Code skills directory:

```bash
git clone https://github.com/CVAVI/them-giai-ngu-cho-van-ban.git ~/.claude/skills/them-giai-ngu-cho-van-ban
```

(Drop the `workspace/` folder if you only want the skill itself — it contains eval fixtures and benchmark results from development, not part of the skill.)

## What's inside

- `SKILL.md` — the skill definition and annotation rules
- `scripts/annotate_docx.py` — extract/write paragraph text for `.docx` files (requires `python-docx`)
- `evals/evals.json` — test prompts used to evaluate the skill
- `workspace/` — eval fixtures, per-run outputs, grading, and benchmark results from the [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) evaluation loop used to build this skill

## Built with

Created with [anthropics/skills' skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator).
