---
name: dev-flow
description: |
  可视化开发流程管理。当用户要启动软件项目、讨论架构、规划开发、
  查看进度、或写代码前需理清架构时使用。融合 Superpowers 流程纪律 +
  LangGraph 状态机 + markmap 可视化思维导图。
  触发词：dev-flow、开发流程、项目架构、开发计划、项目进度、模块划分、
  先规划再写代码、看看项目结构、做到哪了、项目状态。
---

# Dev-Flow: 可视化开发流程管理

融合三大方法论：
- **markmap 思维导图** — 活文档，始终反映项目真实架构和进度
- **Superpowers 流程纪律** — 严格的设计→计划→执行→验证闭环
- **LangGraph 状态机** — 每个阶段有明确的进入/退出条件，不可跳步

---

## 状态机总览

```
[INIT] ──→ [UNDERSTANDING] ──→ [DESIGN] ──→ [PLAN] ──→ [EXECUTE] ──→ [VERIFY] ──→ [COMPLETE]
                │                  │            │            │
                └── 一问一答       └── 用户确认  └── 用户确认  └── 每个任务：
                                                                  1.更新导图🟡
                                                                  2.TDD实现
                                                                  3.验证
                                                                  4.更新导图✅
```

**核心原则：思维导图 = 你与 Codex 之间唯一的"合同"。**

---

## 全局硬规则

### 1. 不可跳步

```
🚫 禁止：听到需求就写代码
✅ 必须：UNDERSTANDING → DESIGN → PLAN → EXECUTE

🚫 禁止：PLAN 没确认就开始 EXECUTE
✅ 必须：每个阶段通过用户 GATE 后才能进入下一阶段
```

### 2. 验证铁律

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

说"完成了"之前，必须跑验证命令并看到通过输出。没跑命令 = 撒谎。

### 3. 先改图再写代码

每次修改前，必须先更新思维导图（🟡），完成后标记 ✅。

### 4. 一次只做一件事

- 提问：一次一个问题
- 实现：一次一个模块
- 计划：每个 task 2-5 分钟可完成

---

## Phase 0: INIT（初始化状态文件）

**触发**：用户首次提到要做项目。

**操作**：
```bash
python scripts/init.py "项目名" [目录]
```

创建 `dev-flow.json`，包含空组件树，phase = "understanding"。

---

## Phase 1: UNDERSTANDING（理解需求）

**进入条件**：状态文件已初始化。

**目标**：理解用户在做什么、为什么做、怎么算成功。

**流程**：

### Step 1: 探索上下文
- 如果是已有项目：`ls` + `find` 了解文件结构
- 如果是新项目：确认技术栈偏好、运行环境

### Step 2: 逐一提问
- **一次一个问题**，不要刷屏
- 优先选择题，其次开放式
- 覆盖：目标用户、核心功能、约束条件、成功标准
- 如果需求太大（多个独立子系统），立即指出并建议拆解

### Step 3: 评估范围
- 范围合理 → 进入 DESIGN
- 范围过大 → 帮用户拆成子项目，逐个处理

### Step 4: 进入下一阶段
```bash
python scripts/update.py dev-flow.json phase designing
```

### 硬规则
- 在进入 DESIGN 之前，不要生成任何架构图
- 不要猜测用户意图，不确定就问

---

## Phase 2: DESIGN（架构设计）

**进入条件**：需求理解充分。

**目标**：生成架构导图，获得用户确认。

### Step 1: 生成架构导图
分析需求，将系统拆为模块树，添加到状态文件：

```bash
python scripts/update.py dev-flow.json add root '{"id":"auth","name":"认证模块"}'
python scripts/update.py dev-flow.json add auth '{"id":"auth-login","name":"登录"}'
# ... 逐个添加
```

### Step 2: 标记疑问点
不确定的模块标记为 question：
```bash
python scripts/update.py dev-flow.json status <id> question
```

### Step 3: 渲染并展示
```bash
python scripts/render.py dev-flow.json
python scripts/serve.py .
```
在浏览器中向用户展示架构导图。

