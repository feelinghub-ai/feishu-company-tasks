"""Build the public SkillHub ZIP from an explicit list of skill resources."""

import argparse
from pathlib import Path
import re
from urllib.parse import urlsplit
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "feishu-collaboration-and-knowledge"
SLUG = "feelinghub-ai-feishu-company-tasks"
FILES = (
    "SKILL.md",
    "README.md",
    "CONTRIBUTING.md",
    "LICENSE.txt",
    "agents/openai.yaml",
    "config.example.yaml",
    "references/configuration.md",
    "references/feishu.md",
    "references/collaboration.md",
    "references/knowledge.md",
)
VERSION = re.compile(r"v?(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")


def skill_metadata(text, version):
    start, frontmatter, body = text.split("---\n", 2)
    if start or f"name: {SKILL_NAME}" not in frontmatter.splitlines():
        raise ValueError(f"SKILL.md must start with the {SKILL_NAME} frontmatter.")
    if not re.search(r"^description: \S", frontmatter, re.M):
        raise ValueError("SKILL.md is missing a description.")
    release_metadata = (
        f"slug: {SLUG}\n"
        f"version: {version}\n"
        "displayName: 飞书协作与知识库\n"
        "summary: 在飞书跟进团队任务、按角色通知同事，并保存和检索团队知识。\n"
        "license: MIT\n"
        "homepage: https://github.com/feelinghub-ai/feishu-company-tasks\n"
    )
    return f"---\n{frontmatter}{release_metadata}---\n{body}"


def package(version, output):
    contents = {}
    for name in FILES:
        path = ROOT / name
        if not path.suffix:
            raise ValueError(f"SkillHub requires a file extension: {name}")
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or unsafe package path: {name}")
        contents[name] = path.read_text(encoding="utf-8")

    package_paths = {ROOT / name for name in contents}
    for name, text in contents.items():
        if not name.endswith(".md"):
            continue
        for link in re.findall(r"\]\(([^\s)]+)\)", text):
            target = urlsplit(link)
            if not target.scheme and target.path:
                path = (ROOT / name).parent.joinpath(target.path).resolve()
                if path not in package_paths:
                    raise ValueError(f"{name} links outside the release package: {link}")

    contents["SKILL.md"] = skill_metadata(contents["SKILL.md"], version)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as bundle:
        for name, text in contents.items():
            bundle.writestr(name, text)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Stable SemVer, optionally prefixed with v")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not VERSION.fullmatch(args.version):
        parser.error("expected a stable version like v1.2.3")
    package(args.version.removeprefix("v"), args.output)
