# 团队脚手架：文件与校验规则

## 目录布局

```
agents/
  org.json              # 唯一事实源：角色、层级、写域、协议
  maintain.mjs          # 校验器；每次任务结束运行，errors 必须为 0
  context.mjs           # 生成角色上下文包（可选但强烈建议）
  STATE.md              # 校验器生成的快照，只读
  roles/<role-id>/ROLE.md
  roles/<role-id>/WORKSPACE.md   # 成员个人工作区索引：当前焦点/交接/未决/notes 索引
  roles/<role-id>/notes/         # durable 笔记（追加不改写）
  roles/<role-id>/scratch/       # 临时产物；必须 gitignore，任务结束清空
<repo>/.trae/rules/10-team-dispatch.md   # 路由表，纳入 always-applied
```

## org.json 最小字段

```json
{
  "version": 1,
  "updatedAt": "YYYY-MM-DD",
  "owner": { "id": "owner", "name": "<人类>", "authority": "<最终裁决范围>" },
  "layers": [{ "id": 0, "name": "Owner", "description": "..." }],
  "roles": [
    {
      "id": "kebab-case-id",
      "name": "中文名",
      "layer": 1,
      "reportsTo": "owner",
      "mission": "一句话职责，含边界",
      "scope": ["path/glob/**"],
      "canDispatch": true,
      "memory": "memory-namespace",
      "skill": ".trae/skills/<name>/SKILL.md",
      "deliverables": ["交付物"],
      "handoff": "交接要求"
    }
  ],
  "protocol": { "singleDispatch": "每条任务唯一负责人" }
}
```

要点：

- `scope` 用**目标路径前缀 glob**，不要写 `src/**` 这种过宽的；
- `memory` 是命名空间字符串，必填；
- 只有 `orchestrator` 的 `canDispatch` 为 true；
- 角色增删 = 组织规则变更，必须人类批准；
- 每个角色默认工作区是 `agents/roles/<id>/`；自定义时在 org.json 加 `"workspace": "path/"`，且必须与 ROLE/org 的 scope 一致。

## ROLE.md 固定六节

1. **身份**：id、层级、汇报对象、记忆命名空间
2. **职责边界**：做什么 / 不做什么
3. **写入范围**：与 org.json `scope` 逐条对齐
4. **交付标准**：什么算完成，证据形态是什么
5. **交接格式**：六字段模板
6. **禁忌**：本角色明确禁止的动作

## WORKSPACE.md 固定字段（成员个人工作区索引）

1. **当前焦点**：正在做的 task id + 一句话目标
2. **最近交接**：日期 / 从谁 / 给谁 / 状态
3. **未决问题/风险**：链接或一句话
4. **notes 索引**：最近 3–5 条笔记路径
5. **写域**：与 `ROLE.md` / `org.json` 的 scope 逐条对齐
6. **最后更新**：YYYY-MM-DD

`notes/` 放 durable 笔记（`YYYY-MM-DD-<slug>.md`，追加不改写）；`scratch/` 放临时产物，必须被 `.gitignore` 忽略，任务结束清空，不作交付。

## maintain.mjs 必须覆盖的检查

| 检查 | 判据 |
| --- | --- |
| 角色 id 唯一 | 重复即 error |
| `reportsTo` 存在且无环 | 指到不存在的角色 / 形成环即 error |
| `memory` 必填 | 缺失即 error |
| 写域重叠 | 任意两角色 glob 相交即 warning（同一目录树更需警惕） |
| ROLE.md 存在 | `agents/roles/<id>/ROLE.md` 缺失即 error |
| 任务 owner 合法 | owner 不在 roles 即 error |
| 任务归属链 | owner 不在该分组 `lead` 的汇报链之下即 error |
| 分组存在 | 任务的 group 不在 groups 即 error |
| 状态合法 | 仅 `todo` / `doing` / `done` |
| id 唯一 / links 去重 | 重复即 error |
| 并发上限 | 同一 owner doing > 2 即 warning |
| skill 引用可解析 | `skill` 指向的文件不存在即 error |
| WORKSPACE.md 存在 | 活跃角色缺失即 error |
| 工作区写域一致 | WORKSPACE.md 的写域与 org/ROLE scope 不一致即 error |
| scratch 已忽略 | `roles/<id>/scratch/` 未进 `.gitignore` 即 warning |

输出一行汇总 `errors=N warnings=M`，并写出 `STATE.md` 快照。

## 上下文包（context.mjs）

派发前生成，避免把整段对话塞给子角色：

```
node agents/context.mjs <role-id> <task-id> --out .scratch/ctx/<task-id>.md
```

内容顺序：角色规范 → WORKSPACE 当前焦点/交接 → 任务原文 → 写域 → 相关文件路径 → 记忆召回（前 3 条）。超过 ~12000 字符时截断，只保留前四项。

## 路由表写法

`.trae/rules/10-team-dispatch.md` 里维护两样东西：

1. **路由表**：`改动位置 → 角色`，一行一个路径族；
2. **强制门槛**：什么规模必须派发、什么情况可豁免。

跨仓库时再加一句互斥说明，防止同一改动被派到两个仓库的角色。
