# 校验记录

> 只记录实际跑过的命令与结果；没跑过的不写成已验证。

- 日期：2026-12-02
- 环境：Windows + PowerShell 7.6.4；Python 3.13.18；Node `npx skills`
- 仓库根：相对路径 `.`

## 已跑通

| 命令 | 结果 | 退出码 |
|---|---|---|
| `python scripts/validate_skill.py` | 46 项 PASS，0 FAIL | 0 |
| `python scripts/validate_skill.py --self-test` | 故意构造的坏仓库被拒绝（缺文件、坏 name、短 description、缺关键词、绝对路径、疑似密钥均被检出） | 0 |
| `python scripts/check_cases.py` | 4 个案例的决策卡结构全部 PASS | 0 |
| `python scripts/build_skillhub_package.py` | 生成 `dist/info-gap-breaker/` 与 `dist/info-gap-breaker.zip`，zip 内 10 个文件 | 0 |
| `npx skills add . --list` | `Local path validated`，`Found 1 skill: info-gap-breaker` | 0 |
| 解压 `dist/info-gap-breaker.zip` 后在其根目录跑 `npx skills add . --list` | `Local path validated`，`Found 1 skill: info-gap-breaker` | 0 |

## 打包内容

`dist/info-gap-breaker.zip` 内包含：

- `info-gap-breaker/SKILL.md`
- `info-gap-breaker/README.md`
- `info-gap-breaker/LICENSE`
- `info-gap-breaker/CONTRIBUTING.md`
- `info-gap-breaker/references/decision-card.md`
- `info-gap-breaker/references/research-playbook.md`
- `info-gap-breaker/examples/douyin-video.md`
- `info-gap-breaker/examples/tool-choice.md`
- `info-gap-breaker/examples/content-plan.md`
- `info-gap-breaker/examples/meta-case.md`

## 独立审查后已修的项

A1（Claude Code）做了静态独立审查，提出 2 个发布前必须修项与若干低危项。已处理：

- `evals/validation.md` 缺失 → 本次补上，并写进 `validate_skill.py` 的必检文件。
- `.gitignore` 只忽略 zip、未忽略解包目录 → 改为 `/dist/`。
- 元案例决策卡缺「别人怎么做」字段 → 已补进卡内，并保留真实来源。
- 打包脚本隐含 Python ≥ 3.10 → 改用 `open(..., newline="\n")`，兼容更低版本。
- `description_zh` 与 `summary` 同值 → 改为不同长度的两份文案。
- 3 个案例「别人怎么做」零可点链接 → 各补至少 1 个稳定官方来源（Playwright、Whisper、FFmpeg、京东、CapCut）。

## 未验证 / 不能写成已验证

- **GitHub 发布**：未创建公开仓库、未 push、未跑云端 Actions；本地等价命令已通过。
- **SkillHub / WorkBuddy 上传与审核**：未上传、未审核；平台字段按文档生成，但是否被平台完全接受需上传后确认。
- **干净机器安装**：未在第二台机器跑 `npx skills add <owner>/info-gap-breaker`；`<owner>` 仍是占位。
- **案例语义**：`check_cases.py` 只检查决策卡结构，不校验事实真伪；3 个普通案例的具体价格、平台规则、工具可用性仍需按当日数据核实。
- **dist 子目录的 skills CLI 识别**：`npx skills add ./dist/info-gap-breaker --list` 会走 git clone 路径并失败；这不影响 GitHub 仓库根识别，但 WorkBuddy 导入 zip 需在平台上实测。
- **作者与 License**：作者仍为 WTL，MIT 尚未由用户最终确认。
