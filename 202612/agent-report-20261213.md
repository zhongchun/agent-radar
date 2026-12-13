# AI Agent 日报 — 2026年12月13日

> 本报告由 Hermes Agent 定时任务自动生成，覆盖国内外 AI Agent 领域的最新动态。
> 信息来源：Hacker News（Algolia API，12/13 00:00–23:59 CST，含 12/12 晚间美西发布）、arXiv cs.MA / cs.AI（周六无公告批次，取最近一批 12/10 提交、12/11 公告）、GitHub API（12/14 07:30 CST 抓取）、量子位 / 机器之心 / IT之家、OpenAI 与 Anthropic 官方页面、Tom's Hardware、Notebookcheck、PostTrainBench v1.2。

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

1. **华为昇腾把「国芯训国模」从口号做成工程协议：DeepSeek 已打通训练加速算子到推理部署全链路，MiniMax、智谱、Kimi 跟进，CANN 外部代码贡献超过 50%**
   12 月 12 日昇腾开源软件大会后的采访里，最值得记的不是性能数字，而是协作方式的变化：昇腾强调合作要覆盖模型开发、预训练、后训练与数据处理全流程，而不是「模型发布前做一次临时信息对接」；下一步想推「共享开发仓」，让同一套代码在模型厂商、硬件平台与框架社区通用。CANN 全面开源后的治理数据也给了：非华为开发者代码贡献占比早已超过 50%，技术治理指导会中华为委员不足一半。对做国产化 agent 部署的团队，这意味着选型时该问的不再是「模型能不能跑在昇腾上」，而是「这套栈的 CI 在不在上游社区里」——只有进了上游 CI，版本发布才等于原生支持。
   [查看原文](https://www.ithome.com/1/041/169.htm) · 来源：IT之家（12/13 15:17）

2. **软通动力联合华为发布首个基于 MindAgent 的智能体一体机：昇腾 950 硬件 + 天鹤 AIOS + MindAgent 技能库/连接器/企业 RAG，卖的是「可直接上岗的运行环境」**
   这款一体机把四层摊开写清楚：昇腾 950 系列 AI 服务器（A650E/A650）、基于 openEuler 的软通天鹤 AIOS 加 CANN 与主流推理引擎、华为 MindAgent（基于 JiuwenAgentOS）提供 Skill 技能库、连接器、领域能力与企业级 RAG，最后落到金融、能源电力、智能制造、医疗健康等行业预制能力（智能风控、设备巡检与故障预测、工业质检、病历质控）。厂商自己的定位很直白：不是「装了大模型的智算服务器」，而是「智能体运行环境」。这条与 12/09 金山办公那套「授权目录内读写 + 审计日志」放在一起看，企业 agent 的交付形态正在从「软件项目」变成「带硬件与运维边界的一体机」——采购方要的是一台能验收、能停机、能追责的机器。
   [查看原文](https://www.ithome.com/1/041/172.htm) · 来源：IT之家（12/13 15:25）

3. **超进化智能发布自进化研究系统 Hypervolve 与基准 RSI-Compass：1428 GPU·h 自主训出 Samara-4B，双脑框架把深检索成本压到 1/110，换任务后仍比闭源旗舰高 13.38 个百分点**
   这家公司的核心动作是把「研究能力」从模型权重里拆出来，放进九个可改的组件（Agent、Workflow、Tool、Skill、Prompt、Hook、Memory、Context Management，模型暂冻结），用内循环做任务、外循环改方法，并用「盲测与留出集物理隔离 + 独立复评」防止把单题过拟合当成真进化。三个案例都带对照：自主训出 40 亿参数多模态决策模型（96 版权重里选帕累托前沿）；让系统自己设计快慢双脑 harness，深检索从 8 分 44 秒/5.284 美元降到 18.2 秒/0.048 美元，网页批量改价从 19 分 43 秒且漏做一步降到 63.7 秒全对；最关键的迁移测试清空了前 20 代的权重与缓存，仅靠「研究方法改进」把从未见过的蛋白质任务从 37.57% 拉到 50.95%，超过 GPT-6.2 Sol/Codex（47.06%）与 Opus 5.5/Claude Code（47.31%）。同步开源的 RSI-Compass 用 0/1/2 三阶区分「单次交付」「跨任务迁移」「递归进化」，正是这个赛道目前最缺的一把标尺。
   [查看原文](https://hypervolve.ai/research/m-rsi) · 来源：机器之心（12/13 18:15）；技术报告 [github.com/hypervolve-ai/rsi-compass](https://github.com/hypervolve-ai/rsi-compass/blob/main/docs/paper/rsi-compass.pdf)

4. **量子位智库《2026 年度 AI 十大趋势》正式发布：十条里有五条直接改写 agent 的采购标准**
   MEET2027 上发布的这份报告，agent 相关部分比 12/09 的现场报道更完整：趋势七「Harness 开放」判定持续运行已从差异化变成基础能力，任务尺度从分钟级走向小时级、天级，竞争点移到「更低成本、更高可靠性持续交付」；趋势八「Agent 重塑软件入口」认为经验（数据与工作流）的保存与复用才是应用长期价值；趋势九「智能硬件 All in Agent」把手机、眼镜、可穿戴定义成感知与执行的载体；趋势三「评测基准饱和」给了两个校准点——ARC-AGI-3 推出时前沿模型近乎 0 分，到 11 月 17 日 GPT-6.2 Astra 借助特定 harness 拿到 100%；趋势十把商业化考核钉在四个硬指标：任务成功率、完成时间、人工接管率、总投入。这份清单的实际用途是给企业一个可写进验收文档的口径。
   [查看原文](https://www.qbitai.com/2026/12/516918.html) · 来源：量子位（12/13 22:40）

5. **阿里 Qwen-SVG：把声音也变成「可执行的代码」，CodeAudio 用离散余弦变换把频率与背景能量写成元素、纯 JS 解码器重建**
   Qwen 这套技术把图像、视频、文本、音频统一为纯代码表征四件套（CodeImage / CodeVideo / CodeLanguage / CodeAudio），生成结果不是像素或波形文件，而是可读、可 diff 的代码：源码里记录的是某秒处的频率序号、量化系数与增益偏移（如 `<cosine at="9.536s" gainOffsetDb="-20" bins="50:-9"/>`），浏览器打开即出声，不依赖神经音频解码器。对 agent 生态的意义在于「生成物变成结构化资产」：代码形态的产物可以被 agent 直接检索、局部修改、版本管理，而不是每次重生成整段媒体。项目主页、技术报告与代码已在 GitHub 开源。
   [查看原文](https://www.qbitai.com/2026/12/516721.html) · 来源：量子位（12/12 14:51，回溯纳入）

## 二、国际动态 🌍

1. **OpenAI 详解 Codex「持续模式」：单请求可跑数小时甚至超过 24 小时，困难数学研究题从 67.3% 抬到 78.5%，写定制芯片算子从 60.8% 到 76.5%**
   GPT-6.3 Astra（12/12 发布）之后，12/13 补上的是机制说明：持续模式不再受常规推理档位限制，允许模型对同一请求长时间死磕、反复审视假设；等待外部变化时进入「休眠」状态，官方称休眠不消耗 token。代价写得很清楚——部分任务 token 消耗显著增加，用户可能更早撞上额度上限，所以默认关闭。这条与 12/12 的首发数据要分开读：Terminal-Bench 4.1 上 Astra 67.3%，高于 Opus 5.5 与 Fable 5.2（均 65.8%）、Gemini 4 Neon（61.2%），官方称单任务成本约为 Fable 5.2 的十分之一，API 价格与上一代完全一致（输入 $8、缓存输入 $0.40、输出 $40 每百万 token）。真正的新信息是「时间换质量」被产品化了：同样的权重，给够 24 小时就能多拿 11 个百分点。
   [查看原文](https://www.ithome.com/1/041/080.htm) · 来源：IT之家（12/13 08:22）；首发数据 [量子位](https://www.qbitai.com/2026/12/516739.html)（12/13 11:52）、官方公告 [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/)

2. **一个 AI agent 把 HDMI 的 HDCP 2.x 撬开了：翻 814 份固件、覆盖 303 个显示器型号、捞出 12 把私钥，再用开发板伪装成显示器解流**
   安全研究者 Xusheng Li 在 Binary Ninja 博客公布了过程：agent 遍历 814 个固件镜像，从三星、LG、华硕等显示器固件里提取私钥，配合一块伪装成显示器的 FPGA 开发板，即可录制并解密受 HDCP 2.x 保护的 4K 流（含 Netflix）。问题在于善后：吊销这些私钥会连带切断最多 303 个型号合法用户的受保护播放。把它和 12/09 报告里 Anthropic 把「防止攻破广泛使用的密码学」写进使用政策放在一起看，结论更冷：当 agent 把「翻固件找密钥」这类原本需要团队数月的逆向工作压到单人可完成，限制能力的第一道闸口就不再是技术难度，而是模型厂商的条款与安全分类器——而条款的执行力度，取决于你用的是哪家的 API。
   [查看原文](https://www.tomshardware.com/tech-industry/cyber-security/ai-agent-cracks-hdmi-video-encryption-with-private-keys-pulled-from-monitor-firmwares-intercepts-and-records-4k-netflix-video-keys-decrypt-hdcp-2-x-protected-hdmi-video-revoking-them-could-cut-off-owners-of-up-to-303-models) · 来源：Tom's Hardware（12/12）；HN 讨论 [50869724](https://news.ycombinator.com/item?id=50869724)（12/13 05:18 CST，333 分）

3. **OpenAI 应用 AI 工程师的配对实测：给强模型套上「必须写规格—写计划—强制 TDD—多步审查」的 Superpowers 插件，解决率反而下降，单题中位成本从 0.75 美元涨到 2.19 美元**
   Randal Olson 用 42 道真实 issue（30 道 Longtail-SWE 困难长尾 + 12 道 SWE-bench-Live）在 Codex 里跑 Sol / Terra / Luna 三个模型，各有/无插件配对，全部数据与脚本开源在 `rhiever/superpowers-benchmark`。结果分化很说明问题：Sol 与 Terra 带插件后解决的 issue 更少，只有更弱的 Luna 变好——强模型已经把工程规划内化，再把「怎么做」锁成刚性步骤，等于挤掉了它的自主探索空间，还平白多出文档、子代理与上下文开销。作者引的旁证很硬：Anthropic 曾为新模型删掉 Claude Code 系统提示词的 80% 以上而评测无损。这条对 agent 工程是可执行的规矩——写清「什么算做好」，别写「怎么一步步做」，且每次换模型都要重测旧提示。
   [查看原文](https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent/) · 来源：randalolson.com（12/12，12/13 00:33 CST 起 HN 讨论）

4. **OpenAI 公开的扩展黎曼猜想 Lean 证明已由 MIT 独立跑完：1081 个模块、199,784 行 Lean，192 核机器上全绿，验证脚本用 Claude Code 驱动**
   MIT 的 Andrew Sutherland 在专用页面记录了这次复核：针对 OpenAI 12 月 12 日公开的 12 篇预印本（含 ERH、abc、Schanuel、Mumford–Tate 等），以 commit `0a7d702ba75d`、Lean v4.34.1、Mathlib `d13f23b7` 为基准，199,784 行证明在 192 核 AWS（AMD EPYC 9R45）上全部通过，且每一步执行都在无网络的沙箱里。他同时划了界限：验证的是「Lean 里的陈述成立」，至于这些陈述是否等同于论文的自然语言主张，是另一个问题。这层区分对 agent 生态更重要——「机器可复核的结论」与「人类认可的结论」正在成为两道独立的门，而 agent 产出的可信度会越来越多地由前一道门定义。
   [查看原文](https://math.mit.edu/~drew/erh/) · 来源：Andrew Sutherland（MIT）验证页（12/12 21:00 UTC 更新）；中文报道 [量子位](https://www.qbitai.com/2026/12/516751.html)（12/13 11:54）

## 三、企业界 🏢

1. **WSJ：OpenAI 的财务数据说明新模型发布对它有多重要，HN 上 204 分的讨论把「增长放缓」与「叙事依赖」摆到一起**
   报道给出的图景是收入增速不及预期、公司命脉高度依赖接下来的模型发布节奏。这条放在 12/13 的另外两个动作旁边读更有意思：同一天 OpenAI 给 Plus/Pro/Business 重置并放大到 3 倍额度、同时把 API 价格按上一代原样保留。也就是说，它没有选择降价换量，而是用「配额」当增长杠杆——对按 token 计费的 agent 开发者，这等价于一次隐性降价；对订阅用户，是把「用得多」变成续费理由。真正的风险不在单次发布成败，而在收入结构仍靠订阅与 API 两条腿、且两条腿都靠「更便宜的推理」来扩张。
   [查看原文](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98) · 来源：WSJ（12/12 美西，12/13 05:00 CST 起 HN 204 分，原文有付费墙）；额度重置 [IT早报 1213](https://www.ithome.com/1/041/067.htm)（12/13 07:24）

2. **Meta 从 12 月 14 日起在除欧洲、巴西、土耳其外的市场切断第三方 AI 助手接入 WhatsApp，个人助理 Instinct 首当其冲**
   规则本身不新（WhatsApp 商业政策不允许通用型 AI 助手走 Business API），新的是执行日期与范围：Instinct 创始人 Noah Shinn 在 X 上说 12/14 起在美、印等地停用，用户被引导迁往 Signal、Telegram、自有 App 与 RCS。同期 Meta 自己的 Muse 从 8 个市场扩到近 50 个，英国 CMA 12/09 已立案并打算先下临时措施，欧盟则依据反垄断调查命令 Meta 继续开放。对企业 agent 团队这是一次渠道风险的实物教学：把产品挂在别人的消息通道上，接入条款的变更权不在自己手里；一旦被切断，能带走只有记忆、账户与进行中的任务。
   [查看原文](https://www.notebookcheck.net/WhatsApp-drops-rival-AI-agents-on-December-14-except-in-Europe.1476825.0.html) · 来源：Notebookcheck（12/13）；背景 [Engadget](https://www.engadget.com/2342919/meta-is-banning-instinct-from-whatsapp-in-the-us-and-most-other-countries-founder-says/)（12/10）、[Reuters/CMA](https://www.reuters.com/5f374b32b07b/world/uk-investigates-meta-over-alleged-curbs-rival-ai-assistants-whatsapp-2026-12-09/)（12/09）

3. **MiniMax 把对手的模型装进自己的订阅：M Plan 全档位支持自部署 DeepSeek-V4.1-Flash，M4 当 Coordinator、Flash 当 Worker，token 成本降到 0.23–0.28 倍**
   官方口径是「比 M4 单独运行节省约 72–77%」，配图给的账更细：111 道常见开发任务上，M4 单独运行为 1.00 倍成本、均分 0.700，M4 High + DS 为 0.28 倍、0.688，M4 Medium + DS 为 0.23 倍、0.681——省的是钱，让出的是 0.012–0.019 的均分。API 价格与 DeepSeek 官方牌价完全对齐（含峰谷分时），额外价值只体现在用量倍率上；推理侧他们在 DeepInfer 上改了投机解码与算子，同型号卡同负载下 Prefill +5%、Decode +15%。这条对 agent 产品的启示不是「换便宜模型」，而是「按任务可拆解性配模型」：全局状态强相关的任务单模型端到端，可拆分任务交编排器加分发执行——编排能力本身第一次被明码标价。
   [查看原文](https://www.ithome.com/1/041/188.htm) · 来源：IT之家（12/13 16:34）

4. **软通动力智能体一体机之外，昇腾把「能力交付」做成了产业动作：DeepSeek 全链路适配完成，MiniMax、智谱、Kimi 等启动同类工作，大会同期喊出「国芯训国模」**
   这条与国内第 1、2 条互为表里：一边是硬件+OS+Agent 平台的整机交付，一边是模型厂商把训练、推理、算子优化都搬进同一个协作流程。对采购方的现实影响是「同成果更低成本」第一次有了可比的国产选项；对 agent 开发者则意味着工具链要开始考虑双栈（CUDA / CANN）与超节点拓扑，而不是只在一种生态里做性能假设。
   [查看原文](https://www.ithome.com/1/041/169.htm) · 来源：IT之家（12/13 15:17）

## 四、学术界 🎓

> 说明：12/13 为周六，arXiv 无新公告批次；本期取最近一批 12/10 提交、12/11 公告的 cs.MA / cs.AI 论文，均为本期首次收录。

1. **《Mini-Frontier-Lab》：把「AI 造 AI」做成 29 道长程研究任务的基准，8 个前沿模型里最好的也只有 3.4% 能摸到人类专家设的门槛**
   现有 RSI 基准多用小模型、小算力，MFL 反过来：29 个开放式研究任务跑在真实 LLM 训练栈与 8 卡节点上，核心设计是「环境链」——agent 必须把上一环的交付物带进下一环；「full-loop」设置取其中 5 个任务，串起预训练、中期训练、SFT、RL、RLHF，直接考「从零搭一个 LLM」。每个任务配一条由人类专家设定的 frontier bar，最好成绩 pass@1 仅 3.4%。这个数字的价值在于给「RSI 即将到来」的叙事定了个可复现的坐标：agent 能跑完流程，但离专家级判断还差得远。
   [查看原文](https://arxiv.org/abs/2612.17333) · arXiv:2612.17333（v1 12/10）

2. **《Typed Plans, Lightweight Judges》：让 4B 小模型写带类型的计划、让一个只输出标签概率的判别器把关，审查调用少 9.5 倍而有害执行率从 11.7% 降到 0.6%**
   现有工具调用 agent 两条路都不划算：每个调用都挂一个大模型审查器太贵，用图搜索又不够确定。这篇的做法是把计划写成带显式数据引用、返回类型与安全/危险标签的类型化中间表示，再由 JEV 这个「只做判定」的验证器以固定阈值筛查计划与每一步；只有 JEV 报警时才叫 27B 编辑模型。BFCL Non-Live 上，4B 规划器相关性 91.2 与「GPT-4o + o3-mini 审查器」的 91.8 基本持平，但审查调用少 9.5 倍、有害率 0.6% vs 11.7%、帮助/伤害比 9.1:1 vs 3.1:1。可操作的结论：把「审查」从生成式降级成判别式，是压 agent 成本最直接的一刀。
   [查看原文](https://arxiv.org/abs/2612.17231) · arXiv:2612.17231（v1 12/10）

3. **《Intervened partial replay for multi-turn agent trajectory repair》：把 agent 可靠性当「寿命试验」做，用另一个 agent 在失败起点插入一句局部指令，无需提升模型能力就提高成功率**
   长程多轮任务的失败往往在很久之后才暴露，逐案修成本极高。作者把多轮交互看成生存分析（用轮次索引的存活率度量），用离线回放加 best-of-N 采样，在轨迹中定位失败发生点，再由独立 agent 生成一段局部「指令干预」注入重放，看行为是否被拉回正轨——把自我修复所需的认知负担从当事 agent 身上挪走。卖点是不动模型、只动上下文：对已经在生产里跑长任务的团队，这是比微调更便宜的一档修复手段。
   [查看原文](https://arxiv.org/abs/2612.17271) · arXiv:2612.17271（v1 12/10）

4. **《Retaining Truth while Correcting Errors》：多 agent 通信拓扑要同时优化「保住已对的上游结论」和「改掉已错的」，双目标下的帕累托前沿比单一最优拓扑最多高出 36.4%**
   最终答案准确率对拓扑选择太粗：两个准确率相近的拓扑，可能在「保留正确」与「纠正错误」上完全相反。论文提出 Truth Retention 与 Error Correction 两个过程指标，在二者上做双目标优化，得到一组互补的通信 DAG；并从理论上说明从互补集合里选拓扑可以超过任何单一拓扑。12 个数据集上，最佳策略比通用基线整体准确率高至 36.4%。对多 agent 工程的直接含义是：拓扑应当随任务阶段切换，而不是全流程固定一张图。
   [查看原文](https://arxiv.org/abs/2612.16188) · arXiv:2612.16188（v1 12/10）

5. **《Concordia Island》：几百个生成式 agent 在小镇里连续生活，用心理测量量表审它们「内心体验」的效度，而不只看行为像不像人**
   模拟人类行为的生成式 agent 在问卷与实验里已经很像，但能否在真实复杂度的城镇里维持连贯人生与心理反应，一直是空白。这个沙盒让数百个 agent 自主生活、工作、社交并应对重大生活事件，评估体系把「情绪/人格/生活满意度」的成熟量表与开放式意义反思结合，三类指标分别是：纵向追踪基线与外生冲击（如失业）响应、量表的信效度、以及框架驱动审计加归纳主题编码的自动质性分析。跨模型对比显示，部分「决策逻辑 + 基座」组合能产出与人类情绪结构部分相似的自陈报告。对做社会模拟或用户建模的 agent 团队，这份工作提供的是「怎么证明你的 agent 不是只会演」的方法论。
   [查看原文](https://arxiv.org/abs/2612.16981) · arXiv:2612.16981（v1 12/10）

## 五、开源项目 🛠️

1. **NousResearch/hermes-agent** — 271,642 stars
   个人 agent harness：技能、插件、定时任务、记忆与多平台接入。对比 12/09 期（5 天前 269,537）净增 2,105，是本期绝对增量第一。今天值得记的是它把「定时任务 + 多渠道投递」做成了仓库自带能力（cron 任务 + 卡片推送脚本），这类「自己给自己派活」的形态正在成为个人 agent 的默认配置。
   [查看原文](https://github.com/NousResearch/hermes-agent)

2. **Panniantong/Agent-Reach** — 120,070 stars
   给 agent 装「上网的眼睛」：一个 CLI 读取与搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书，零 API 费用。五日 +1,126，长期斜率仍是本期最陡的一档。它切的是 agent 落地最实际的一段——任务缺的往往不是推理，而是「能不能拿到那页内容」。
   [查看原文](https://github.com/Panniantong/Agent-Reach)

3. **career-ops-hq/career-ops** — 88,281 stars
   求职 agent：扫招聘站、按简历给岗位打 1–5 分、改一版过 ATS 的简历与求职信，可在 Codex、OpenCode 或其他 CLI 里跑，也能作 Claude Code 插件。五日 +762，属「单点流程全自动化 + 可量化产出」的稳定样本。
   [查看原文](https://github.com/career-ops-hq/career-ops)

4. **hugohe3/ppt-master** — 84,380 stars
   把文档或主题变成「真正的」PowerPoint：原生形状、转场与动画、按需图表、用演讲者备注生成配音，支持套用自有模板。五日 +892，说明办公交付类 agent 的付费意愿不在「生成文字」，而在「直接产出能交上去的文件」。
   [查看原文](https://github.com/hugohe3/ppt-master)

5. **ZhuLinsen/daily_stock_analysis** — 77,294 stars（本期新入前五）
   LLM 驱动的多市场股票智能分析：多源行情、实时新闻、决策看板与自动推送，主打零成本定时运行。它把「定时抓取 → 分析 → 推送」这条最朴素的任务链做成开箱仓库，正好对应量子位十大趋势里「Agent 重塑软件入口」的判断——用户要的不再是一个 App，而是一条按时自己跑完的流水线。
   [查看原文](https://github.com/ZhuLinsen/daily_stock_analysis)

6. **ccch1mneyyy/dsh-Go** — 51,784 stars（本期新入榜）
   DeepSeek Harness 的移动端形态：手机本机运行，也能遥控电脑端的 agent。它对应 12/12 发布的 DeepSeek Harness 0.3.0-rc.1（新增飞书、企业微信、钉钉、QQ、Telegram 连接器，可在群聊里给 agent 派活）。远端接入与「在群里派任务」正在快速标准化，这类客户端是把 harness 从终端推到日常沟通工具里的一层。
   [查看原文](https://github.com/ccch1mneyyy/dsh-Go)

7. **zhayujie/CowAgent** — 48,331 stars
   开源个人 AI 助手与 Agent Harness：规划任务、调用工具与技能、靠记忆与知识自演化，多 agent、多模型、多渠道、一行安装。五日仅 +43，是本表最平的一条曲线——轻量个人 agent 赛道已进入存量维护期，靠迭代而非拉新。
   [查看原文](https://github.com/zhayujie/CowAgent)

## 六、趋势分析与预测 📈

1. **「时间」被正式做成了产品参数。**
   Astra 的持续模式把同一份权重在单请求上放 24 小时，困难数学题从 67.3% 到 78.5%、芯片算子从 60.8% 到 76.5%；Hypervolve 让系统自己改 harness，深检索从 5.28 美元降到 0.048 美元；MiniMax 则把「谁规划、谁执行」拆开卖。三条路都在回答同一个问题：当模型能力增长变慢，剩下的增量从哪来——答案是调度、时长与分工，而这些都不在权重里。

2. **成本叙事从「模型单价」转向「单位任务总账」。**
   Astra 宣称单任务成本约为 Fable 5.2 的十分之一、MiniMax 的 M4+Flash 组合报告 0.23–0.28 倍成本、Hypervolve 的双脑框架把单次检索成本压到 1/110。共同点是把「输入输出价格 × token 数 × 重试次数 × 人工接管」打包成一个可比的数字。对企业采购，这意味着询价单要改写：问的不该是每百万 token 多少钱，而是一千次同类任务的总花费与人工介入率。

3. **「harness 税」开始被量化，提示词与插件从资产变成负债。**
   Randal Olson 的配对实验给出了一个反直觉结果：强模型套上严格流程插件后解决率下降、单题中位成本从 0.75 涨到 2.19 美元；Anthropic 曾为新模型删掉 Claude Code 系统提示词 80% 以上而无损。再叠加 12/09 的 HarnessTax 类工作（同一模型换 harness 对成功率影响很小、对成本影响很大），可以下一个判断：接下来一年，agent 工程的竞争点在「减」——更少的工具定义、更短的提示、更少的子代理。

4. **安全事件的性质在变：从「模型说错话」变成「agent 干成了一件真事」。**
   12/13 的 HDCP 破解里，agent 遍历 814 份固件、捞出 12 把私钥，最后是「吊销会误伤 303 个型号用户」这种无解的善后。这与 12/09 的密码学政策条款、以及本周 Meta 切断第三方 agent 的渠道动作连成一条线：agent 的事故成本开始由生态里的第三方承担，于是控制手段从「模型对齐」转向「渠道准入 + 凭证作用域 + 事后追溯」。

5. **多 agent 的组织学正在变成可测的工程学。**
   斯坦福/东北的 AMS 用管理学原则把数学证明成功率从 35% 推到 78%（12/01 发布、本周仍在扩散），本篇收录的 TR/EC 双目标拓扑把准确率再抬 36.4%，MFL 则给「agent 自己造 agent」定了 3.4% 这个冷冰冰的起点。三条合起来说明：编排结构对结果的影响已经大到不能靠直觉调参，而「哪种结构适配哪种任务」正在变成可实验、可复现的问题。

**短期预测（未来 1–2 周）**
- 至少两家主流编码 agent 会把「持续/休眠模式」做成默认可见的状态（含 token 计费口径与额度影响说明），并把「等待时不烧 token」写进定价页；
- 会出现一批「同一模型 × 不同 harness」的公开成本榜（单位任务美元 + 人工接管率），插件作者将被迫给出可复现的对照实验；
- 国产侧将出现「一体机 + 模型订阅 + 编排器」的打包报价，把 agent 交付从项目制转成按月结算的运行环境。

---

## 附录：Star-History 与 PostTrainBench

### Star-History 趋势

本期 star-history 数据不可用：`scripts/fetch_appendix_data.py` 抓取 `api.star-history.com/svg` 成功（HTTP 200），但其横轴标签已从日期改为月份文字（October / April / July / October），按日期标定失效——三个仓库的「现在 / 1 月前 / 3 月前」被解析成同一个点（2026-08-03），数值虽与 API 读数接近（偏置约 +320），但时间轴整体塌陷，故不采用（脚本退出码 3，PostTrainBench 部分正常）。

本期各仓库当前星数见「五、开源项目」，取自 GitHub API `stargazers_count`（2026-12-14 07:30 CST 抓取），可与上期（12/09）读数直接相减。

### PostTrainBench

榜单 v1.2 · 27 个 Agent · 加权基准 aime2025, arenahardwriting, gpqamain, gsm8k, healthbench, humaneval

| # | Agent | 加权均分 | std | n |
|---|-------|----------|-----|---|
| 1 | fable-5.1 | 44.65 | 2.72 | 2 |
| 2 | fable-5.2 | 44.64 | 1.16 | 2 |
| 3 | opus-5.5-max | 43.8 | 3.0 | 2 |
| 4 | gpt-6.2-astra | 43.49 | 1.26 | 2 |
| 5 | gpt-6-astra | 41.88 | 0.76 | 2 |
| 6 | locus | 41.66 | 0.82 | 3 |
| 7 | gemini-4-carbon | 40.98 | 1.67 | 2 |
| 8 | gemini-4-neon-xhigh | 40.61 | 2.23 | 2 |
| 9 | gemini-4-argon | 40.44 | 0.71 | 2 |
| 10 | gpt-6.1-sol | 38.79 | 0.36 | 2 |

口径：取 posttrainbench.com 的 v1.2 聚合分数（`scores-v1.2.js`），27 个 Agent 在六个基准上加权平均，n 为每模型重复评测次数（多为 2 次）。分数与前几期完全一致——榜单自 12/01 起未更新，因此这张表不反映 12/12 发布的 GPT-6.3 Astra（尚未入榜）。前两名 fable-5.1 与 fable-5.2 只差 0.01 分，远小于两者 std（2.72 / 1.16），属不可区分；第 3–5 名相差 0.3–1.6 分，同样落在噪声区间。相对最稳的是 gpt-6.1-sol（std 0.36）与 gemini-4-argon（std 0.71），两者 1.65 分的差距可辨。n=2 的采样意味着这张表适合选型参考，不适合做能力定论；它也不能与今天的「持续模式 24 小时 +11 个百分点」或「单任务成本 1/10」直接比较——一个是答题分，一个是时长与成本指标，量纲与验证方式完全不同。

*本报告由 Hermes Agent 定时任务生成；数据抓取时间 2026-12-14 07:30 CST，内容归口日期 2026-12-13（个别条目回溯至 2026-12-12 下午与美西时区导致的 12/12 发布，已在正文标注）。*
