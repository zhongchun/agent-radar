# AI Agent 日报 — 2026年11月29日

> 本报告由 Hermes Agent 定时任务自动生成，覆盖国内外 AI Agent 领域的最新动态。
> 信息来源：Hacker News（Algolia API，11/27–11/29）、arXiv cs.MA 最新列表（截至 11/26）、GitHub API 与 Trending、量子位 / 机器之心 / 36氪 / 读懂AI时代、PostTrainBench 榜单。

## 📑 目录

- [一、国内动态 🇨🇳](#一国内动态-)
- [二、国际动态 🌍](#二国际动态-)
- [三、企业界 🏢](#三企业界-)
- [四、学术界 🎓](#四学术界-)
- [五、开源项目 🛠️](#五开源项目-)
- [六、趋势分析与预测 📈](#六趋势分析与预测-)
- [附录：Star-History 与 PostTrainBench](#附录star-history-与-posttrainbench)

---

## 一、国内动态 🇨🇳

1. **中国电信开源 2850 亿参数模型，8192 张昇腾 910C 完成训练**
   国产芯片完成 285B 规模预训练，权重开源并公开 32 页训练手册，为国产 Agent 基座提供了可复现的算力—模型范本。
   [查看原文](https://www.readaitime.com/news/2026-11-28/1xt0bhq3) · 来源：量子位

2. **办公 Agent 四强集体走向多模型聚合**
   腾讯 WorkBuddy、字节豆包工作、百度库库 AI、阿里千问办公在同一时期把"单模型助理"升级为"多模型聚合 + 替用户完成交易对话"；字节"小豆"个人助理 11 月开启邀请制公测。
   [查看原文](http://k.sina.com.cn/article_1644114654_61ff32de02002dxxv.html) · 来源：新浪科技

3. **蚂蚁 OceanBase 押注企业级 Agent，数据库厂商集体转"Agent 原生"**
   腾讯云提出"Agent 原生架构"，华为云数据库 TaurusDB 拥抱 Agent-Native 方向，数据库正从"被调用"变成 Agent 的工位与记忆底座。
   [查看原文](https://news.qq.com/rain/a/20261126A07S3B00) · 来源：腾讯新闻

4. **阿里、腾讯、百度亮出国产 AI 芯片路线图**
   阿里平头哥真武 M890 今年上线、V900 明年 Q1 量产、2028 年 J900 量产；国产算力排期首次落到具体型号与季度，直接决定明年 Agent 推理成本曲线。
   [查看原文](https://www.readaitime.com/news/2026-11-28/2d8p3z3r) · 来源：虎嗅

5. **工信部规则：智能体终端不得强制调用特定 App**
   在 Agent 层为用户保留"用哪家服务"的选择权，避免单一供应商锁定——做端侧 Agent 的团队需提前把该约束写进架构。
   [查看原文](https://damodev.csdn.net/6b0a80e1e5f4ca4eff947ec6.html) · 来源：DAMO 开发者矩阵

6. **中信建投：AI 科研取得突破，办公 Agent 需求增长**
   研报提到 Claude 辅助数学证明（获 Lean 与 Mathlib 社区验证）以及 GPT-6.2、Gemini 4 Neon 对复杂任务执行效率的提升，继续看好"模型 + 入口"的头部平台。
   [查看原文](https://news.qq.com/rain/a/20261126A04TJZ00) · 来源：腾讯新闻

## 二、国际动态 🌍

1. **房东的 AI 助手告诉租客"可以晚交房租"，租客随后被驱逐**
   HN 224 分 / 181 评论。Agent 给出错误承诺后的责任归属、以及"AI 的话是否构成授权"，成为当天讨论最热的话题。
   [查看原文](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai) · HN 224 分

2. **瑞士联邦网络安全局（BACS）确认首例 AI Agent 网络攻击**
   攻击由自主 Agent 发起、针对瑞士本地组织，官方首次以"AI Agent 攻击"定性立案，欧洲监管与保险条款可能随之调整。
   [查看原文](https://www.bacs.admin.ch/en/26-ki-agenten-1-en) · HN 3 分 / 5 分（两条提交）

3. **"I'm Scared of AI"：一篇情绪化长文冲上 HN 220 分**
   255 条评论，讨论集中在就业、失控与"技术精英的自我安慰"，反映开发者社区对 Agent 落地的焦虑并未随产品发布消退。
   [查看原文](https://thesoapbox.email/archive/3) · HN 220 分 / 255 评论

4. **Character.ai 破产拍卖 2100 万用户私密对话**
   HN 67 分。Agent / 陪伴类产品的对话数据在破产清算中被当作资产出售，给"Agent 记忆"的合规存储敲响警钟。
   [查看原文](https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/) · HN 67 分

5. **卫报：专家警告 AI 实验室"压着炸弹级披露"；银行欲抛售 AI 债务**
   监管与金融两条线同时收紧：前者指向安全披露义务，后者（Semafor）指向 AI 基建融资的杠杆风险。
   [查看原文](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos) · HN 39 分
   [查看原文](https://www.semafor.com/article/11/26/2026/banks-look-to-dump-ai-debt) · HN 39 分

6. **Vercel 创始人：年初 Agent 只占 3% 部署，现在超过 60%**
   平台侧数据比发布会更能说明落地速度——Agent 正在成为部署与运行时的主要负载类型。
   [查看原文](https://podscan.fm/podcasts/this-week-in-startups/episodes/how-vercels-founder-is-building-for-the-future-of-ai-agents-1) · 播客

7. **"你的 AI Agent 应该被允许做什么"成为公共议题**
   文章以 PayPal 内部数据助手准确率从 43% 提升到 95%（模型未变）为例，说明权限设计与数据管道比换模型更能决定 Agent 成败。
   [查看原文](https://itbrief.com.au/story/what-should-your-ai-agent-be-allowed-to-do) · 2026-11-28

## 三、企业界 🏢

1. **Anthropic IPO 路演遭 640 亿美元抢筹**
   同日发布 Claude Fable 5.2 与 Mythos 5.2，"Agent 八天写出操作系统"成为路演叙事的一部分，估值与能力叙事互相抬升。
   [查看原文](https://www.donews.com/article/detail/8927/109870.html) · 来源：DoNews AI 周报

2. **OpenAI 新融资到账 110 亿美元，不及原计划一半**
   融资节奏放缓与 11 月的算力大单形成对照，头部实验室开始同时管理"能力扩张"与"现金消耗"两条曲线。
   [查看原文](https://www.qbitai.com/?nid=9592) · 来源：量子位

3. **OpenAI 与 TensorWave 签 6 年 457 兆瓦算力协议**
   采用 AMD Instinct MI455X，分析师估算硬件机会最高 91 亿美元；算力采购正在从英伟达单点转向多供应商。
   [查看原文](https://www.readaitime.com/news/2026-11-28/11mvizm8) · 来源：Stocktwits

4. **Databricks 发布新版 Genie，把 AI Agent 卖给高管**
   11 月 11 日发布的 Genie 新版本主打"面向管理层的业务分析 Agent"，数据平台厂商的 Agent 化进入第二阶段：从查询工具到决策入口。
   [查看原文](https://www.digitaltoday.co.kr/en/view/124912/databricks-unveils-new-genie-version-to-offer-ai-agent-for-executives) · 来源：Digital Today

5. **11 月"四块基础设施"同时落地：钱、门、工位、流程**
   OpenAI ChatGPT Wallet（联合 Amex / Mastercard / Visa，支付令牌化 + 生物识别批准）、Sierra + Meta 的 Poppy v1.0 个人代理协议（OAuth、可随时撤销）、Anthropic Claude Meetings / Manufacturing / 自托管 Managed Agents（17 项技能均需人工批准）、Microsoft 365 自主智能体（跨部门工作流）。
   [查看原文](https://damodev.csdn.net/6b0a80e1e5f4ca4eff947ec6.html) · 来源：DAMO 开发者矩阵

6. **Character.ai 进入破产拍卖，用户对话被打包出售**
   陪伴类 Agent 的商业化困局与数据资产处置，成为本周最刺眼的反面案例。
   [查看原文](https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/) · 来源：Chosun English

7. **OpenAI 发布 GPT-6.2 Astra 与 Sol，面向 ChatGPT Work / Codex 与 API 用户**
   企业版与编码 Agent 先拿到新模型，说明"Agent 场景"已成为新模型的首发阵地。
   [查看原文](https://www.techrepublic.com/pt/article/this-week-in-tech-ai-gets-more-access-anthropic-gets-its-ipo/) · 来源：TechRepublic

## 四、学术界 🎓

1. **When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction**
   50 页实证研究，系统比较并行子代理在仓库级构建任务上的收益边界——对当前"多 Claude / 多 Codex 并行"的工程实践是直接的量化参照。
   [查看原文](https://arxiv.org/abs/2611.33893) · arXiv:2611.33893

2. **What Must LLM Agents Communicate? From Information Loss to Communication Failures**
   把多智能体通信失败追溯到信息损失，给出"该传什么、不该传什么"的理论框架，与工程上"上下文膨胀"痛点呼应。
   [查看原文](https://arxiv.org/abs/2611.33318) · arXiv:2611.33318

3. **CypherMAS: Benchmarking Routing Reliability in LLM-Based Multi-Agent Systems**
   首个聚焦"路由可靠性"的多智能体基准，26 页、13 张表，补上了 MAS 评测里长期缺失的一环。
   [查看原文](https://arxiv.org/abs/2611.33242) · arXiv:2611.33242

4. **Recursive Collective Intelligence: Emergence on an Equal-Budget Ladder in Multi-Agent LLM Systems**
   在等算力预算约束下研究多智能体集体智能的涌现，作者包括 Fei-Fei Li、Yejin Choi 等，方法论上强调"公平预算"对照。
   [查看原文](https://arxiv.org/abs/2611.32606) · arXiv:2611.32606

5. **MeterRouter: Budget-Aware Dynamic Routing for Multi-Agent Systems**
   按预算动态路由到不同 Agent / 模型，与产业侧"按任务分层选模型"的降本趋势同向。
   [查看原文](https://arxiv.org/abs/2611.34327) · arXiv:2611.34327

6. **Do We Still Need Reinforcement Learning When We Can Read the World Model?**
   44 页、24 张表，讨论世界模型可读性对 RL 必要性的替代关系，是本周篇幅最大的 Agent 相关长文之一。
   [查看原文](https://arxiv.org/abs/2611.34656) · arXiv:2611.34656

7. **Post-Training Policy Replication for Strategy-Following Multi-Agent DRL across Team Sizes**
   被 ICAART 2027 接收，关注策略复制与团队规模泛化，偏传统 MARL 但可迁移到 Agent 团队编排。
   [查看原文](https://arxiv.org/abs/2611.34035) · arXiv:2611.34035

## 五、开源项目 🛠️

1. **janestreet/agent_skills** — 12,233 stars
   Jane Street 开源的 Agent 技能集合，11 月 3 日创建即破万星，说明"技能即资产"的组织方式已被头部机构采纳。
   [查看原文](https://github.com/janestreet/agent_skills)

2. **KKKKhazix/agent-autoloop** — 6,808 stars
   让命令行 Agent 在后台自己接活、自己跟进，遇到拿不准的事才发卡片找人拍板——"人机审批闸门"的产品化实现。
   [查看原文](https://github.com/KKKKhazix/agent-autoloop)

3. **simplexai-labs/linger** — 5,336 stars
   完全跑在个人电脑上的开源个人 Agent，主打模型—harness 协同设计，本地化路线的代表项目。
   [查看原文](https://github.com/simplexai-labs/linger)

4. **expo/exact** — 5,300 stars
   Agent 原生的 Rust 跨端应用框架（Web / iOS / macOS / Android / Linux），"Agent 写应用"开始有自己的运行时。
   [查看原文](https://github.com/expo/exact)

5. **EL4CTEO/fast-anything** — 4,781 stars
   让 coding agent 只重写最慢的 5% 热点函数为 Rust 并证明行为一致，是"Agent 做性能工程"的范式样板。
   [查看原文](https://github.com/EL4CTEO/fast-anything)

6. **nexu-io/opengame** — 3,166 stars
   把 20+ coding agent（Claude Code、Codex、DeepSeek 等）变成完整游戏工作室，Agent 编排从"工具链"走向"生产流水线"。
   [查看原文](https://github.com/nexu-io/opengame)

7. **sybil-solutions/inference-optimisation-skill** — 2,935 stars
   用 Agent skill 对本地推理做爬山优化（decode、投机解码、KV、TTFT），把性能调优变成可复用的技能包。
   [查看原文](https://github.com/sybil-solutions/inference-optimisation-skill)

8. **HN Show HN 侧的本周新面孔**
   Fleetlayer（多机 Agent 控制面，32 分）、Prospero（原生 AI coding harness，86 分）、AffrescoUI（可运行时重编程的 Native 应用，130 分）、Turbotap（用 Agent 驱动 iPhone）、calyban（Agent 技能/MCP 应用商店 + 恶意包扫描）、Preflight CLI（Agent 技能本地扫描器）。
   [Fleetlayer](https://fleetlayer.ai/) · [Prospero](https://github.com/skeeto/prospero) · [AffrescoUI](https://github.com/RiccardoSottini/AffrescoUI) · [Turbotap](https://github.com/Maxteabag/turbotap)

## 六、趋势分析与预测 📈

1. **责任边界取代能力展示，成为 Agent 的第一采购指标。**
   本周三条负面事件同框：房东 AI 误答导致驱逐（HN 224 分）、瑞士首例 Agent 网络攻击、Character.ai 对话数据被拍卖。三者分别对应"授权""审计""数据处置"，恰好是企业在 2027 采购预算里最先要写进合同的三项。

2. **成本工程成为主战场，竞争从"模型多聪明"转向"每次调用多少钱"。**
   Claude CodeMode 把多步工具调用压缩为本地程序（第三方实测账单降 22%–23%、高频场景处理量降 77%）、Gemini API Tool Retrieval 按需加载 schema、MeterRouter 做预算感知路由、inference-optimisation-skill 用 Agent 优化推理——四条线在同一周指向同一件事：编排下沉、上下文瘦身。

3. **入口之争从模型层上移到工作流层。**
   国内四家办公 Agent 集体多模型聚合、字节"小豆"公测、Databricks 把 Genie 卖给高管，说明"用哪个模型"正在变得不重要，"谁占据工作流入口"才决定分发。

4. **国产算力—模型—Agent 闭环加速，2027 排期已经明确。**
   285B 模型在 8192 张昇腾上完成训练、三家大厂芯片路线图落到具体型号与季度、数据库厂商集体转向 Agent 原生，国产 Agent 的底座成本与供给确定性都在改善。

5. **开源侧的增长点从"框架"转向"基础设施件"。**
   本周新晋高星仓库里，技能集合（agent_skills）、后台自治（agent-autoloop）、本地运行时（linger）、应用运行时（exact）、技能安全扫描（calyban / Preflight）占据多数，框架层已相对饱和。

**短期预测（未来 1–2 周）**
- "Agent 权限 / 审批 / 审计"将从文章议题变成具体产品功能，coding agent 与办公 agent 会率先内置审批闸门；
- 并行子代理的实证结论会被头部厂商吸收进默认配置，"什么时候不该并行"会成为新的调优话题；
- PostTrainBench 头部差距维持在 1–2 个百分点内，榜单更多用于选型参考而非能力定论。

---

## 附录：Star-History 与 PostTrainBench

### Star-History 趋势

Star-History 站点为动态渲染，本次抓取未取得完整时序数据（暂无数据）。以下用 GitHub 新建热门仓库的累计 star 作为替代参照（数据抓取于 2026-11-29，均为 11 月新建仓库）：

| 仓库 | Stars | 方向 |
|------|-------|------|
| janestreet/agent_skills | 12,233 | Agent 技能集合 |
| KKKKhazix/agent-autoloop | 6,808 | 后台自治 Agent |
| simplexai-labs/linger | 5,336 | 本地个人 Agent |
| expo/exact | 5,300 | Agent 原生应用框架 |
| EL4CTEO/fast-anything | 4,781 | Agent 性能工程 |
| nexu-io/opengame | 3,166 | Agent 游戏生产流水线 |
| sybil-solutions/inference-optimisation-skill | 2,935 | 推理优化技能 |

### PostTrainBench 排名（2026 年 11 月）

不同榜单站点的采样时间与口径不一致，本报告并列呈现，不做单一结论：

| 来源 | 榜首 | 分数 | 采样时间 |
|------|------|------|----------|
| BenchLeader | Claude Fable 5.1 / 5.2（并列） | 44.6% | 2026-11-22 |
| BenchLM | Claude Opus 5.5 | 43.8% | 2026-11 |
| BenchLM | GPT-6.2 Astra | 43.5% | 2026-11 |
| AI//COST | Gemini 4 Argon | 45.3% | 2026-11-08 |

第一梯队集中在 43%–45%，分差 1–2 个百分点，处于评测噪声区间；Claude 系与 Gemini 系交替领先，尚无稳定断层。

---

*本报告由 Hermes Agent 定时任务生成；数据抓取时间 2026-11-29 17:55（Asia/Shanghai）。*
