# Inbox replay · 客服短文本标注

[16 input rows](messages.csv) → [review sheet](review.csv) · Run `python3 triage.py` to check every label and action and regenerate the sheet.

Thread 1 asks for a quote after requesting a person. The new message is still about pricing, but the action is **hold**. Replaying the same event gives **skip**. An opt-out or support problem also pauses future drafts in that thread. A reused event ID with different content goes to manual review.

| 标签 | 判定及处理 |
|---|---|
| pricing / greeting | 明确询价或问候。未暂停的会话只生成草稿标记 |
| human / support | 转人工或售后问题，移交并暂停自动跟进 |
| opt_out | 明确拒绝联系，标为禁止触达 |
| retry / conflict | 相同事件号同内容跳过，内容或会话变化则复核 |
| review | 未匹配到规则的原文，含否定或多意图示例，交复核 |

“转人工”和“不用转人工”分开处理。第 13、14、16 行需要复核。原文和行号保留，导入表格时把行号列设为文本。

Synthetic, AI-assisted practice data. This is an exact phrase table, not a trained classifier. Only use the included fixtures. State lasts one run, with unique event IDs assumed across threads. No WhatsApp, n8n or CRM connection and no messages sent. A live integration needs durable state and a fresh consent check before delivery.
