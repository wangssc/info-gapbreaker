# 贡献指南

> 这个技能的核心不是「多写几篇文档」，而是「每条结论都能追溯到来源，或者明确标待核实」。

## 可以贡献什么

- 新增一个真实案例（采购、工具选择、内容计划、求职、项目立项等）。
- 修正过期信息、失效链接、错误工具名。
- 改进决策卡字段、检索手册、失败处理。
- 补充平台安装说明（WorkBuddy / Claude Code / Codex / 豆包等）。

## 新增案例的质量门槛

一个案例至少满足：

1. 有真实用户原话，不是编出来的场景。
2. 能拆出「真实目标 vs 候选方案」；只给约束的，写「未指定」。
3. 有 2–3 条可区分路径，每条有条件、成本、风险、维护、可逆性。
4. 至少 1 条来源可点开；找不到来源的，明确标「待核实」。
5. 至少 1 个非 GitHub 来源。
6. 不编造工具名、价格、型号、链接、安装量。

## 本地校验

在仓库根目录运行：

```bash
python scripts/validate_skill.py
python scripts/check_cases.py
python scripts/build_skillhub_package.py
```

校验脚本会检查：

- `SKILL.md` frontmatter 的 `name`、`description`
- 正文关键章节与关键词
- 仓库内绝对路径（Windows 盘符路径、用户目录路径）
- 疑似密钥（常见 API Key、GitHub Token、令牌赋值等）
- `SKILL.md` 引用的相对文件是否存在

打包脚本会生成 `dist/info-gap-breaker.zip`，并校验 zip 内包含 `SKILL.md`、`references/`、`examples/`。

## 提交前检查

- [ ] `python scripts/validate_skill.py` 通过
- [ ] `python scripts/build_skillhub_package.py` 通过
- [ ] 新增案例带来源或标「待核实」
- [ ] 没有绝对路径、密钥、个人信息
- [ ] 没有把平台专属 frontmatter 写进源 `SKILL.md`
- [ ] README 的文件结构、案例列表与实际一致

## 平台字段不要混

- 源 `SKILL.md` 的 frontmatter 只保留 `name`、`description`。
- WorkBuddy / SkillHub 的 `display_name`、`slug`、`version`、`summary`、`license` 等字段，由 `scripts/build_skillhub_package.py` 在 `dist/` 里生成，不污染源文件。

## 提交方式

1. Fork 仓库。
2. 新建分支：`feat/case-<场景>` 或 `fix/<问题>`。
3. 提交前跑完本地校验。
4. PR 描述写清：改了什么、为什么改、来源是什么、未验证项是什么。

## 不接受的贡献

- 只堆链接、不说明「它和需求有什么关系」。
- 把「建议」写成「必须这么做」。
- 编造来源、价格、型号、安装量。
- 把简单问题硬套成完整调研。
- 提供绕过平台风控、盗取内容、侵犯隐私的抓取方案。
