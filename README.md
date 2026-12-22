English | [简体中文](README.zh-CN.md)

<div align="center">

# zhuque-humanizer

<img src="docs/hero-en.png" alt="zhuque-humanizer: Chinese text before and after rewriting, scored by the Tencent Zhuque AI detector" width="640" />

**Make Claude's Chinese read like a person wrote it, and check the result with a real detector.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform: Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-blueviolet.svg)](https://claude.com/claude-code)
[![Python: 3](https://img.shields.io/badge/Python-3-blue.svg)](scripts/zhuque.py)

</div>

---

## Features

1. **Ask once.** If a draft fails the detector, it rewrites the draft itself, up to four rounds.
2. **Scores come from a real detector.** Results are from Tencent Zhuque. If the text didn't pass, it says so.
3. **No made-up stories.** It won't add a shop you never visited, a friend you don't have, or a number with no source.
4. **Formal writing stays formal.** Payment demands, court defenses and survey reports keep their format and forms of address.
5. **It can leave your text alone.** Ask it to only point out the AI-sounding lines, or to only run the score.

---

## What It Is

A Claude Code skill for writing and editing Chinese: WeChat articles, Xiaohongshu posts, Zhihu answers, emails, work summaries and reports.

I built it because the skills I tried mostly swapped words and cut stock phrases, and Zhuque still flagged the output as AI. What worked in my tests was changing how the piece is told. Lead with the thing you most want to say. Spend words on what matters, give the rest half a sentence, and don't sum up at the end of each paragraph.

On December 20, 2026 I ran it 35 times on 31 topics, with Claude Opus 5.5 doing the writing. 27 first drafts scored 100% human. The other 8 got there after it rewrote them. Zhuque changes over time, so this is a record, not a guarantee. A score also says nothing about accuracy: check legal or medical text yourself before you send it. Where AI use has to be disclosed, disclose it.

Your text goes to Tencent Cloud only when you ask for a Zhuque check.

The list of AI habits draws on ideas from [Humanizer-zh](https://github.com/op7418/Humanizer-zh), [shuorenhua](https://github.com/MrGeDiao/shuorenhua) and [humanizer-chinese](https://github.com/jiji262/humanizer-chinese), with [de-ai-writing](https://github.com/makarkee/de-ai-writing) as a further reference. The wording and examples were written from scratch.

---

## See It in Action

A 662-character article on why phones die in the cold. Zhuque called it 100% AI.

```text
You ❯ 下面这篇 AI 味太重，帮我改，要过朱雀。
      (This reads like AI. Fix it, and make it pass Zhuque.)

      冬天在室外掏出手机，刚才还有百分之四十的电，拍两张照片就只剩百分之十几，
      甚至直接关机。很多人以为是电池坏了，其实多半是它“冻着了”。
      (middle omitted)
      第三，别急着充电。手机冻得冰凉时，先让它在室内慢慢回到常温再充。
      低温充电容易损伤电池，而且这种损伤是不可逆的。

Claude ❯ 冬天手机在外头冻关机了，回家别急着插充电器。机身还冰凉的时候充电容易伤电池，
      这个伤是养不回来的，放屋里等它自己慢慢缓到常温再充，而且缓一阵再开机，
      电量往往自己就回来一些了。
      (rest omitted)

      朱雀最后一次测的结果是人工 100%
      (Final Zhuque result: 100% human)
```

The original left the charging advice as tip number three. The rewrite opens with it. The first attempt failed, and the skill rewrote it without asking anyone.

---

## Repository Structure

```text
zhuque-humanizer/
├── SKILL.md                 # what Claude reads: how to edit, draft and test
├── references/
│   └── patterns.md          # common AI habits in Chinese, fixes, and what to leave alone
├── scripts/
│   └── zhuque.py            # sends text to the Zhuque API, prints ratios and per-segment results
├── evals/
│   └── evals.json           # 7 test prompts with checks
├── docs/
│   ├── hero-en.png          # banner for this README
│   └── hero-zh.png          # banner for the Chinese README
├── .gitignore               # keeps caches and key files out of git
├── LICENSE                  # MIT
├── README.md                # this file
└── README.zh-CN.md          # Chinese README
```

---

## Install

```bash
git clone https://github.com/Zane456/zhuque-humanizer ~/.claude/skills/zhuque-humanizer
```

Open a new Claude Code session and say "这段 AI 味太重，帮我改".

The Zhuque check is optional. It needs Python 3 and your own key:

1. Create an API key in the [Tencent Cloud EdgeOne Makers console](https://console.cloud.tencent.com/edgeone/makers?tab=models&subTab=apikey).
2. Save it as `~/.claude/secrets/zhuque.key`, or set `ZHUQUE_API_KEY`.
3. Say "写一篇……，要过朱雀" to write and pass, or "朱雀测一下这段" to only get a score.

When I tested, 500,000 tokens a month were free, and a 500-character article used about 900. See the [Tencent Cloud docs](https://cloud.tencent.com/document/product/1552/137539) for current limits and prices.

<div align="center">

MIT License © [Zane456](https://github.com/Zane456)

</div>
