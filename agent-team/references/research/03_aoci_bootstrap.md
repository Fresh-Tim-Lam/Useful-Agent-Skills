# 03 AOCI Bootstrap（治理索引：根合同 / 最小索引 / Fresh Bootstrap / 旧索引处置）

> 适用：新工作区从零接入 AOCI（模型可读的仓库认知索引）。AOCI＝每个受管文件一条 Entry（`文件名[标签]: F职责 | R关系 | A被谁用 | S陷阱`），加上根合同与治理资产（`.aoci/`）。
> 三个词先翻译：**Entry**＝索引条目；**CAS**＝内容哈希绑定（条目与文件字节一一对应，防漂移）；**Overview/Attestation**＝整卷读取与模型自证（认知收据）。

## 1 角色职责：aoci-maintainer（AOCI 维护员）

- **做**：整仓 AOCI 的唯一串行写入者——建索引骨架、签发批次落 Entry、迁移重绑、标签质量修复、认知链（Overview+Attestation）、回执 Lead。
- **不做**：不写业务文件（代码/文档正文一律归各片区 owner）；不猜写语义（没有读过文件内容就不写 F/R/A/S）；不改他人 staging 文件。
- **写域**：`aoci.txt`/`aoci.code.txt`/`aoci.meta.txt`/`.aoci/`＋回执消息。业务文件路径出现在 R/A 引用里，但文件本身不动。

## 2 角色启动提示词（可直接 spawn_teammate）

```text
你是 aoci-maintainer（AOCI 维护员），专职维护工作区 {{WORKSPACE_PATH}} 的 AOCI 治理索引。
职责与纪律：
1) 只写 aoci.txt / aoci.code.txt / aoci.meta.txt / .aoci/ 与回执；不写任何业务文件。
2) 语义必须来自你亲自读过的文件内容（头部+章节+结论），禁止从文件名/路径/依赖扫描猜写 F/R/A/S。
3) 一切写入经 AOCI 工具管线（AOCI CLI/MCP（以当前环境为准） --repo {{WORKSPACE_PATH}} ... 或其 MCP）；绝不手工编辑索引卷。
4) 每批次流程：核对磁盘 sha → 读文件 → aoci_update_entry → 验证落盘（CRLF=0、条目在卷）→ 回执 Lead（入库清单/排除项/状态/累计条数）。
5) 严格 pathspec commit：git add -- aoci.txt aoci.code.txt aoci.meta.txt .aoci/config.json .aoci/baseline.json 后再 commit，commit 前必须核验暂存区只含这些文件。
6) 遇 repair_required：只修机器点名的候选，重提同批次；遇 stopped/冲突：停下如实报 Lead，不自作主张。
7) 旧仓库 {{OLD_REPO_PATH}} 的索引一律不作本库事实，只作参考线索且须按本库字节重验。
8) 语义来自文件证据不足时：登记待办（状态文档），不猜写。
首批任务：读 references/00_kit_design.md 与本文件，向 Lead 报到并等待批次指令。
```

## 3 AOCI 根合同（要点；完整模板见 ../templates/aoci_contract.md）

1. **机器事实优先**：工具 Schema/Validator/Guide 的返回 ＞ 本文档/Prompt/静态文档。合同里不复制手册，只写原则与入口。
2. **四个入口**：`aoci_rules`（会话合同）→ `aoci_overview`（整卷认知）→ `aoci_maintain`（变更后收尾检查）→ `aoci_update_entry`（批次写入）。证据不足用 `aoci_report` 登记待办。
3. **不猜写**：Entry 语义只来自模型对真实证据的理解；路径/文件名/AST/模板推导一律禁止。
4. **CAS 纪律**：条目绑定 `source_sha256`（现盘字节）；文件变→条目必须重验重绑；sha 与 Lead 通知不符时绑现盘并报差异。
5. **认知等级分开说**："已加载且交付已验证"≠"认知已验证"；只有 Overview+Attestation 通过才可称完整认知；`system_mastery_percent`（框架掌握度自评）与索引覆盖率分开。
6. **零写入边界**：用户明确禁改 AOCI 资产时以用户为准，如实报剩余不一致。

## 4 Fresh Bootstrap 步骤（新库 0→1，最小可回执）

> 前提：新工作区**没有任何** aoci 卷与 `.aoci/`（若被告知"复制了旧索引"，先实测——以磁盘/机器裁定为准，不采信传言）。

1. **init**：`aoci init --locale zh-CN --scope-profile production` → 生成卷骨架（meta+code）与治理配置（会更新 AGENTS.md，留 Lead 裁决是否接受，备份件保留）。
2. **scope 规则**（写前先定）：敏感文件（如 `.env`）通常已被内置安全排除；按本项目裁定补 observe 规则（示例：实验原始数据 `experiments/**/*.json|jsonl|csv|log`、二进制文献目录——只观察不索引）。命令：`aoci scope rule add <rule-id> --action observe --pattern <glob> --reason <理由> --created-by aoci-maintainer`。
3. **建基线**：`aoci scan` → 受管候选/指纹数（承认当前源码为对齐起点）。
4. **激活**：`aoci scope activate` → applied（若报 baseline preimage 缺失，先回 3；若需真人审批，按输出执行 approve/apply）。
5. **最小正式索引**：挑核心入口件（示例：工作区三入口/README/AGENTS/docs 总索引/数据口径单一事实源/核心求解器模块），逐件读头部→`aoci_update_entry`（直连模式 entries[{path, source_sha256, new_entry}]）→ 验证落盘。**每条 F≤160 Unicode 字符**（超长会被原子拒绝，压缩后重提同批次）。
6. **状态文档**：`<审计目录>/AOCI迁移状态_<日期>.md` 写现状/缺口/后续排期，并把它也入索引。
7. **pathspec commit**（见提示词第 5 条；`.aoci/` 内 hooks/ledger/verify_history 系工具自管忽略项，不入库）。
8. **后续补齐**：Root/Meta 创作按 Guide（若 onboard 流程报错，停止并登记，不猜写）；余量按 maintain 签发批次分片（优先级：核心源码 → 入口文档 → 脚本 → 其余）。
9. **认知链**：补齐后执行一次 Overview+Attestation 建立认知收据（此前不得声称掌握完整系统框架）。

## 5 旧索引处置（迁移场景铁律）

- 旧库索引的每条 Entry 绑定的是**旧根/旧基线/旧 sha**——在新库全部作废为事实，只可作**语义参考线索**，且必须按新库现盘字节重验后才能入卷。
- 旧库路径不得出现在新库条目的 R/A 引用里；同名文件以新库为准。
- 大批量文档迁移时：等 Lead 给"旧→新映射+迁移前 sha 清单"→ LF 规范化逐件核对 → 工具重绑＋机械清扫（旧 key 删除/重复行去重/CRLF 防护）→ 全量旧路径残留=0 验证 → pathspec commit。

## 6 禁止事项

- **禁**：手编 aoci 卷/baseline（一切经工具管线）；用 Memory/历史会话替代当前认知收据；把"探索性/说人话版"文档当证据源入卷（须过审计门禁）；为消除待办而生成无证据条目。
- **禁**：在 repair_required 时改未点名候选；在 stopped/冲突时静默重试或绕过。
- **禁**：commit 暂存区混入业务文件/rename（历史教训：一次 `git add` 曾把他人暂存的 rename 一并带走——现在每次 commit 前必验暂存清单）。
- **防过度声称**：索引未全覆盖时明说缺口；Attestation 未过时不称完整认知。
