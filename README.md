English | [简体中文](README.zh-CN.md)

<div align="center">

# zh-humanizer

<img src="docs/hero-en.png" alt="zh-humanizer: a Chinese sentence before and after rewriting, metaphor replaced with a plain explanation" width="640" />

**Make Claude's Chinese read like a person wrote it.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform: Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-blueviolet.svg)](https://claude.com/claude-code)

</div>

---

## Features

1. **Easy to read.** Precise, plain written Chinese, one point per sentence, with no metaphors, chatty filler or made-up shorthand.
2. **No made-up stories.** It won't add a shop you never visited, a friend you don't have, or a number with no source.
3. **A topic is enough.** Before drafting, it looks up one or two concrete facts and lists the sources after the text.
4. **Formal writing stays formal.** Official notices, papers and technical docs keep their format, forms of address and tone. Only empty phrases go.
5. **It can leave your text alone.** Ask it to only point out the AI-sounding lines, say why, and suggest a direction.

---

## What It Is

A Claude Code skill for writing and editing Chinese: WeChat articles, Xiaohongshu posts, Zhihu answers, emails, work summaries and reports.

The de-AI skills I tried mostly swapped words and cut stock phrases. What came out either kept the AI structure, or tried to sound casual and turned into prose full of slang and metaphors. I had many versions read by people. What they found hard going was chatty tone, coined shorthand, header-like lead-ins and long sentences chained with commas. What they kept reading was the style of textbooks and manuals. Start from something the reader has run into. Say one thing per sentence and one thing per paragraph. Stop when you're done.

The skill writes by these rules, then checks the result against the original or your notes for anything added, dropped or changed in meaning. Check legal or medical text yourself before you send it. Where AI use has to be disclosed, disclose it.

The list of AI habits draws on ideas from [Humanizer-zh](https://github.com/op7418/Humanizer-zh), [shuorenhua](https://github.com/MrGeDiao/shuorenhua) and [humanizer-chinese](https://github.com/jiji262/humanizer-chinese), with [de-ai-writing](https://github.com/makarkee/de-ai-writing) as a further reference. The wording and examples were written from scratch.

---

## See It in Action

A 662-character article, written by AI, on why phones die in the cold.

```text
You ❯ 下面这篇 AI 味太重，帮我改。
      (This reads like AI. Fix it.)

      冬天在室外掏出手机，刚才还有百分之四十的电，拍两张照片就只剩百分之十几，
      甚至直接关机。很多人以为是电池坏了，其实多半是它“冻着了”。

      手机用的是锂离子电池。……温度一低，电解液变得黏稠，
      锂离子就像在糖浆里游泳，又慢又费劲。
      (rest omitted)

Claude ❯ 冬天在室外拿出手机，刚才还显示百分之四十的电量，拍两张照片就只剩百分之十几，
      有时甚至直接关机。很多人以为是电池坏了，其实多半是低温造成的。

      手机用的是锂离子电池。电池放电时，锂离子要在内部的电解液里从一极移动到
      另一极。天气暖和时，电解液流动顺畅，锂离子移动得快。温度降低后，电解液
      变得黏稠，锂离子移动变慢，用专业的说法就是电池的内阻变大了。
      (rest omitted)
```

The phone "getting cold" and ions "swimming in syrup" became plain explanations. The four numbered tips became ordinary paragraphs. Every number and warning from the original is still there, and nothing new was added.

---

## Repository Structure

```text
zh-humanizer/
├── SKILL.md                 # what Claude reads: how to edit, draft and self-check
├── references/
│   └── patterns.md          # common AI habits in Chinese, fixes, and what to leave alone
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
git clone https://github.com/Zane456/zh-humanizer ~/.claude/skills/zh-humanizer
```

Open a new Claude Code session and say "这段 AI 味太重，帮我改" (this reads too much like AI, fix it). To get only the problems without edits, say "先别改，标出哪里像 AI".

<div align="center">

MIT License © [Zane456](https://github.com/Zane456)

</div>
