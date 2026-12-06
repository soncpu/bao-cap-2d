#!/usr/bin/env python3
"""Plan step cua workflow render: doc segments.json, xuat matrix JSON
(danh sach segment id) + episode ra GITHUB_OUTPUT.

Usage:
    python3 tools/plan_matrix.py episodes/<tap>/segments.json all
    python3 tools/plan_matrix.py episodes/<tap>/segments.json seg-01,seg-02

Chi nhan segment co status "ready" (mac dinh). Segment "planned"
(chua viet shot, chua co audio) bi loai — neu khong con segment nao
ready thi dung lai voi loi ro rang thay vi cho workflow chay vo ich.
"""
import json
import os
import sys


def main():
    spec_path, wanted = sys.argv[1], sys.argv[2]
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)
    ready = [s for s in spec["segments"] if s.get("status", "ready") == "ready"]
    if wanted.strip().lower() != "all":
        want = [w.strip() for w in wanted.split(",") if w.strip()]
        by_id = {s["id"]: s for s in ready}
        missing = [w for w in want if w not in by_id]
        if missing:
            raise SystemExit(
                f"segment khong ton tai hoac chua ready: {missing} "
                f"(episode {spec['episode']})")
        ready = [by_id[w] for w in want]
    if not ready:
        raise SystemExit(
            f"khong co segment nao ready de render (episode {spec['episode']}). "
            "Kiem tra status trong segments.json — tap co the dang o trang thai "
            "'planned' (cho duyet bang nhan vat / chua viet shots).")
    matrix = [s["id"] for s in ready]
    lines = [f"matrix={json.dumps(matrix)}", f"episode={spec['episode']}"]
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"segments ready: {len(matrix)}")


if __name__ == "__main__":
    main()
