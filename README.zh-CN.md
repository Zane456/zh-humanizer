[English](README.md) | 简体中文

<div align="center">

# zhuque-humanizer

<img src="docs/hero-zh.png" alt="zhuque-humanizer：中文去 AI 味，改稿前后的朱雀检测结果" width="640" />

**让 Claude 写的中文读起来像人写的，并用腾讯朱雀实测。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform: Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-blueviolet.svg)](https://claude.com/claude-code)
[![Python: 3](https://img.shields.io/badge/Python-3-blue.svg)](scripts/zhuque.py)

</div>

---

## 特点

1. **说一次就行。** 没过检测它会自己重写，最多四轮，你不用来回催。
2. **用真实分数说话。** 结果来自腾讯朱雀，没过会直接告诉你没过。
3. **不替你编故事。** 没去过的店、没有的朋友、没出处的数字，它都不往文章里加。
4. **正式文体照样能写。** 催款函、答辩状、调研报告都试过，格式和称谓会保留。
5. **也能只挑毛病。** 可以只标出哪句有 AI 味，或者只测分，一个字都不改。

---

## 介绍

这是一个 Claude Code skill，用来写中文和改中文。公众号、小红书、知乎回答、邮件、总结、报告都能用。

我做它，是因为试过的几个去 AI 味 skill 主要在换词、删套话，写出来的文章还是被朱雀判成 AI。实测下来，管用的是改讲法：最想说的放在第一句，重要的多写，次要的一句带过，段尾不总结。

2026 年 12 月 20 日，我用 31 个题目跑了 35 次，写稿的是 Claude Opus 5.5。27 次第一稿就被判为 100% 人工，其余 8 次由它自己重写后也到了 100%。朱雀会更新，这个成绩不保证以后还一样。分数也管不了内容对错，法律、医疗这类稿子发出去前要自己核对。要求声明使用 AI 的场合，请照常声明。

只有你要求测朱雀时，文章才会发到腾讯云。

套路清单的思路综合自 [Humanizer-zh](https://github.com/op7418/Humanizer-zh)、[shuorenhua](https://github.com/MrGeDiao/shuorenhua) 和 [humanizer-chinese](https://github.com/jiji262/humanizer-chinese)，并参考了 [de-ai-writing](https://github.com/makarkee/de-ai-writing)。文字和示例都重新写过。

---

## 展示

一篇讲冬天手机掉电的文章，662 字，朱雀判 100% AI。

```text
你 ❯ 下面这篇 AI 味太重，帮我改，要过朱雀。

     冬天在室外掏出手机，刚才还有百分之四十的电，拍两张照片就只剩百分之十几，
     甚至直接关机。很多人以为是电池坏了，其实多半是它“冻着了”。
     （中间略）
     第三，别急着充电。手机冻得冰凉时，先让它在室内慢慢回到常温再充。
     低温充电容易损伤电池，而且这种损伤是不可逆的。

Claude ❯ 冬天手机在外头冻关机了，回家别急着插充电器。机身还冰凉的时候充电容易伤电池，
     这个伤是养不回来的，放屋里等它自己慢慢缓到常温再充，而且缓一阵再开机，
     电量往往自己就回来一些了。
     （后文略）

     朱雀最后一次测的结果是人工 100%
```

原文把充电提醒排在第三条，改后放到了第一句。它第一稿没过，自己重写后才过，中间没有再问人。

---

## 仓库结构

```text
zhuque-humanizer/
├── SKILL.md                 # Claude 读的主文件，写明怎么改、怎么写、怎么测
├── references/
│   └── patterns.md          # 常见 AI 套路，附改法和不该误伤的写法
├── scripts/
│   └── zhuque.py            # 把文章发给朱雀接口，打印比例和每段结果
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
git clone https://github.com/Zane456/zhuque-humanizer ~/.claude/skills/zhuque-humanizer
```

新开一个 Claude Code 会话，说“这段 AI 味太重，帮我改”就能用。

朱雀检测是可选的，需要 Python 3 和你自己的密钥：

1. 在[腾讯云 EdgeOne Makers 控制台](https://console.cloud.tencent.com/edgeone/makers?tab=models&subTab=apikey)建一个 API Key。
2. 把密钥存成 `~/.claude/secrets/zhuque.key`，或设为环境变量 `ZHUQUE_API_KEY`。
3. 说“写一篇……，要过朱雀”，或“朱雀测一下这段”。

我测试时每月有 50 万 token 免费额度，500 字的文章测一次约用 900。最新额度和价格看[腾讯云文档](https://cloud.tencent.com/document/product/1552/137539)。

<div align="center">

MIT License © [Zane456](https://github.com/Zane456)

</div>
