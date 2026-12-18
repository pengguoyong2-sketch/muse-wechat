"""Build a standalone, local-first Muse editor. SPDX-License-Identifier: AGPL-3.0-or-later"""

import argparse
import base64
from dataclasses import asdict
import json
from pathlib import Path
import re
import struct

if __package__:
    from .blueprint import plate
    from .kinetic_type import EFFECTS, DEPTH, kinetic
    from .motion_kit import get_palette
else:
    from blueprint import plate
    from kinetic_type import EFFECTS, DEPTH, kinetic
    from motion_kit import get_palette

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "studio"


MORPHS = {
    "m_loop": ("循环", "高频用 反复使用 周而复始 重复的活"),
    "m_search": ("检索", "怎么下手 搜索 关键词 检索 翻旧账"),
    "m_book": ("翻书", "备忘录 操作手册 说明书 阅读笔记"),
    "m_save": ("归档", "存好 归档 保存文件 自动保存"),
    "m_time": ("计时标尺", "几分钟 几秒钟 倒计时 耗时"),
    "m_code": ("代码", "翻代码 写代码 脚本 编程"),
    "m_film": ("拼镜头", "视频剪辑 剪视频 剪辑视频"),
    "m_bloom": ("峰峦生长", "开花 生根发芽 破土而出"),
    "m_chat": ("对话", "对话框 聊天框 发消息"),
    "m_stack": ("叠放", "整理资料 文档 资料库 知识库"),
    "m_audio": ("声波", "语音转写 音频 配音"),
    "m_send": ("发送", "一键发送 推送 发给 自动发送"),
}


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


def checked_plan(source, plan):
    if not isinstance(plan, list):
        raise ValueError("动效方案应为 JSON 数组")
    rows = source.split("\n")
    used = set()
    for item in plan:
        if not isinstance(item, dict):
            raise ValueError("方案条目应为对象")
        line, word, kind = (item.get(k) for k in ("line", "word", "kind"))
        if type(line) is not int or not 1 <= line <= len(rows) or line in used:
            raise ValueError(f"重复或无效行号 {line}")
        used.add(line)
        if kind == "off":
            continue
        if (
            not isinstance(kind, str)
            or kind not in (*EFFECTS, *MORPHS, "m_draw", "drawing", "period")
            or not isinstance(word, str)
            or not (re.fullmatch("[一-鿿]{2,7}", word) or (kind == "m_time" and re.fullmatch(r"[0-9]{1,4}(分钟|秒钟|小时)", word)))
            or word not in rows[line - 1]
        ):
            raise ValueError(f"第 {line} 行动效无效或与原文不符")
        if (
            re.search(r"^\s*(?:#|>|[-*+] |\d+[.)] )|`|\*\*|\]\(|://", rows[line - 1])
            or sum(bool(re.match(r"^\s*```", s)) for s in rows[:line]) % 2
        ):
            raise ValueError(f"第 {line} 行包含受保护内容")
    return plan



def _probe_image_width(raw: bytes, fmt: str) -> int:
    """Extract natural pixel width from raster header bytes for WeChat data-w."""
    try:
        if fmt == "png" and len(raw) >= 24:
            return int(struct.unpack(">I", raw[16:20])[0])
        if fmt == "gif" and len(raw) >= 10:
            return int(struct.unpack("<H", raw[6:8])[0])
        if fmt == "webp" and len(raw) >= 30:
            chunk = raw[12:16]
            if chunk == b"VP8 " and len(raw) >= 28:
                return int(struct.unpack("<H", raw[26:28])[0] & 0x3FFF)
            if chunk == b"VP8L" and len(raw) >= 25:
                b0, b1 = raw[21], raw[22]
                return int(((b1 & 0x3F) << 8) | b0) + 1
            if chunk == b"VP8X" and len(raw) >= 27:
                return int.from_bytes(raw[24:27], "little") + 1
        if fmt == "jpeg" and len(raw) > 4:
            idx = 2
            while idx + 9 < len(raw):
                if raw[idx] != 0xFF:
                    idx += 1
                    continue
                marker = raw[idx + 1]
                if marker == 0xFF:
                    idx += 1
                    continue
                if marker in (0xD8, 0xD9):
                    idx += 2
                    continue
                seg_len = struct.unpack(">H", raw[idx + 2 : idx + 4])[0]
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    return int(struct.unpack(">H", raw[idx + 7 : idx + 9])[0])
                idx += 2 + seg_len
    except Exception:
        return 0
    return 0


