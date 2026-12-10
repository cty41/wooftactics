#!/usr/bin/env python3
"""在仓库 .agents/docs/story/private/ 与私有 vault 之间同步剧情私人文档。

只做文件拷贝，不碰 git。必须在仓库根目录运行。
"""

import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

REPO_PRIVATE = Path(".agents/docs/story/private")
DEFAULT_VAULT = Path.home() / "Documents" / "records" / "tactics-story-private"


def resolve_vault() -> Path:
    env = os.environ.get("TACTICS_PRIVATE_VAULT")
    return Path(env) if env else DEFAULT_VAULT


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def collect(root: Path) -> dict:
    if not root.is_dir():
        return {}
    return {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}


def diff(repo: Path, vault: Path) -> dict:
    r, v = collect(repo), collect(vault)
    result = {"same": [], "repo_only": [], "vault_only": [], "repo_newer": [], "vault_newer": [], "conflict": []}
    for rel in sorted(set(r) | set(v)):
        in_r, in_v = rel in r, rel in v
        if in_r and not in_v:
            result["repo_only"].append(rel)
        elif in_v and not in_r:
            result["vault_only"].append(rel)
        else:
            rh, vh = sha256(r[rel]), sha256(v[rel])
            if rh == vh:
                result["same"].append(rel)
            else:
                result["conflict"].append(rel)
    return result


def report(d: dict) -> int:
    for key, label in (
        ("same", "一致"),
        ("repo_only", "只在仓库"),
        ("vault_only", "只在 vault"),
        ("conflict", "两边不同"),
    ):
        items = d[key]
        if items or key != "same":
            print(f"{label} ({len(items)}):")
            for rel in items:
                print(f"  {rel}")
    return 1 if d["conflict"] else 0


def copy_all(src_root: Path, dst_root: Path, rels: list) -> None:
    for rel in rels:
        src = src_root / rel
        dst = dst_root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        print(f"  {src_root.name}/ -> {dst_root.name}/  {rel}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=["status", "push", "pull"])
    ap.add_argument("--vault", type=Path, default=None, help="覆盖 vault 路径")
    args = ap.parse_args()

    repo = REPO_PRIVATE
    vault = args.vault or resolve_vault()

    if not repo.is_dir():
        print(f"仓库私人目录不存在：{repo}（请在仓库根目录运行）", file=sys.stderr)
        return 2

    print(f"仓库: {repo}")
    print(f"vault: {vault}")
    print()

    d = diff(repo, vault)

    if args.action == "status":
        return report(d)

    if d["conflict"]:
        print("两边内容不同，先解决冲突再同步：", file=sys.stderr)
        for rel in d["conflict"]:
            print(f"  {rel}", file=sys.stderr)
        return 1

    if args.action == "push":
        rels = d["repo_only"]
        if not rels:
            print("没有需要备份的文件。")
            return 0
        copy_all(repo, vault, rels)
        print(f"已备份 {len(rels)} 个文件到 vault。")
        return 0

    rels = d["vault_only"]
    if not rels:
        print("没有需要回填的文件。")
        return 0
    copy_all(vault, repo, rels)
    print(f"已从 vault 回填 {len(rels)} 个文件。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
