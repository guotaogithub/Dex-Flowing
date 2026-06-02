# 🧭 Dex-Flowing

> **可视化项目架构，先改图再写代码。**  
> 一个 Codex Skill，将软件项目管理建模为 markmap 思维导图 + 状态机。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## 这是什么？

**Dex-Flowing** 让你在 Codex 中用思维导图管理整个软件开发流程：

```
你的需求
  │
  ▼
🧠 brainstorm ──→ 理解需求，生成架构导图
  │
  ▼
📋 plan ──→ 确认架构，制定实现计划
  │
  ▼
🚀 execute ──→ 先改图(🟡) → 写代码 → 标记完成(✅)
  │
  ▼
🎉 complete ──→ 全部完成
```

**核心原则**：思维导图 = 你与 AI 之间的唯一"合同"。不看代码就能掌控全局。

---

## 为什么需要它？

| 痛点 | Dex-Flowing 如何解决 |
|------|------------------|
| AI 写了一堆代码，不知道做到哪了 | 思维导图实时显示每个模块状态 🟡🟢 |
| 架构在脑子里，改着改着就跑偏了 | 架构图始终可见，偏离立即发现 |
| 看代码才能理解项目结构 | Markdown 数据源 + 可视化导图，零代码理解 |
| 多人/多会话协作混乱 | `dex-flowing.md` 可 git 版本控制 |
| 不知道还有多少没做完 | 📊 统计面板：3/12 完成 (25%) |

---

## 快速开始

### 安装

将 `dex-flowing/` 放入 Codex skills 目录：

```bash
cp -r dex-flowing ~/.codex/skills/dex-flowing
```

### 使用

在 Codex 中直接说：

```
用 dex-flowing 管理一个新项目，我要做一个 XXX
```

Codex 会：
1. 理解需求 → 生成架构导图
2. 启动 Web 查看器让你在浏览器确认
3. 每次修改前先更新导图 🟡 → 写代码 → 更新导图 ✅
4. 你随时在浏览器里查看进度，支持缩放拖拽

---

## 数据流（双格式存储）

```
dex-flowing.md  ⭐ 主数据源（人类可读、可手改、git diff 友好）
     │
     ├── update.py  直接修改 .md 文件
     │
     ▼  render.py
     ├── dex-flowing.md    (同步更新)
     ├── dex-flowing.json  (辅助元数据: plan/时间戳/描述)
     └── dex-flowing.html  (markmap 思维导图)
                              │
                         serve.py → 🌐 浏览器
```

> `.md` 是组件树的唯一真相源，`.json` 只存不适合放 Markdown 的字段。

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
├── references/
│   └── workflow.md         # 命令速查手册
└── scripts/
    ├── init.py             # 初始化项目状态
    ├── update.py           # 更新节点/状态
    ├── render.py           # JSON → MD + HTML
    └── serve.py            # HTTP 服务器
```

---

## 思维导图查看器

基于 [markmap](https://github.com/markmap/markmap)（12.8k ⭐）渲染：

- 🖱 **滚轮缩放** + **拖拽平移** + **点击折叠/展开**
- 🌓 **亮色/暗色**一键切换，偏好自动保存
- 📊 项目统计面板（各状态模块数量）
- ⌨ 键盘快捷键 `Ctrl+/-` 缩放，`Ctrl+0` 重置

---

## 项目状态文件格式 (`dex-flowing.json`)

```json
{
  "$schema": "dex-flowing/v1",
  "project_name": "在线笔记应用",
  "phase": "execute",
  "components": [
    {
      "id": "user-auth",
      "name": "用户认证模块",
      "status": "in_progress",
      "description": "JWT based auth",
      "children": [
        {"id": "register", "name": "注册", "status": "done"},
        {"id": "login", "name": "登录", "status": "done"}
      ]
    }
  ],
  "plan": [
    {"task": "实现注册接口", "component": "register", "order": 1}
  ],
  "current_component": "user-auth"
}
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
- [LLMAgentR](https://github.com/knowusuboaky/LLMAgentR) — R 语言 StateGraph 实现
- [markmap](https://github.com/markmap/markmap) — Markdown → 思维导图

---

## License

MIT © 2026
