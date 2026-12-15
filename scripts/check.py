"""在仓库根目录执行 python scripts/check.py。加 --write 可重建动效索引与首页计数。"""
from pathlib import Path
import argparse
import json
import re
import sys

base = Path(__file__).resolve().parents[1]
refs = base / "skills/ui-motion/references"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--write", action="store_true", help="按分类正文更新索引与统计")
args = parser.parse_args()


def read(path):
    return path.read_text(encoding="utf-8-sig")


def require(ok, message):
    if not ok:
        sys.exit("检查失败：" + message)


def sync(path, content):
    if args.write and content != read(path):
        path.write_text(content, encoding="utf-8", newline="")
    require(read(path) == content, f"{path.name} 已过期，请加 --write 更新")


items = {}
scenes = 0
home = base / "README.md"
intro = read(home)
skill = read(refs.parent / "SKILL.md")
require(skill.startswith("---\nname: ui-motion\ndescription: ") and "\n---\n" in skill, "Skill 入口异常")
for path in sorted((refs / "motions").glob("*.md")):
    doc = read(path)
    link = "motions/" + path.name
    require(f"(references/{link})" in skill and f"(skills/ui-motion/references/{link})" in intro,
            f"{path.name} 缺少入口")
    sections = re.split(r"^<a id=\"m(\d+)\"></a>\n", doc, flags=re.M)
    rows = [line for line in sections[0].splitlines() if line.startswith("|")][2:]
    titles = dict(re.findall(r"^## (\d+) (.+)", doc, re.M))
    targets = set()
    for row in rows:
        match = re.fullmatch(r"\| ([^|]+) \| \[([^|]+)\]\(#m(\d+)\) \| ([^|]+) \|", row)
        require(match, f"{path.name} 场景格式错误 {row}")
        number, label = match[3], match[2]
        title = titles.get(number)
        aliases = {"05": "果冻弹跳", "38": "播放暂停（38）试听变体", "100": "黑胶唱机", "168": "机械翻牌"}
        require(title and (label.startswith(title.split("（")[0]) or
                (number in aliases and label.startswith(aliases[number]))),
                f"{path.name} 场景名称与编号不符 {label} / {number}")
        targets.add(number)
        scenes += 1
    require(targets and set(sections[1::2]) == targets, f"{path.name} 场景和正文不匹配")
    require(len(re.findall(r"^## ", doc, re.M)) == len(targets), f"{path.name} 标题数量错误")
    for number, body in zip(sections[1::2], sections[2::2]):
        key = int(number)
        heading = re.match(r"## (\d+) (.+)\n", body)
        require(heading and heading[1] == number == f"{key:02d}", f"{path.name} 编号错位 {number}")
        require(key not in items, f"动效编号重复 {number}")
        require("提示词" in body and len(body.strip()) > 120, f"动效 {number} 缺正文")
        items[key] = f"| {number} | [{heading[2]}]({link}#m{number}) | {path.stem} |"

require(items and sorted(items) == [n for n in range(1, len(items)+2) if n != 196], "历史缺号仅保留 196")
require(max(items) >= 275 and 196 not in items, "历史编号异常")
index = "# 动效总索引\n\n共 %d 个动效。编号 196 留空，旧编号保持不变。点击名称查看实现、参数和提示词。\n\n[按场景选动效](../SKILL.md)\n\n| 编号 | 动效 | 分类 |\n| --- | --- | --- |\n" % len(items)
index += "".join(items[k] + "\n" for k in sorted(items))
sync(refs / "motions.md", index)
intro, count = re.subn(r"\*\*\d+ 个动效\*\*", f"**{len(items)} 个动效**", intro)
require(count == 1, "缺少首页统计")
sync(home, intro)

catalog = read(base / "prompts/README.md")
episodes = [int(n) for n in re.findall(r"^\| 第(\d+)期 \|", catalog, re.M)]
require(len(episodes) >= 57 and episodes == [n for n in range(len(episodes)+1, 0, -1) if n != 45],
        "期号重复、乱序或缺失，历史缺号仅保留 45")
files = {p.name for p in (base / "prompts").glob("*.md")} - {"README.md"}
require(files == set(re.findall(r"\]\(([^/()#]+\.md)(?:#[^)]+)?\)", catalog)), "提示词目录与文件不匹配")
plugin, market = [json.loads(read(base / ".claude-plugin" / name)) for name in ("plugin.json", "marketplace.json")]
version = plugin["version"]
require(plugin["name"] == market["plugins"][0]["name"] == market["name"] == "ui-motion", "插件名称异常")
require(version == market["metadata"]["version"] == market["plugins"][0]["version"], "插件版本不一致")
require(f"[v{version} 更新记录](CHANGELOG.md)" in intro and
        read(base / "CHANGELOG.md").split("## ", 1)[-1].split()[0] == "v" + version,
        "首页或日志版本过期")
docs = {p.resolve(): read(p) for p in base.rglob("*.md") if ".git" not in p.parts}
for path, content in docs.items():
    require(len(re.findall(r'^<a id="[^"]+"></a>', content, re.M)) ==
            len(set(re.findall(r'^<a id="([^"]+)"></a>', content, re.M))), f"{path.name} 重复定位")
    require(content.count("```") % 2 == 0 and "`r`n" not in content, f"{path.name} 代码块或换行异常")
    for dest in re.findall(r"\]\(([^)]+)\)", content):
        if dest.startswith(("https://", "http://")):
            continue
        name, _, anchor = dest.partition("#")
        target = (path.parent / name).resolve() if name else path
        require(target in docs or target == base / "LICENSE", f"{path.name} 失效链接 {dest}")
        if anchor:
            require(f'id="{anchor}"' in docs[target], f"{path.name} 失效定位 {dest}")
print(f"通过 · v{version} · {len(items)} 个动效 · {len(list((refs / 'motions').glob('*.md')))} 类 · {scenes} 条场景 · {len(episodes)} 期 · {len(files)} 份提示词")
