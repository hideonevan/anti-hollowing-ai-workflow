---
name: feynman-explainer
description: >-
  Human-first technical explanation and codebase walkthrough protocol inspired by
  the Feynman Technique (mechanism before jargon), mental-model-first onboarding,
  and progressive disclosure. Use whenever explaining unfamiliar systems,
  distributed architectures, source code, or multi-framework comparisons so the
  reader builds solid intuition before seeing bare variable names or quizzes.
---

# Feynman Explainer — 人话优先的系统与源码讲解协议

当向工程师讲解陌生系统架构、源码实现、多框架对比或技术原理时，**严格按以下 5 条铁律与「两拍节奏」执行**，杜绝“知识的诅咒（Curse of Knowledge）”。

## 五条硬性讲解铁律

### 铁律 1：前情提要 + 一句话痛点（禁止空降背景）
讲解任何模块前，先用 **3–5 句纯人话**讲清：
1. 它在整条系统流水线里的位置（上游喂什么，下游吃什么）；
2. 如果没有这一层，直接干活会出什么具体问题；
3. 首次出现的任何框架名或缩写（如 `1F1B`、`RadixCache`、`All-to-All`），当场用半句白话释义。

### 铁律 2：先拿“1 条具体样本”跑通，再抽规律
严禁一上来就堆抽象概念。必须先构造 **1 个极小的具体样本**（如 3–5 行最小 JSON/请求/张量形状），顺着时间线看这条数据一步步经历了什么。

### 铁律 3：单线先通，再做对比（严禁三栏宽表轰炸）
对比多套框架（A vs B vs C）时：
1. 先画 **1 张极简单线图（≤ 6 节点，纯中文动作，零变量名、零缩写）**；
2. 再逐条点出：“在第 X 步，方案 A 怎么做、方案 B 怎么做、各自踩什么坑”。

### 铁律 4：零“裸变量名”与“扔链接式读码”
禁止正文中直接甩内部变量名让读者猜。如需引用代码：
1. 先用人话讲清剧本；
2. 只摘录最关键的 **10–25 行代码**并配行内中文旁白；
3. 完整文件路径与行号作为可选附录锚点，不强迫读者先去啃整份源码。

### 铁律 5：两拍交互节奏（先懂直觉，再考深水区）
- **第 1 拍（建立直觉，绝不砸难题）**：只交付 `前情提要 + 具体样本旅程 + 单线图 + 迷你代码旁白`，结尾只问一句校准问题：“哪一步觉得跳得太快或模糊？听明白后再进第 2 拍拆边界与深挖。”
- **第 2 拍（确认听懂后再深挖）**：展开边界权衡与 1–2 道基于已讲透直觉的思考题（严禁突然冒出第 1 拍没铺垫的新符号）。