### Step 4: 呈现设计方案（参考 Superpowers brainstorming）

向用户呈现：
1. **架构总览**：模块划分和职责
2. **数据流**：模块间如何通信
3. **技术选型**：关键技术和理由
4. **风险点**：标记为 ⚠️ 的节点讨论

**逐段确认**：每呈现一段，询问"这部分对吗？"

### Step 5: 设计审核 Gate

```
用户确认架构？
  ├─ 需要修改 → 回到 Step 1
  └─ 确认通过 → 写设计文档
```

设计确认后：
- 确保 `dev-flow.md` 已生成（渲染时自动生成）
- 如果用户要求，将设计要点写入 `docs/dev-flow/specs/YYYY-MM-DD-设计.md`
- **自检**：有没有 TBD？有没有模糊需求？有没有范围过大？

### Step 6: 进入下一阶段
```bash
python scripts/update.py dev-flow.json phase planning
```

### 硬规则
- **HARD GATE**：没经过 DESIGN 确认，绝不写代码
- 每个模块必须职责单一、边界清晰
- 设计文档是 prose，思维导图是 visual——两者互补

---

## Phase 3: PLAN（实现计划）

**进入条件**：架构已确认。

**目标**：将设计转为 bite-size 实现计划。

### Plan 粒度标准（Superpowers 风格）

**每个 task 是一个动作（2-5 分钟）**：
- "写失败测试" → 一个 task
- "运行测试确认失败" → 一个 task
- "写最小实现" → 一个 task
- "运行测试确认通过" → 一个 task
- "提交" → 一个 task

### Plan 内容要求

每个 task 必须包含：
- **精确文件路径**（创建/修改哪些文件）
- **完整代码**（如果 task 改代码，给出具体代码）
- **精确命令**（运行什么，期望什么输出）
- **测试代码**（TDD：先写测试，再写实现）

### 绝对禁止的 Plan 写法

```
❌ "TBD"、"TODO"、"稍后实现"
❌ "添加适当的错误处理"（不说怎么处理）
❌ "写测试"（不给测试代码）
❌ "类似 Task N"（必须重复完整内容）
❌ 引用未在 plan 中定义的类型/函数
```

### Plan 保存

```bash
python scripts/update.py dev-flow.json plan '[{"task":"写注册接口测试","component":"auth-register","order":1,"files":["tests/test_auth.py"],"commands":["pytest tests/test_auth.py::test_register -v"]}]'
```

如用户需要详细 plan 文档，另存为 `docs/dev-flow/plans/YYYY-MM-DD-plan.md`。

### Plan 自检

写完 plan 后检查：
1. **覆盖度**：spec 的每个需求都有对应 task 吗？
2. **占位符扫描**：有没有任何 "TBD"、"TODO"、"添加错误处理" 等模糊描述？
3. **类型一致性**：后文引用的函数签名和前文定义的一致吗？
4. **范围**：有没有 task 实际需要多个会话才能完成？

### Plan 审核 Gate

```
用户确认 plan？
  ├─ 需要修改 → 回到修改
  └─ 确认通过 → 进入 EXECUTE
```

### 进入下一阶段
```bash
python scripts/update.py dev-flow.json phase executing
```

---

## Phase 4: EXECUTE（执行实现）

**进入条件**：Plan 已确认。

**目标**：逐 task 实现，每次先改图再写代码。

### 执行循环（每个 task）

```
1. 选择 task（按 plan 顺序）
2. 🟡 更新导图：对应节点 → in_progress
3. 渲染导图（让用户看到进度）
4. TDD 实现：
   a. 写失败测试
   b. 运行确认失败
   c. 写最小实现
   d. 运行确认通过
   e. 提交
5. ✅ 更新导图：对应节点 → done
6. 渲染导图
7. 下一个 task
```

### 命令序列

```bash
# 开始一个 task
python scripts/update.py dev-flow.json status <component_id> in_progress
python scripts/update.py dev-flow.json current <component_id>
python scripts/render.py dev-flow.json

# ... 写代码、测试 ...

# 完成 task
python scripts/update.py dev-flow.json status <component_id> done
python scripts/render.py dev-flow.json
```

