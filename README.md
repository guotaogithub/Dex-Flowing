# 🧭 Dex-Flowing

> **可视化项目架构，先改图再写代码。**
> 一个 Codex Skill，将软件开发建模为 markmap 思维导图 + 7 阶段状态机。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## 这是什么？

**Dex-Flowing** 让 Codex 以**任务**为单位管理整个开发流程，每个任务独立走完整状态循环：

```
UNDERSTANDING → REQUIREMENTS → DESIGN → PLAN → EXECUTE → VERIFY → COMPLETE
     🔍             📝            🏗️        📋        🚀         ✅         🎉
```

大任务自动拆分为子任务，每个子任务同样走完整循环。

**核心原则**：思维导图 = 你与 AI 之间的唯一"合同"。不看代码就能掌控全局。

---

## 为什么需要它？

| 痛点 | Dex-Flowing 如何解决 |
|------|------------------|
| AI 写了一堆代码，不知道做到哪了 | 思维导图实时显示每个模块状态 🟡✅ |
| 架构在脑子里，改着改着就跑偏了 | 架构图始终可见，偏离立即发现 |
| 看代码才能理解项目结构 | Markdown 数据源 + 可视化导图，零代码理解 |
| 多人/多会话协作混乱 | `dex-flowing.md` 可 git 版本控制 |
| 中途加需求不知道怎么排优先级 | 自动列出未完成任务，让用户决定执行顺序 |
| 不知道还有多少没做完 | 📊 统计面板实时显示进度 |

---

## 快速开始

### 安装

```bash
cp -r Dex-Flowing ~/.codex/skills/dex-flowing
```

### 使用

在 Codex 中说：

```
用 dex-flowing 管理一个新项目，我要做一个 XXX
```

Codex 会：
1. 问你是**新建项目**还是**分析存量项目**（存量项目自动识别已有模块，填充导图）
2. 理解需求 → 生成架构导图 → 启动 Web 查看器让你确认
3. 每次修改前先确定当前任务、更新导图 🟡 → 写代码 → 标记完成 ✅
4. 中途加需求时自动列出未完成任务，让你排执行顺序

---

## 数据流

```
dex-flowing.md  ⭐ 唯一数据源（人类可读、可手改、git diff 友好）
     │
     ├── update.py  直接修改 .md 文件（节点、状态、阶段、plan）
     │
     ▼  render.py
     ├── dex-flowing.md    (规范同步)
     └── dex-flowing.html  (markmap 思维导图)
                              │
                         serve.py → 🌐 浏览器
```

> `.md` 是唯一真相源，plan 和 descriptions 以 HTML 注释形式存储。

---

## 文件结构

```
dex-flowing/
├── SKILL.md                # Codex Skill 主指令
├── README.md               # 本文件
├── LICENSE                 # MIT
├── agents/
│   └── openai.yaml         # Codex UI 元数据
├── assets/
│   └── viewer.html         # markmap 查看器模板
├── references/             # 各阶段指令 + 命令参考
│   ├── init.md             # 初始化（新建/存量双路径）
│   ├── understanding.md    # 理解需求 + 中途重入 + 任务排序
│   ├── requirements.md     # 需求列表 + 大需求拆分
│   ├── designing.md        # 架构设计
│   ├── planning.md         # 任务规划（每步 2-5 分钟）
│   ├── executing.md        # TDD 执行
│   ├── verifying.md        # 验证
│   ├── complete.md         # 完成
│   └── commands.md         # CLI 命令速查
├── zh-reference/           # 中文翻译参考（仅供人类查阅）
└── scripts/
    ├── init.py             # 创建 dex-flowing.md
    ├── update.py           # 更新节点/状态/阶段/plan
    ├── render.py           # .md → markmap HTML
    ├── serve.py            # 浏览器打开
    └── parse_md.py         # 解析 .md 为结构化数据
```

---

## 思维导图查看器

基于 [markmap](https://github.com/markmap/markmap)（12.8k ⭐）渲染：

- 🖱 **滚轮缩放** + **拖拽平移** + **点击折叠/展开**
- 🌓 **亮色/暗色**一键切换，偏好自动保存
- 📊 项目统计面板（各状态模块数量）
- ⌨ 键盘快捷键 `Ctrl+/-` 缩放，`Ctrl+0` 重置

---

## 状态文件格式 (`dex-flowing.md`)

```markdown
# 📦 在线笔记应用

*状态: 🔍 understanding*
*当前: user-auth*

## ⬜ user-auth

### ✅ auth-module

### 🟡 login-flow
```

元数据以 HTML 注释存储：

```html
<!--dex-flowing-plan
[{"task":"实现注册接口","component":"register","order":1}]
-->
<!--dex-flowing-desc
{"user-auth":"JWT based authentication"}
-->
```

---

## 状态标记

| 图标 | 状态 | 含义 |
|------|------|------|
| ⬜ | pending | 尚未开始 |
| 🟡 | in_progress | 正在实现中 |
| ✅ | done | 已完成 |
| 🚫 | blocked | 遇到阻塞 |
| ⚠️ | question | 待讨论/存疑 |

---

## 灵感来源

- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent 状态图编排
- [Superpowers](https://github.com/obra/superpowers) — AI 开发流程方法论
- [markmap](https://github.com/markmap/markmap) — Markdown → 思维导图

---

## License

MIT © 2026
