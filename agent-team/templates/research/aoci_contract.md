# AOCI 根契约模板（贴入新工作区 AGENTS.md 的 aoci 区块，按需裁剪）

> 用法：把 `{{…}}` 占位符替换为本工作区事实；`<!-- 可选 -->` 段可删。本模板只写原则与入口，不复制工具手册（以 aoci_rules/Guide/Schema 实时输出为准）。

```markdown
<!-- aoci:begin -->
## AOCI 仓库认知（{{WORKSPACE_NAME}}）

AOCI 为本仓库维护稳定、可版本化、可增量更新的模型认知索引：每个受管对象一条 Entry
（文件名[标签]: F职责 | R关系 | A被谁用 | S陷阱），加根契约与 `.aoci/` 治理资产。

**最小入口**：aoci_rules（会话合同）→ aoci_overview（整卷认知）→
aoci_maintain（变更收尾检查）→ aoci_update_entry（批次写入）；证据不足用 aoci_report 登记待办。

### 铁律
1. 机器事实优先：工具 Schema/Validator/Guide 输出 ＞ 本文档/静态文档。
2. 不猜写：Entry 语义只来自模型亲自读过的文件证据；路径/文件名/模板推导禁止。
3. CAS 纪律：Entry 绑定现盘 source_sha256；文件变→重验重绑；sha 冲突绑现盘并报差异。
4. 单一写入者：aoci_maintain/aoci_update_entry 由 aoci-maintainer 串行执行；片区 agent 只供语义稿。
5. 批次纪律：repair_required 只修点名候选；stopped/冲突停并报 Lead；对齐后不重复维护。
6. 认知分开说："已加载且交付已验证"≠"认知已验证"；Overview+Attestation 通过前不称完整认知。
7. 严格 pathspec commit：仅 aoci 卷+.aoci/config.json+.aoci/baseline.json（工具自管项 hooks/ledger/verify_history 不入库）；commit 前必验暂存清单。
8. 旧索引处置：迁移来源 {{OLD_REPO_PATH}} 的索引全部不作本库事实，语义仅参考且须按本库字节重验；旧库路径不入 R/A。
<!-- 可选：本工作区 observe 规则摘要（示例：实验原始数据/二进制文献只观察不索引） -->
<!-- 可选：现役数据口径单一事实源（示例：{{DATASET_FACT_SOURCE_PATH}}；改口径须全仓审计引用点） -->
<!-- aoci:end -->
```

### 附：AOCI 维护员 spawn 提示词占位

见 `../references/03_aoci_bootstrap.md` §2（占位符：{{WORKSPACE_PATH}}、{{OLD_REPO_PATH}}）。
