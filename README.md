# 信息差破壁 / Info Gap Breaker

> **你说的是想法，不是答案。**
>
> *Don't just do what I say. Show me what I don't know.*

一个给普通人的 Agent Skill：在 AI 按你的想法开干之前，先把「有没有人做过、别人怎么做、哪条路更适合你」摆到桌面上。

- 适用平台：WorkBuddy / Claude Code / Codex / 豆包等支持 `SKILL.md` 的 Agent
- 许可：MIT
- 版本：1.0.0

## 为什么需要它

AI 越听话，越容易在错误方向加速。

你说「我想用浏览器自动化脚本抓抖音视频做对标拆解」，普通 AI 直接开始写操作步骤。但你真正的目标是「看懂这条视频为什么火」，抓视频只是其中一条路。AI 没问、没查、没比较，就把你随口提的工具当成了终点。

信息差破壁不直接开干。它先拆出你真正想干的事，再去网上、GitHub 和技能库里找现成做法和更优解，把「你不知道的选项」摆到桌面上，让你拍板。

## 它做什么

一句话：**判断 → 拆题 → 四差扫描 → 比较 → 决策卡 → 你拍板。**

- **判断**：这件事背后有没有「选哪条路」的决策？没有，直接做，不硬套流程。
- **拆题**：把你说的方案和真实目标分开。你说的是候选，不是命令。
- **四差扫描**：
  - 存在差——有没有人做过？做到什么程度？有没有人踩过坑？
  - 方案差——别人怎么做？有没有更优解？
  - 成本差——时间、钱、学习、维护、风险各多少？
  - 可达差——你的账号、设备、权限、预算，能不能真把这条路走通？
- **比较**：2–3 条路径，逐条写条件、成本、风险、维护、可逆性。
- **决策卡**：真实目标、原方案、现成做法、2–3 条路径、每条的条件与风险、建议、需要你拍板的一个问题。
- **你拍板**：建议只是建议。你选哪条路，它才动手。

## 30 秒演示

同一句话：**「我想用浏览器自动化脚本抓抖音视频，做对标拆解。」**

**普通 AI：**

> 好的，打开浏览器，找到视频，右键下载……

直接开干，不问目标，不查替代方案。

**信息差破壁：**

> 你真正想要的是「看懂这条视频为什么火」，抓视频只是拿素材的一条路。
>
> 现成做法有三类：取流 + 转写 + 抽帧半自动、现成工具 / MCP 一键取流转写、纯手工截图记录。三条路的条件、成本、平台风控、维护量不一样。
>
> 决策卡如下，你选一条，我再动手。

| 路径 | 条件 | 成本 | 风险 | 维护 | 可逆性 |
|---|---|---|---|---|---|
| A 浏览器自动化 + 本地工具 | 会基础脚本、有登录态 | 低—中 | 平台风控、选择器失效 | 每期手动几步 | 高 |
| B 现成工具 / MCP | 会配、工具可用 | 低—中 | 接口失效、付费 | 偶尔更新 | 高 |
| C 纯手工 | 无 | 高（时间） | 无风控风险 | 无 | 高 |

> 拍板问题：你要的是「选题清单」还是「逐帧节奏脚本」？这决定抓多少、拆多细。

## 安装

**GitHub / skills.sh：**

```bash
npx skills add wangssc/info-gapbreaker --skill info-gap-breaker
```

**WorkBuddy：**

从 SkillHub 安装，或导入 `dist/info-gap-breaker.zip`。

**手动安装：**

把整个仓库目录放进你的 Agent 技能目录，确保根目录有 `SKILL.md`。

> 安装命令已写入实际 GitHub 仓库 `wangssc/info-gapbreaker`。

## 工作流（6 步）

1. **判断要不要启动**——背后有没有「选哪条路」的决策？没有，直接做。
2. **拆题**——真实目标 vs 你给的候选方案，用「为了…」写清；只给约束就写「未指定」。
3. **四差扫描**——存在差、方案差、成本差、可达差，逐个过。
4. **比较 2–3 条路径**——每条写条件、成本、风险、维护、可逆性。
5. **输出决策卡**——一屏到两屏，链接不超过 5 个，区分事实 / 推断 / 待核实。
6. **等你拍板**——你选了才动手，不静默换方案；不可逆动作再单独确认。

## 决策卡长什么样

```
你的真实目标：……（为了……）
你原来的方案：……（候选，不是命令）
别人怎么做：2–3 个现成做法，每个带来源与置信度
你可能不知道的选项：A / B / C
路径对比：条件 / 成本 / 风险 / 维护 / 可逆性
建议 + 什么情况下不建议
需要你拍板的一个问题
事实 / 推断 / 待核实
```

完整模板见 [`references/decision-card.md`](references/decision-card.md)。检索方法见 [`references/research-playbook.md`](references/research-playbook.md)。

## 4 个案例

