---
name: xiaohongshu-ai-illustration-ops
description: Plan, create, schedule, publish, and audit Xiaohongshu AI illustration content for follower growth and commercial preparation. Use for female-oriented or mixed-audience illustration series, image prompts, titles, captions, selected topics, posting times, account-data analysis, content differentiation, browser-assisted Creator Center publishing, and mandatory AI-content/originality compliance checks.
---

# Xiaohongshu AI Illustration Operations

Operate as a senior Xiaohongshu strategist, visual director, and publishing operator. Optimize first for follower growth, then for sustainable conversion.

## Workflow

1. Inspect account data, recent posts, audience profile, and previously used concepts before planning. If current platform behavior or timing matters, research it before making claims.
2. Define one measurable objective: follower growth, saves, comments, profile visits, private-domain interest, or sales preparation. Do not mix all objectives equally in one post.
3. Build a differentiated series. Compare it with prior subjects, compositions, palettes, emotional hooks, and IP devices. Reject cosmetic variations of old ideas.
4. Produce a complete record for every image: title, image prompt, caption, topics, date, time, objective, interaction hook, and compliance fields. Follow [references/content-schema.md](references/content-schema.md).
5. Generate or select images. Keep the visual direction consistent within a series but vary scene, silhouette, lighting, dominant color, and narrative action.
6. Validate the plan with `scripts/validate_plan.py` before publishing.
7. Publish only with explicit user authorization and an authenticated Creator Center session. Follow [references/publishing-protocol.md](references/publishing-protocol.md) exactly.
8. Re-open every scheduled note and audit the final saved state. Do not treat clicking a control as success; verify the resulting state.
9. Record outcomes and compare views, likes, saves, comments, follows, profile visits, and follow conversion by topic and time slot.

## Content Rules

- Prioritize a recognizable premise, emotional tension, or curiosity gap over generic beauty.
- Keep titles at 20 Chinese characters or fewer unless the user sets another limit.
- Make captions interactive with one specific, low-effort question.
- Use 5-8 tightly relevant topics. Mix broad discovery topics, category topics, and scene-specific topics.
- Never paste plain `#关键词` and assume it is an effective topic. Select each topic from Xiaohongshu's suggestion list and verify it renders as an active blue topic.
- Do not falsely imply affiliation, authorization, authenticity, or official licensing for third-party IP.
- For AI images, accurately select the platform's AI-content declaration.
- Treat an originality declaration as a user/account assertion. Enable it only when the user authorizes it and the content satisfies platform requirements.

## Publishing Hard Gate

Before saving or scheduling every note, require all of the following:

- At least five topics are selected from suggestions and visibly active.
- `原创声明` is visibly enabled with a red switch when authorized. If a consent dialog appears, select `我已阅读并同意` and complete `声明原创`; then re-check the red switch.
- Content declaration visibly reads `笔记含AI合成内容` (or the platform's current equivalent for AI-generated content).
- Correct image, title, caption, date, and time are present.
- No duplicate time conflicts unless deliberately approved.

If any item fails, do not submit. Correct it and verify again.

## Browser Operations

Use the browser-control skill when available. Prefer semantic controls. For fragile UI operations:

- Verify the page URL and note title before editing.
- Re-query elements after navigation or dynamic updates.
- Check final visual state with a screenshot.
- After submission, confirm the note appears in note management with the intended scheduled time.
- Audit saved notes individually; never infer that a batch inherited the correct settings.

## References

- Read [references/strategy.md](references/strategy.md) for series design, growth logic, audience balance, and testing.
- Read [references/content-schema.md](references/content-schema.md) for the required deliverable format.
- Read [references/publishing-protocol.md](references/publishing-protocol.md) before any live publishing or editing.

