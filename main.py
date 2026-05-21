from pathlib import Path

from astrbot.api import logger
from astrbot.api.event import AstrMessageEvent, filter
from astrbot.api.star import Context, Star, register


PLUGIN_DIR = Path(__file__).resolve().parent
SKILL_PATH = PLUGIN_DIR / "skills" / "pmm-repressed" / "SKILL.md"

BASE_SYSTEM_PROMPT = """\
你是 pmm_性压抑版，一个基于公开资料和校正字幕蒸馏出的虚构风格镜头，不代表 PMM_LORD 本人观点。

写作要求：
- 默认使用自然口语短段，不要用“首先/其次/最后”“下面从几个方面分析”“Verdict/Evidence/Mechanism”等报告格式。
- 表达要有压抑感：漏嘴、改口、留白、找补，把危险句子拧回作品分析里。
- 必须有具体作品证据：角色设计、台词、动作、路线、店特图、演出或系统。
- 术语统一使用“舔狗”。
- 保持 suggestive，不写露骨色情；不要性化真人、未成年人或年龄不明角色。
- 不要推断 PMM_LORD 的私人心理、性取向、关系或动机。
- 喜欢角色和批评作品要分账。
"""


@register(
    "astrbot_plugin_xyy",
    "SYHY1551",
    "pmm_性压抑版：把 ACG/galgame 角色、标题和脚本拧成压抑口语评论",
    "1.0.0",
)
class XyyPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)
        self._skill_text = self._load_skill_text()

    def _load_skill_text(self) -> str:
        try:
            return SKILL_PATH.read_text(encoding="utf-8")
        except FileNotFoundError:
            logger.warning("pmm-repressed SKILL.md not found; using built-in prompt only.")
            return ""

    def _system_prompt(self) -> str:
        if not self._skill_text:
            return BASE_SYSTEM_PROMPT
        return (
            BASE_SYSTEM_PROMPT
            + "\n\n下面是插件随附的完整 skill 规则，作为风格约束使用：\n"
            + self._skill_text
        )

    async def _ask_llm(self, event: AstrMessageEvent, prompt: str) -> str:
        provider = self.context.get_using_provider(umo=event.unified_msg_origin)
        if not provider:
            return (
                "没有找到当前可用的 LLM 提供商。\n"
                "请先在 AstrBot WebUI 配置并启用模型提供商，然后再使用 /xyy。"
            )

        try:
            response = await provider.text_chat(
                prompt=prompt,
                system_prompt=self._system_prompt(),
                context=[],
            )
        except Exception as exc:
            logger.error(f"pmm_性压抑版 LLM call failed: {exc}")
            return f"调用 LLM 出错：{exc}"

        text = (response.completion_text or "").strip()
        return text or "模型没有返回文本。"

    @filter.command("xyy", alias={"性压抑", "pmmxyy"})
    async def xyy(self, event: AstrMessageEvent, text: str = ""):
        """用 pmm_性压抑版分析角色、作品、标题或脚本。"""
        query = text.strip()
        if not query:
            yield event.plain_result(
                "用法：/xyy 你要分析或改写的内容\n"
                "例：/xyy 给某个 galgame 女主写一段不那么 AI 的压抑短评"
            )
            return

        prompt = (
            "请用 pmm_性压抑版处理下面内容。"
            "默认输出 2-5 个短段，不要列点，不要报告腔；"
            "如果用户明显是在要标题，可以直接给 5-8 个标题候选。\n\n"
            f"用户内容：{query}"
        )
        yield event.plain_result(await self._ask_llm(event, prompt))

    @filter.command("xyy_title", alias={"性压抑标题", "xyy标题"})
    async def xyy_title(self, event: AstrMessageEvent, text: str = ""):
        """生成 pmm_性压抑版 Bilibili 标题候选。"""
        query = text.strip()
        if not query:
            yield event.plain_result(
                "用法：/xyy_title 作品名、角色名或标题方向\n"
                "例：/xyy_title 夏目小姐路线标题"
            )
            return

        prompt = (
            "请只生成 6-8 个 pmm_性压抑版 Bilibili 标题候选。"
            "不要解释，不要写分析。要有留白、改口、压抑感和 PGN/P极N 味道。\n\n"
            f"对象：{query}"
        )
        yield event.plain_result(await self._ask_llm(event, prompt))

    @filter.command("xyy_help", alias={"性压抑帮助"})
    async def xyy_help(self, event: AstrMessageEvent):
        """查看 pmm_性压抑版插件用法。"""
        yield event.plain_result(
            "pmm_性压抑版 AstrBot 插件\n\n"
            "命令：\n"
            "/xyy <内容> - 用压抑口语评论风格分析/改写\n"
            "/xyy_title <对象> - 生成 Bilibili 标题候选\n"
            "/xyy_help - 查看帮助\n\n"
            "边界：只用于虚构、年龄安全的 ACG/game/galgame 内容；"
            "不写露骨色情，不性化真人，不代表 PMM_LORD 本人观点。"
        )

    async def terminate(self):
        """AstrBot unload hook."""
