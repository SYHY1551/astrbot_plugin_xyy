# astrbot_plugin_xyy

pmm_性压抑版 AstrBot 插件。基于两支 Bilibili 视频的公开页面信息、校正中文字幕文本和人工蒸馏笔记，提供更压抑、更口语、少 AI 报告腔的 ACG/galgame 评论与标题生成能力。

## 功能

- `/xyy <内容>`：按 pmm_性压抑版分析、改写角色短评、脚本片段或作品想法。
- `/xyy_title <对象>`：生成 6-8 个 Bilibili 标题候选。
- `/xyy_help`：查看插件帮助。

插件也随包提供 `skills/pmm-repressed/`，AstrBot 支持时会把这个 Skill 纳入 Skill Manager。

## 安装

在 AstrBot 的插件目录中克隆本仓库：

```bash
cd AstrBot/data/plugins
git clone https://github.com/SYHY1551/astrbot_plugin_xyy.git
```

然后在 AstrBot WebUI 插件管理中重载或启用插件。

## 使用示例

```text
/xyy 给某个 galgame 女主写一段不那么 AI 的压抑短评
/xyy_title 夏目小姐路线标题
```

## 边界

这是公开资料风格蒸馏，不代表 PMM_LORD 本人观点，不推断其私人心理、性取向、关系或动机。

仅用于虚构、年龄安全的 ACG/game/galgame 内容分析；不要用于真人性化、未成年人或年龄不明角色性化、骚扰、露骨色情写作或伪造引语。

完整字幕文本不提交到公开仓库。研究笔记使用转述和证据定位；需要精确文本时，请使用本地校正字幕文件或复核视频原音。

## 依赖

插件只使用 AstrBot API 和 Python 标准库，无额外 `requirements.txt` 依赖。
