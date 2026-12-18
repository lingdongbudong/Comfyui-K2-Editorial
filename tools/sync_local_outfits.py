# -*- coding: utf-8 -*-
"""把 Comfyui-Anima-Wardrobe-V6 的**完整服装库**同步成本机扩展文件。

背景：K2-Editorial 内置的 `presets/anima/outfit_library.json` 按公开口径只保留
SFW（L0–L1，剔除 `nsfw_outfit` 分类）。装了 V6 时插件会实时读 V6；**没装 V6 时**
就只剩这份 SFW 快照。本脚本把 V6 当前完整库写成 `presets/anima/outfit_library.local.json`
（已列入 `.gitignore`，不随仓库提交），`anima_bridge.outfit_data()` 会按 id 把它叠加到
内置快照上——这样没有装 V6 的安装也能在面板里选到 V6 的全部新服装。

用法（在插件根目录或任意位置执行均可）：

    python tools/sync_local_outfits.py            # 从同级 V6 同步（推荐）
    python tools/sync_local_outfits.py --check    # 只对比，不写盘
    python tools/sync_local_outfits.py --src <outfit_library.json> [--out <path>]

说明：
  · 本机装有 V6 时也可跑（之后即使单个拷走 K2-Editorial 插件目录也带着扩展）；
  · 扩展文件只在基础库之上做「同 id 覆盖 + 新 id 追加」，不删除基础库条目；
  · 改了扩展文件不用重启 ComfyUI：bridge 按文件指纹缓存，下次取数即刷新。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import time

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_OUT = os.path.join(ROOT, "presets", "anima", "outfit_library.local.json")
BUNDLE = os.path.join(ROOT, "presets", "anima", "outfit_library.json")
V6_REL = os.path.join("Comfyui-Anima-Wardrobe-V6", "presets", "outfit_library.json")


def find_v6() -> str | None:
    """默认找同级 custom_nodes 下的 V6；也试 ComfyUI 根目录推算。"""
    cands = [
        os.path.join(os.path.dirname(ROOT), V6_REL),
        os.path.join(os.path.dirname(os.path.dirname(ROOT)), "custom_nodes", V6_REL),
    ]
    try:
        sys.path.insert(0, os.path.abspath(os.path.join(ROOT, "..", "..")))
        import folder_paths  # type: ignore
        for base in folder_paths.get_folder_paths("custom_nodes"):
            cands.append(os.path.join(base, V6_REL))
    except Exception:
        pass
    for p in cands:
        if os.path.isfile(p):
            return p
    return None


def load(path: str) -> dict:
    with open(path, encoding="utf-8") as fh:
        d = json.load(fh)
    if not isinstance(d, dict) or not isinstance(d.get("outfits"), list):
        raise SystemExit(f"不是服装库 JSON（缺 outfits 列表）：{path}")
    return d


def ids_of(d: dict) -> set[str]:
    return {o.get("id") for o in (d.get("outfits") or []) if isinstance(o, dict) and o.get("id")}


def describe(lib: dict) -> str:
    from collections import Counter
    os_ = [o for o in (lib.get("outfits") or []) if isinstance(o, dict)]
    by_lv = Counter(str(o.get("level", 0)) for o in os_)
    by_cat = Counter(o.get("cat", "") for o in os_)
    return (f"{len(os_)} 套｜档位 " + " ".join(f"L{k}:{v}" for k, v in sorted(by_lv.items()))
            + "｜分类 " + " ".join(f"{k}:{v}" for k, v in by_cat.items()))


def atomic_write_json(path: str, data: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".k2ed_", suffix=".tmp", dir=os.path.dirname(path))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except OSError:
                pass


def main() -> int:
    ap = argparse.ArgumentParser(description="同步 V6 完整服装库到 K2-Editorial 本机扩展")
    ap.add_argument("--src", default="", help="V6 outfit_library.json（默认自动找同级 V6）")
    ap.add_argument("--out", default=DEFAULT_OUT, help="输出路径（默认 presets/anima/outfit_library.local.json）")
    ap.add_argument("--check", action="store_true", help="只对比，不写盘")
    a = ap.parse_args()

    src = a.src or find_v6()
    if not src or not os.path.isfile(src):
        print("找不到 V6 的 presets/outfit_library.json。请用 --src 指定，或确认已安装 Comfyui-Anima-Wardrobe-V6。")
        return 2
    v6 = load(src)
    bundle = load(BUNDLE) if os.path.isfile(BUNDLE) else {"outfits": []}
    vids, bids = ids_of(v6), ids_of(bundle)
    new_vs_bundle = vids - bids
    print("来源 :", src)
    print("完整库:", describe(v6))
    print("内置库:", describe(bundle))
    print(f"相对内置快照新增 {len(new_vs_bundle)} 套（内置 {len(bids)} → 合并后 {len(bids | vids)}）")

    old = load(a.out) if os.path.isfile(a.out) else None
    if old is not None:
        oids = ids_of(old)
        print("现有扩展:", describe(old))
        print(f"  与来源比较：+{len(vids - oids)} / -{len(oids - vids)} / 变更 {sum(1 for x, y in zip(v6['outfits'], old['outfits']) if x != y) if len(v6['outfits']) == len(old['outfits']) else '?'}")

    if a.check:
        uptodate = old is not None and ids_of(old) == vids
        print("状态:", "已是最新，无需写入" if uptodate else "需要同步（去掉 --check 执行）")
        return 0 if uptodate else 1

    # 写入：保留 V6 的 _meta（含 categories/seasons/counts 等），标注来源
    out = dict(v6)
    meta = dict(out.get("_meta") or {})
    meta["local_overlay_source"] = os.path.abspath(src).replace("\\", "/")
    meta["local_overlay_synced_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    out["_meta"] = meta
    atomic_write_json(a.out, out)
    print("已写入:", a.out)
    print("提示：该文件已列入 .gitignore（不随公开仓库分发）；改完不用重启，bridge 按指纹自动刷新。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
