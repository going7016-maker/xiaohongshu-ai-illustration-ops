# Content Record Schema

Use one record per note.

```json
{
  "series": "女生的秘密物件",
  "sequence": 1,
  "objective": "follower_growth",
  "title": "蝴蝶结在午夜醒了",
  "image_prompt": "Complete generation prompt; no omitted style or negative constraints.",
  "caption": "Narrative hook, emotional value, and one concrete question.",
  "topics": ["蝴蝶结", "少女心", "女生插画", "梦幻插画", "AI绘画", "原创插画"],
  "publish_at": "2026-08-15 12:00",
  "topic_selection_verified": false,
  "original_declaration": false,
  "ai_content_declaration": false,
  "status": "planned"
}
```

## Required Output

For every note, present:

1. 发布日期与时间
2. 标题
3. 完整提示词
4. 文案
5. 待选话题
6. 互动目标
7. 发布检查状态

Use `topic_selection_verified`, `original_declaration`, and `ai_content_declaration` only for observed final states. Never prefill them as true during planning.

