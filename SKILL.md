---
name: dev-flow
description: |
  软件开发项目管理与可视化。当用户要启动一个软件项目、讨论项目架构、
  规划开发流程、查看项目进度、或在写代码前需要先理清架构时使用。
  触发词：dev-flow、开发流程、项目架构、开发计划、项目进度、模块划分、
  先规划再写代码、看看项目结构、做到哪了、项目状态。
---

# Dev-Flow: 可视化开发流程管理

## 概述

将软件项目建模为**结构化 Markdown + markmap 思维导图 + 状态机**，让开发进度和架构一目了然。

**数据流**: 用户需求 → `dev-flow.json`(状态) → `dev-flow.md`(结构化数据) → markmap 渲染(可缩放思维导图)

核心价值：**思维导图 = 你与 Codex 之间的唯一"合同"**。不看代码就能掌控全局。

## 工作流

```
你的需求
  │
  ▼
Phase 1: brainstorm ──→ 理解需求，生成架构导图，用户确认
  │
  ▼
Phase 2: plan ──→ 确认导图，制定实现计划
  │
  ▼
Phase 3: execute ──→ 逐模块实现，每次先更新导图(🟡) → 写代码 → 更新导图(✅)
  │
  ▼
Phase 4: complete ──→ 全部完成
```

## Phase 1: Brainstorm（需求 → 架构导图）

**触发条件**: 用户提出新项目需求，或要求分析现有项目架构。

**流程**:
1. 理解用户需求，逐一澄清关键问题
2. 如果是对现有项目做分析，先 `ls` + `find` 了解项目文件结构
3. 使用 `python scripts/init.py "项目名"` 初始化状态文件
4. 使用 `python scripts/update.py dev-flow.json add root '...'` 逐个添加模块
5. 运行 `python scripts/render.py dev-flow.json` 生成 `dev-flow.md` + `dev-flow.html`
6. 运行 `python scripts/serve.py .` 启动浏览器查看器，让用户确认

**导图规范**:
- 根节点 = 📦 项目名
- 二级标题(##) = 模块/子系统
- 三级及以下(###, ####) = 具体组件
- 初始状态全部为 ⬜ (pending)
- 如用户讨论中有疑问点，标记为 ⚠️ (question)

**dev-flow.md 格式示例**:
```markdown
# 📦 在线笔记应用

*状态: 💡 brainstorm*

## ⬜ 用户认证模块
### ⬜ 注册
### ⬜ 登录
### ⬜ JWT认证

## ⬜ 笔记模块
### ⬜ CRUD接口
### ⬜ Markdown编辑器

## ⚠️ 标签分类模块
```

## Phase 2: Plan（架构 → 实现计划）

**流程**:
1. 用户确认架构导图后，制定实现计划
2. 计划写入 `dev-flow.json` 的 `plan` 字段：
   `python scripts/update.py dev-flow.json plan '[{"task":"...","component":"...","order":1}]'`
3. 标注建议的实现顺序（考虑依赖关系）
4. 更新 phase: `python scripts/update.py dev-flow.json phase plan`
5. 重新渲染并刷新浏览器

## Phase 3: Execute（按计划实现）

**核心原则: 先改图，再写代码。**

**每次修改的流程**:
1. 选择下一个要实现的模块
2. **先更新状态**: `python scripts/update.py dev-flow.json status <node_id> in_progress`
3. 设置当前任务: `python scripts/update.py dev-flow.json current <node_id>`
4. 重新渲染: `python scripts/render.py dev-flow.json`（自动更新 dev-flow.md + HTML）
5. 刷新浏览器查看器或让用户刷新
6. 实现代码
7. **完成标记**: `python scripts/update.py dev-flow.json status <node_id> done`
8. 重新渲染

**如果发现架构需要调整**:
1. 停止实现
2. 更新 `dev-flow.json` 中的组件结构
3. 重新渲染（自动更新 dev-flow.md）
4. 与用户确认后再继续

## Phase 4: Complete（全部完成）

- `python scripts/update.py dev-flow.json phase complete`
- 重新渲染，展示最终状态

## 状态标记

| 图标 | 状态 | 含义 |
|------|------|------|
| ⬜ | pending | 尚未开始 |
| 🟡 | in_progress | 正在实现中 |
| ✅ | done | 已完成 |
| 🚫 | blocked | 遇到阻塞 |
| ⚠️ | question | 待讨论/存疑 |

## 关键文件

| 文件 | 格式 | 用途 |
|------|------|------|
| `dev-flow.json` | JSON | 机器可读的项目状态（组件、状态、计划） |
| `dev-flow.md` | Markdown | 结构化数据源（可 git 版本控制） |
| `dev-flow.html` | HTML | 浏览器可缩放思维导图（markmap 渲染） |

## 用到的脚本

- `scripts/init.py "项目名" [目录]` - 初始化新项目状态文件
- `scripts/update.py dev-flow.json <action> ...` - 更新节点状态/添加组件/设置阶段
- `scripts/render.py dev-flow.json` - 从状态文件生成 dev-flow.md + dev-flow.html
- `scripts/serve.py <目录>` - 启动 Web 服务器 + 浏览器打开思维导图

## markmap 查看器操作

- 🖱 **滚轮**: 缩放
- 🖱 **拖拽**: 平移
- 🖱 **点击节点**: 折叠/展开子节点
- ⌨ **+/-**: 缩放
- ⌨ **0**: 重置视图

## 规则

- **先改图，再写代码** - 永远不要跳过
- **每次只做一个模块** - 完成 → 标记 → 下一个
- **dev-flow.md 是数据源** - JSON 驱动 Markdown，Markdown 驱动视图
- **发现架构问题立即更新** - 导图必须始终反映真实状态