1. **工具 / 内容**——[用浏览器自动化脚本抓抖音视频做对标拆解](examples/douyin-video.md)：拆出「看懂为什么火」，比较半自动、现成工具、纯手工三条路。
2. **采购**——[50 元内办公鼠标](examples/tool-choice.md)：把「预算」和「方案」分开，比较有线、无线、静音。
3. **内容创作**——[做一期 AI 科普视频](examples/content-plan.md)：比较全自建、复用模板、外包。
4. **元案例**——[把这个技能自己做出来](examples/meta-case.md)：用同一套流程，对比同类技能，决定走 GitHub + SkillHub 而不是只写提示词。

## 这个技能是怎么做出来的

它自己就是按这套流程做的：

1. 先查同类：`research-before-implementation`、`superpowers@brainstorming`、`smith-guidance`、`research-first`。
2. 发现它们大多解决「怎么做」，面向代码 / 产品需求；普通人场景（采购、内容、求职、工具选择）是空白。
3. 对比三条路：只写提示词、GitHub + SkillHub 发行包、再加落地页 / 宣传视频。
4. 选第二条：可安装、可校验、可迭代，维护成本可控。

完整过程见 [`examples/meta-case.md`](examples/meta-case.md)，同类对比见 [`docs/competitive-landscape.md`](docs/competitive-landscape.md)。

## 适用 / 不适用

**适用**——有真实目标、存在多条可行路径：

- 工具选择：「我想用 XX 工具来做 YY」
- 采购：「我想买 50 元内的办公鼠标」
- 内容创作：「我想做一期 AI 科普视频」
- 项目立项、求职路径、技术选型——一切「选哪条路」的场景

**不适用**——直接做，别硬套：

- 简单事实问答（几点了、这个字怎么写）
- 翻译、纯计算、文本格式化
- 没有选择空间的执行指令（打开这个文件、把这个字段改成 true）
- 你明确说「这次不用调研，直接做」——临时跳过，但会点一句「我跳过了什么验证」

## 边界

- 不替你做决定。建议是建议，拍板是你的事。
- 不编造来源。找不到就标「待核实」，不硬凑链接。
- 不堆链接。每个候选都说明「它和你的需求有什么关系」。
- 不把简单问题拖成调研报告。
- 涉及抓取 / 下载 / 批量采集，先确认平台条款、版权和隐私边界；不提供绕过风控、盗取内容、侵犯个人信息的做法。
- 涉及医疗、法律、投资、人身安全等高风险决策，只做信息整理与路径对比，不给结论性建议。

## 常见问题

**Q：每个任务都要走一遍，会不会很慢？**

不会。第 0 步就是判断：没有「选哪条路」的决策，直接做。只有真实存在多条路径时才启动。

**Q：它会不会替我做决定？**

不会。它给建议，但最后只有一个拍板问题；你选了才执行。你明确说「你帮我选」时，它才会给默认建议，并说明授权范围。

**Q：只能在某个平台用吗？**

方法平台无关。只要 Agent 能读 `SKILL.md`，就能用；WorkBuddy / Claude Code / Codex / 豆包都行。

## 文件结构

```
info-gap-breaker/
├── SKILL.md                      # 技能定义：触发条件、工作流、边界、失败处理
├── README.md                     # 你在看的这个
├── LICENSE                       # MIT
├── CONTRIBUTING.md               # 贡献与本地校验
├── references/
│   ├── decision-card.md          # 决策卡模板（字段固定）
│   └── research-playbook.md      # 10 分钟检索手册
├── examples/
│   ├── douyin-video.md           # 案例：工具 / 内容
│   ├── tool-choice.md            # 案例：采购
│   ├── content-plan.md           # 案例：内容
│   └── meta-case.md              # 案例：元案例（这个技能自己）
├── evals/
│   └── validation.md             # 校验记录与未验证项
├── scripts/
│   ├── validate_skill.py         # 仓库校验（标准库）
│   ├── check_cases.py            # 决策卡结构检查
│   └── build_skillhub_package.py # 生成 SkillHub / WorkBuddy 发行包
├── docs/
│   ├── skillhub-listing.md       # SkillHub 展示文案
│   ├── launch-post.md            # 发布帖
│   ├── competitive-landscape.md  # 同类对比
│   └── release-checklist.md      # 发布前检查清单
├── .github/workflows/validate.yml
└── dist/                         # 发行包（构建产物，不进 git）
```

## 本地开发

```bash
python scripts/validate_skill.py
python scripts/check_cases.py
python scripts/build_skillhub_package.py
```

校验脚本只依赖 Python 标准库；`check_cases.py` 检查 4 个案例的决策卡结构；打包脚本会生成 `dist/info-gap-breaker.zip`。

## 贡献

见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。新增案例时，必须带来源或明确标「待核实」，不能编造工具名、价格和链接。

## License

MIT。作者：@wangssc。

---

## English Summary

Info Gap Breaker is a skill for people who ask AI to "do X with tool Y" — when Y is just one option, not the answer. Before executing, it separates your real goal from the method you mentioned, scans for existing solutions and better alternatives (existence, approach, cost, accessibility), and outputs a decision card with 2–3 paths, each with conditions, risks, and reversibility. You pick the path; only then does it act. It won't fabricate sources, won't decide for you, and won't force the full workflow on simple questions. Built for non-programmers: buying a mouse, picking a tool, planning content — not just code.
