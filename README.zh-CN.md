[English](README.md) | 简体中文

<div align="center">

# zh-humanizer

<img src="docs/hero-zh.png" alt="zh-humanizer：中文去 AI 味，改稿前后对照" width="640" />

**让 Claude 写的中文读起来像人写的。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform: Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-blueviolet.svg)](https://claude.com/claude-code)

</div>

---

## 特点

1. **读着顺。** 用准确、平实的书面话写，一句讲一件事，不用比喻、口语腔和自造的缩略词。
2. **不替你编故事。** 没去过的店、没有的朋友、没出处的数字，它都不往文章里加。
3. **只给题目也能写。** 动笔前先查一两个具体事实，文后列出出处。
4. **正式文体照样正式。** 公文、论文、技术文档保留原来的格式、称谓和语气，只删空话。
5. **也能只挑毛病。** 可以只标出哪句有 AI 味、为什么、往哪个方向改，一个字都不动。

---

## 介绍

这是一个 Claude Code skill，用来写中文和改中文。公众号、小红书、知乎回答、邮件、总结、报告都能用。

我试过的几个去 AI 味 skill 主要在换词、删套话。改出来的文章要么还是 AI 的架子，要么为了显得随意，写成满是口语和比喻的散文。我把很多版稿子拿给人读，读者嫌难受的是口语腔、自造的短词、标题式的引导句，还有用逗号串起来的长句。读得下去的，是教科书和说明书那样的写法。开头从读者碰到过的情况说起，一句讲一件事，一段讲一件事，说完就停。

skill 按这些规则写，写完再对照原文或材料查一遍，看有没有多出、少掉或改了意思的地方。法律、医疗这类稿子发出去前仍要自己核对。要求声明使用 AI 的场合，请照常声明。

套路清单的思路综合自 [Humanizer-zh](https://github.com/op7418/Humanizer-zh)、[shuorenhua](https://github.com/MrGeDiao/shuorenhua) 和 [humanizer-chinese](https://github.com/jiji262/humanizer-chinese)，并参考了 [de-ai-writing](https://github.com/makarkee/de-ai-writing)。文字和示例都重新写过。

---

## 展示

一篇讲冬天手机掉电的文章，662 字，由 AI 写成。

```text
你 ❯ 下面这篇 AI 味太重，帮我改。

     冬天在室外掏出手机，刚才还有百分之四十的电，拍两张照片就只剩百分之十几，
     甚至直接关机。很多人以为是电池坏了，其实多半是它“冻着了”。

     手机用的是锂离子电池。……温度一低，电解液变得黏稠，
     锂离子就像在糖浆里游泳，又慢又费劲。
     （后文略）

Claude ❯ 冬天在室外拿出手机，刚才还显示百分之四十的电量，拍两张照片就只剩百分之十几，
     有时甚至直接关机。很多人以为是电池坏了，其实多半是低温造成的。

     手机用的是锂离子电池。电池放电时，锂离子要在内部的电解液里从一极移动到
     另一极。天气暖和时，电解液流动顺畅，锂离子移动得快。温度降低后，电解液
     变得黏稠，锂离子移动变慢，用专业的说法就是电池的内阻变大了。
     （后文略）
```

“冻着了”和“在糖浆里游泳”改成了直接说明。原文“第一、第二、第三、第四”四条招数改成了普通段落。原文的数字和提醒一条没少，也没有加新的内容。

---

## 仓库结构

```text
zh-humanizer/
├── SKILL.md                 # Claude 读的主文件，写明怎么改、怎么写、怎么自查
├── references/
│   └── patterns.md          # 常见 AI 套路，附改法和不该误伤的写法
├── evals/
│   └── evals.json           # 7 道测试题和检查要点
├── docs/
│   ├── hero-en.png          # 英文版首图
│   └── hero-zh.png          # 中文版首图
├── .gitignore               # 不提交缓存和密钥文件
├── LICENSE                  # MIT
├── README.md                # 英文说明
└── README.zh-CN.md          # 本文件
```

---

## 安装

```bash
git clone https://github.com/Zane456/zh-humanizer ~/.claude/skills/zh-humanizer
```

新开一个 Claude Code 会话，说“这段 AI 味太重，帮我改”就能用。只想看问题不想改，就说“先别改，标出哪里像 AI”。

<div align="center">

MIT License © [Zane456](https://github.com/Zane456)

</div>
