# 手动节拍：插件无 scheduler 时的协议降级

> 合并自原 `agent-team-protocol-fallback` skill（2026-12-09；原目录已归档到 `docs/archive/skills/`）。
> 适用：Agent Teams 插件没有 scheduler、协议 UI 或自动触发，但团队仍需要周期/事件驱动的治理。
> 返回 [SKILL.md](../SKILL.md)

当插件不支持定时触发、协议 UI 或自动化时，**不要假装协议已经自动执行**。用下面三层临时替代，并明确标注“人工触发”。

## 1. 规范层（唯一语义）

- 在仓库协议文档写清：触发条件、owner、执行步骤、验收、失败阻断。
- 注明“本协议当前为人工执行，插件无 scheduler”；不要写“自动”。
- 触发条件必须可判定：例如“每完成 5 个实现任务”“连续 2 小时”“交付/发布前”“base_commit 变了”。
- 一句话规则：**没有状态文件/证据，就不算执行过。**

## 2. 状态文件（机器可查）

在团队目录建一个 append/覆盖均可的 JSON，例如 `team/<protocol>-state.json`：

```json
{
  "schema": "<protocol>-state/v1",
  "protocol_id": "...",
  "status": "active|blocked|stale",
  "completed_impl_tasks": 0,
  "last_run_at": null,
  "next_due_at": null,
  "last_evidence": [],
  "blocked_reason": null,
  "note": "manual trigger; plugin has no scheduler"
}
```

- Lead 在每次任务收口后更新计数；达到阈值就创建/复用刷新任务。
- 状态只能是 active/blocked/stale；不得用“pending”掩盖未执行。
- 状态文件与协议文档不一致时，以状态文件为准并要求修正。

## 3. 记忆约束（让 agent 不忘记）

- 给 Lead 和协议 owner 各写一张**短**记忆卡（≤3 点）：触发阈值、状态文件路径、当前 blocked/stale 状态。
- 记忆卡不是事实源；每次触发前必须读状态文件/协议原文，不能凭记忆直接执行。
- 若协议 owner 被换掉，新 owner 先读状态文件再接手；旧卡保留“已失效”标记，不静默沿用。

## 4. 定时提醒（若平台有 schedule）

- 有 scheduler 就建低频提醒（如每日 09:00），但提醒只负责“叫 Lead 检查”，不代替状态文件。
- 提醒文案必须写：读哪个状态文件、检查什么、FAIL 时不得宣称完成。
- 提醒触发但状态为 blocked/stale：只做 no-op 检查并报告 blocked，不重复失败重试。

## 5. 执行与证据

1. 读协议原文 + 状态文件；
2. 判定是否 due；due 则创建/复用任务，写清 write scope；
3. 执行后更新状态文件、dispatch/audit、证据路径；
4. 未执行/失败写 `blocked_reason`，不得写“已刷新/已同步”；
5. 交付时引用状态文件和证据，不引用记忆卡。

## 6. 何时移除降级

插件补齐 scheduler/事件触发/协议 UI 后：

- 把人工触发改为插件任务，保留状态文件做审计；
- 更新协议版本，删除“人工执行”说明；
- 旧记忆卡标记被插件取代，避免双重触发。

## 反模式

- Markdown 写了“每 2 小时”就宣称自动执行；
- 没有状态文件，只凭对话记忆；
- 提醒触发后重复跑已经 blocked 的失败流程；
- 用旧截图/旧产物冒充本轮执行；
- 把“协议已注册”当成“协议已执行”。