def local_images(source, directory):
    """Embed only explicitly requested, relative raster files below the draft folder."""
    root = Path(directory).resolve()
    out = {}
    for line, text in enumerate(source.splitlines(), 1):
        for url in re.findall(r"!\[[^\]]*\]\(([^\s()]+)\)", text):
            if url.startswith(("http://", "https://")) or url in out:
                continue
            path = (root / url).resolve()
            if (
                root not in path.parents
                or Path(url).is_absolute()
                or not path.is_file()
            ):
                raise ValueError(f"第 {line} 行图片缺失或不在稿件目录内")
            raw = path.read_bytes()
            signatures = {
                b"\x89PNG\r\n\x1a\n": "png",
                b"\xff\xd8\xff": "jpeg",
                b"GIF8": "gif",
            }
            fmt = next((v for k, v in signatures.items() if raw.startswith(k)), None)
            if raw.startswith(b"RIFF") and raw[8:12] == b"WEBP":
                fmt = "webp"
            if not fmt:
                raise ValueError(f"第 {line} 行图片格式不支持")
            out[url] = (
                "data:image/" + fmt + ";base64," + base64.b64encode(raw).decode("ascii")
            )
    return out


def build(source, plan=None, profile=None, images=None):
    registry = json.loads(read(ROOT / "themes/registry.json"))
    themes = [
        dict(name=t["name"], **asdict(get_palette(t["id"]))) for t in registry["themes"]
    ]
    if profile is not None and not isinstance(profile, dict):
        raise ValueError("偏好应为 JSON 对象")
    image_widths = {}
    for k, uri in (images or {}).items():
        try:
            head, b64 = uri.split(",", 1)
            fmt = head.split("/")[1].split(";")[0]
            w_px = _probe_image_width(base64.b64decode(b64[:4096]), fmt)
            if w_px > 0:
                image_widths[k] = w_px
        except Exception:
            pass
    data = dict(
        blueprintPlate=plate(),
        source=source,
        embedded=images or {},
        imageWidths=image_widths,
        plan=None if plan is None else checked_plan(source, plan),
        profile=profile,
        themes=themes,
        effects={**EFFECTS, **{k: ("变身 · " + v[0], v[1]) for k, v in MORPHS.items()}},
        depth=sorted(DEPTH),
        version=registry["version"],
        samples={k: [kinetic("甲" * n, k) for n in range(2, 8)] for k in EFFECTS},
    )
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    return (
        read(UI / "index.html")
        .replace("/*STYLE*/", read(UI / "style.css"))
        .replace("/*JS*/", read(UI / "clipboard.js") + "\n" + read(UI / "app.js"))
        .replace("/*RENDER*/", read(UI / "scenes.js") + "\n" + read(UI / "morph.js") + "\n" + read(UI / "render.js"))
        .replace("/*DATA*/", payload)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", default=ROOT / "examples/letter.md")
    parser.add_argument("-o", "--output", default="muse.html")
    parser.add_argument("--plan", help="JSON array of {line, word, kind} entries")
    parser.add_argument("--profile", help="Muse JSON preferences")
    parser.add_argument(
        "--embed-images",
        action="store_true",
        help="Embed relative PNG/JPEG/GIF/WebP files",
    )
    args = parser.parse_args()
    try:
        if Path(args.output).resolve() in {
            Path(p).resolve() for p in (args.source, args.plan, args.profile) if p
        }:
            parser.error("输出路径不能覆盖输入文件")
        source = read(args.source)
        page = build(
            source,
            json.loads(read(args.plan)) if args.plan else None,
            json.loads(read(args.profile)) if args.profile else None,
            (
                local_images(source, Path(args.source).parent)
                if args.embed_images
                else None
            ),
        )
        Path(args.output).write_text(page, encoding="utf-8")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"已生成 {args.output}，内含原稿，请勿当作同款配置分享。")


if __name__ == "__main__":
    main()
