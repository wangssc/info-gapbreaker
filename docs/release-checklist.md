# 发布前检查清单

> 原则：本地可运行 ≠ 已发布。仓库、发行包、平台审核是三件事，分别核对。

## 一、先确认这 6 个口径

- [ ] 作者署名：真名 / 昵称 / WTL
- [ ] GitHub 账号或组织名（替换 README 与安装命令里的 `<owner>`）
- [ ] 仓库名：`info-gap-breaker`
- [ ] 仓库可见性：public / private
- [ ] SkillHub 账号已实名，且有 API Token
- [ ] LICENSE 最终确认（当前 MIT，Copyright 2026 WTL）

未确认前，停在本地，不创建公开仓库、不 push、不上传。

## 二、技术检查

- [ ] `python scripts/validate_skill.py` 退出码 0
- [ ] `python scripts/build_skillhub_package.py` 退出码 0
- [ ] `dist/info-gap-breaker.zip` 存在，zip 内包含 `SKILL.md`、`references/`、`examples/`
- [ ] `npx skills add . --list` 能识别到 `info-gap-breaker`
- [ ] GitHub Actions `validate.yml` 在本地等价命令下通过
- [ ] 所有 `.md` 为 UTF-8、无 BOM、无乱码、无 Tab
- [ ] 仓库内没有 Windows 盘符绝对路径、用户目录路径、疑似密钥
- [ ] 源 `SKILL.md` frontmatter 只有 `name`、`description`
- [ ] `dist` 里的平台 frontmatter 含 `slug`、`displayName`、`version`、`summary`、`license`

## 三、内容检查

- [ ] README 的安装命令、案例列表、文件结构与实际一致
- [ ] 4 个案例都能打开，链接不 404
- [ ] 每个案例有「事实 / 推断 / 待核实」，没有把推断写成事实
- [ ] 没有编造工具名、价格、型号、安装量
- [ ] 没有绝对路径、个人信息、内部项目名
- [ ] 发布帖里的安装命令已替换 `<owner>`
- [ ] SkillHub 简介不超过平台字数限制，含一句话定位

## 四、发布顺序（确认后才执行）

1. 在 GitHub 创建仓库 `info-gap-breaker`。
2. 本地提交：`git add -A && git commit -m "feat: info-gap-breaker v1.0.0"`。
3. 本地 `git remote add origin <repo-url>`，push `main`。
4. 打 tag：`v1.0.0`，创建 Release，附 `dist/info-gap-breaker.zip`。
5. 登录 SkillHub，上传发行包，填 `docs/skillhub-listing.md` 的展示信息。
6. 提交审核；审核通过后再发 `docs/launch-post.md`。
7. 发布后 24 小时内，用干净环境跑一次 `npx skills add <owner>/info-gap-breaker --skill info-gap-breaker`，确认能装、能触发。

## 五、发布后观察

- [ ] 安装命令在干净环境可用
- [ ] 技能能被目标 Agent 识别
- [ ] 前 3 个 issue / 反馈有人响应
- [ ] 版本号与 Release / SkillHub 一致
- [ ] 失效链接在 7 天内修正或标「待核实」

## 六、不要做

- 不要用「生成 zip」代替「发布成功」。
- 不要在未确认作者与账号前 push。
- 不要把源 `SKILL.md` 改成平台专用 frontmatter。
- 不要为了显得丰富而堆案例、堆链接。
- 不要把「建议」写成「唯一正确答案」。