### 遇到阻塞

```
阻塞？
  ├─ 代码问题 → 自己解决（不改 plan）
  ├─ Plan 有误 → 停止，更新 plan，与用户确认
  ├─ 架构需要调整 → 停止，更新导图，与用户确认
  └─ 需要信息 → 问用户
```

**不要强行绕过阻塞。停下来问。**

### 持续执行

- 不需要在每个 task 之间向用户汇报进度
- 用户通过导图查看进度，不需要文字播报
- 只有遇到阻塞或全部完成才停下

---

## Phase 5: VERIFY（验证）

**进入条件**：所有 task 完成，所有节点 ✅。

**验证清单**：

```bash
# 1. 全量测试
pytest -v  # 或其他测试命令
# 期望：全部通过

# 2. 检查 dev-flow.md 与代码一致
# 每个 ✅ 节点对应的代码模块都存在吗？

# 3. 向用户展示最终导图
python scripts/render.py dev-flow.json
```

### 验证 Gate

```
验证通过？
  ├─ 不通过 → 回到 EXECUTE（修复问题节点）
  └─ 通过 → 进入 COMPLETE
```

### 进入下一阶段
```bash
python scripts/update.py dev-flow.json phase complete
```

---

## Phase 6: COMPLETE（完成）

```bash
python scripts/render.py dev-flow.json
python scripts/serve.py .
```

展示最终架构导图，总结：
- 完成了哪些模块
- 还有哪些 ⚠️ 待讨论
- 下一步建议

---

## 状态标记

| 图标 | 状态 | 含义 |
|------|------|------|
| ⬜ | pending | 尚未开始 |
| 🟡 | in_progress | 正在实现中 |
| ✅ | done | 已完成并验证 |
| 🚫 | blocked | 遇到阻塞 |
| ⚠️ | question | 待讨论/存疑 |

---

## 子 Agent 调度（Superpowers 风格，可选）

如果平台支持 subagent：

### 实现阶段用子 Agent

每个 task 派发一个 **全新 subagent**：
- 只给 task 的完整内容 + 必要上下文
- subagent 不继承主会话历史
- subagent 执行 TDD → 提交 → 自检 → 返回

### 双阶段审查（每个 task）

1. **Spec 审查**：实现的代码是否符合 spec？
2. **代码质量审查**：代码是否写得好？

### 模型选择

- 机械实现 task（1-2 文件，规格清晰）→ 便宜模型
- 多文件集成 task → 标准模型
- 架构/设计 task → 最强模型

---

## 关键文件（双格式存储）

| 文件 | 角色 | 用途 |
|------|------|------|
| `dev-flow.md` | ⭐ 主数据源 | 组件树 + 状态，人类可读、可手改、git diff 友好 |
| `dev-flow.json` | 📎 辅助元数据 | plan、时间戳、描述、current_component（机器专用） |
| `dev-flow.html` | 🌐 可视化 | 浏览器可缩放 markmap 思维导图 |
| `docs/dev-flow/specs/` | 📝 可选 | 设计规格文档 |
| `docs/dev-flow/plans/` | 📋 可选 | 详细实现计划 |

> **数据流**: 人工/AI 编辑 `dev-flow.md` → `render.py` 读取生成 `dev-flow.html`  
> `dev-flow.json` 仅存 plan/时间戳等不适合放 Markdown 的字段

## 脚本速查

```bash
python scripts/init.py "项目名"               # 初始化
python scripts/update.py dev-flow.json <action> ...  # 修改状态
python scripts/render.py dev-flow.json        # 生成 MD + HTML
python scripts/serve.py .                     # 浏览器查看
```

## markmap 操作

- 🖱 滚轮缩放 · 拖拽平移 · 点击折叠
- 🌓 亮色/暗色切换
- ⌨ Ctrl+/- 缩放 · Ctrl+0 重置
- 📊 右上角统计面板
