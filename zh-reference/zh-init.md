# 阶段：INIT

初始化 dex-flowing 项目。仅在 `dex-flowing.md` 不存在时执行一次。

## 步骤

1. **询问项目类型**：一个问题——"你是要新建一个项目，还是让我分析已有的代码库？"
   - 未得到回答前不得继续。

2. **新建项目**：
   a. 询问项目名称。
   b. `python3 scripts/init.py "项目名" <目录>` — 创建 `dex-flowing.md`，phase = understanding。
   c. 进入 `references/understanding.md`。

3. **存量项目**：
   a. 询问项目名称。
   b. `python3 scripts/init.py "项目名" <目录>` — 创建骨架 `dex-flowing.md`。
   c. **探索代码库**：`ls -R`、`find . -type f | head -100`，读取关键配置文件（package.json、requirements.txt、Cargo.toml 等）了解技术栈和项目结构。
   d. **分析架构**：识别顶层模块/目录、其用途及关键文件。
   e. **填充 dex-flowing.md**：
      ```bash
      python3 scripts/update.py <dir> add root '{"id":"slug","name":"模块名"}' done
      ```
      将每个识别出的模块作为一级节点添加，状态为 `done`。子组件作为子节点添加。
   f. **设置阶段**为 understanding：
      ```bash
      python3 scripts/update.py <dir> phase understanding
      ```
   g. **渲染并展示**填充后的导图给用户审查。
   h. 进入 `references/understanding.md`。

**硬规则**：存量项目中，所有自动发现的组件标记为 `done`。用户将在 UNDERSTANDING 阶段添加新需求。
