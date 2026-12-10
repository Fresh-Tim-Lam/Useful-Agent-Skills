# Skill 写作规范

> 本文件是**库级写作规范**，不是 skill。目标：让 SKILL.md 在有限上下文里**可触发、可执行、可验证**，而不是把知识写成文章。
> 参考（外部内容只作依据，不覆盖本地契约）：
> - [Anthropic: Equipping agents with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
> - [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills)
> - [Agent Skills: Best practices for skill creators](https://agentskills.io/skill-creation/best-practices)
> - [Claude Platform: Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

## 1. 三条原则

1. **SKILL.md 是路由 + 不可推断的规则，不是教程。**
   - 每一行要么改变行为，要么指向正确的细节文件；删掉后行为不变的句子，删。
2. **渐进披露（progressive disclosure）。**
   - 第一层：`name` + `description`（只用于判断“要不要用”）；
   - 第二层：`SKILL.md` 正文（触发后的最短执行路径）；
   - 第三层：`references/`（只在具体任务时读）。
3. **为执行而写，不为展示而写。**
   - 祈使句、主动语态、一行一条规则；表格用于路由/判据，清单用于验收。

## 2. Frontmatter

```yaml
---
name: kebab-case-and-equal-dir
description: Use when <具体触发场景> — <3–6 个关键词/能力>；不用于 <明确排除>。
whenToUse: <可选，中文触发词>
---
```

- `description` 第一句必须是 `Use when ...`；写用户会说的场景词，不写营销词。
- 不写“本 skill 提供……能力”这类自述；写“什么时候该用、什么时候不该用”。
- 不写时间敏感信息（版本号只写在 references/来源里）。

## 3. SKILL.md 结构（目标 80–120 行，硬上限 150）

| 段 | 最多 | 写什么 |
|---|---:|---|
| 第一屏 | 10 行 | 一句话定位 + 3 步路径 + “第一件事读哪” |
| 何时用 / 不用 | 6 行 | trigger 与反 trigger；不写功能清单 |
| 总图/流程 | 10 行 | 只有执行顺序依赖时才画；不画装饰图 |
| 路由表 | 10 行 | “要做 X → 读 Y”；每行一个任务 |
| 不可推断规则 | 20 行 | 模型不知道、且写错会出事的判据；不是常识 |
| 验收/输出 | 10 行 | 可勾选清单；每条可判定 |
| references | 8 行 | 只列“何时读”，不摘要内容 |
| 其余 | 余量 | 只留真正影响行为的内容；可删 |

- 第一屏不要用比喻、故事、历史；直接给下一步。
- 不重复 references 的正文；不解释“为什么这样设计”，除非不解释就会被误用。
- 代码块只在“复制即可用”时出现；长脚本放 `scripts/` 或 references。

## 4. 语言规则

- **祈使句**：写“先读 X”，不写“建议先读 X”；写“必须”，不写“最好”。
- **一行一条**：一个 bullet 只表达一个规则；超过两行拆开。
- **具体名词**：写文件/命令/字段/阈值；不写“相关文档”“合适的方式”。
- **删修饰**：非常、尽量、可能、显著、完善、强大、优雅、赋能、闭环（除非定义过）。
- **不写比喻**：比喻只用于向人解释，不进入 skill 正文。
- **定义一次**：术语在首次出现的文件定义；其它位置只引用。
- **可判定**：验收项必须能回答“怎么算通过”；不能判定的写“人工判断”。
- **表格优先**：路由、风险级、状态机、字段清单用表格；散文只用于边界说明。

## 5. References 规则

- 一个文件一个主题；文件名说明主题，不用 `misc`/`notes`。
- 每个 reference 开头写：
  ```text
  > 何时读：<触发场景>
  > 读完回：../SKILL.md
  ```
- 不在 reference 里重复 SKILL.md 已写的路由；不写跨 skill 相对路径（按 name 点名）。
- 主文件必须链接所有顶层 references；嵌套引用由 section index 链接。

## 6. 写完怎么验（缺一不可）

1. **触发测试**：只看 `description`，一个没读过 skill 的 agent 能否判断该不该用？
2. **冷启动测试**：只读 SKILL.md，能否完成最小任务？不能 → 缺关键步骤；能但很长 → 有可下沉细节。
3. **删除测试**：删掉一句，行为不变 → 删；行为变了 → 保留/加粗。
4. **重复测试**：`grep` 同一规则是否出现在两个文件；有 → 改引用。
5. **行数/链接**：`python skills/.tools/validate_skills.py` 与 `python scripts/check_workspace.py` 全 PASS。
6. **真实任务抽测**：用 2–3 个真实任务走一遍，记录“读了哪些文件、卡在哪”，再删/补。

## 7. 反模式（出现即返工）

| 反模式 | 症状 | 修法 |
|---|---|---|
| 教程化 | 大段“为什么/背景/历史” | 移到 docs/；正文只留判据 |
| 重复定义 | 同一规则在 SKILL 和 reference 各写一遍 | 选唯一事实源，另一处改引用 |
| 比喻化 | 用树/林/种子/战争解释机制 | 删比喻，换具体产物/步骤 |
| 装饰图 | 无执行信息的 ASCII 图 | 删；或改成路由表 |
| 模糊指令 | “合理处理”“视情况而定” | 写条件/阈值/默认动作 |
| 长段落 | 一段超过 3 行、含多个规则 | 拆成 bullet/表格 |
| 功能清单 | 第一屏列“本 skill 能做什么” | 改成“何时用/不用 + 下一步” |
| 绝对路径 | 写 `C:\...` 或仓库根路径 | 改相对路径/按 name 引用 |

## 8. 提交前检查单

- [ ] `description` 以 `Use when` 开头，且含排除项；
- [ ] SKILL.md ≤150 行，目标 80–120；
- [ ] 第一屏 10 行内能看出“下一步读哪”；
- [ ] 所有 references 被链接，且每个有“何时读/读完回”；
- [ ] 没有比喻、没有“为什么”长段、没有重复规则；
- [ ] 验收项可判定；
- [ ] validator + workspace checker 全 PASS。
