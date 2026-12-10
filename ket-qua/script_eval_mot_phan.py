"""Chạy đúng logic scripts/script_eval.py nhưng chỉ trên các snapshot trước-lượt đang có.

Dùng: script_eval_mot_phan.py <repo> <DATA_VF> [vòng, mặc định 1]. Vòng 2 ghi script_eval_r2.json, flags_eval_r2.csv."""
import sys, json, csv
from pathlib import Path
from collections import Counter
repo = Path(sys.argv[1]); sys.path.insert(0, str(repo / "scripts"))
import script_eval as se
snap = repo / "ket-qua/snapshots"; vf = Path(sys.argv[2]); rnd = sys.argv[3] if len(sys.argv) > 3 else "1"
checks = se.load_checks(repo / "ket-qua/checks.py")
audit = [r for r in csv.DictReader(open(repo / f"ket-qua/audit_log_r{rnd}.csv", encoding="utf-8-sig")) if r["round"] == rnd and r["ma_loi"]]
names = [n for n in (f"r{rnd}_L{k}_{p}.csv" for k in range(1, 5) for p in ("T", "K1")) if (snap / n).exists()]
cache = {n: se.run_rules(checks, snap / n, vf) for n in names}
import math
POST = {"2": "K1", "3": "K2"}
def rows_of(n):
    f = snap / n
    return list(csv.DictReader(open(f, encoding="utf-8-sig"))) if f.exists() else []
noi_id = []
def map_id(row, name):
    bid = row["box_id"].strip()
    if not bid or row["ma_loi"] == "E5" or (row["frame"], bid) in cache[name][1]: return bid
    post = [b for b in rows_of(f"r{rnd}_{row['lat']}_{POST[row['luot']]}.csv") if b["frame"] == row["frame"] and b["id"] == bid]
    if not post: return bid
    x, y = float(post[0]["x"]), float(post[0]["y"])
    pre = [b for b in rows_of(name) if b["frame"] == row["frame"]]
    best = min(pre, key=lambda b: math.hypot(float(b["x"]) - x, float(b["y"]) - y), default=None)
    if best is None: return bid
    d = math.hypot(float(best["x"]) - x, float(best["y"]) - y)
    if d > 1.0: return bid
    noi_id.append((name, row["frame"], bid, best["id"], round(d, 2), row["ma_loi"]))
    return best["id"]
observed, outside, khong_snap = set(), Counter(), Counter()
for row in audit:
    name = f"r{rnd}_{row['lat']}_{se.PASS_SNAPSHOT[row['luot']]}.csv"
    if name not in cache: khong_snap[name] += 1; continue
    key = (name, row["frame"], map_id(row, name), row["ma_loi"])
    if key[2] and key[1:3] in cache[name][1]: observed.add(key)
    else: outside[row["ma_loi"]] += 1
raised = {(n, *k): l for n, (f, _) in cache.items() for k, l in f.items()}
hits = observed & raised.keys()
r = se.ratio
by_code = {}
for code in sorted({k[3] for k in observed | raised.keys()}):
    o = {k for k in observed if k[3] == code}; a = {k for k in raised if k[3] == code}
    by_code[code] = {"audit": len(o), "co": len(a), "khop": len(o & a), "recall": r(len(o & a), len(o)), "precision_toi_thieu": r(len(o & a), len(a))}
by_rule = Counter(x for v in raised.values() for x in v); rh = Counter(x for k in hits for x in raised[k])
out = {"snapshot_da_chay": names, "dong_audit_thieu_snapshot": dict(khong_snap), "noi_id_theo_vi_tri": [list(t) for t in noi_id], "audit_so_duoc": len(observed), "audit_ngoai_mau": dict(outside),
       "co": len(raised), "khop": len(hits), "recall": r(len(hits), len(observed)), "precision_toi_thieu": r(len(hits), len(raised)),
       "theo_ma_loi": by_code, "theo_luat": {k: {"co": n, "khop": rh[k], "precision_toi_thieu": r(rh[k], n)} for k, n in sorted(by_rule.items())}}
(repo / f"ket-qua/script_eval_r{rnd}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with open(repo / f"ket-qua/flags_eval_r{rnd}.csv", "w", newline="", encoding="utf-8") as h:
    w = csv.writer(h); w.writerow(("snapshot","frame","box_id","ma_loi","luat","khop_audit"))
    for k in sorted(raised):
        for l in sorted(raised[k]): w.writerow((*k, l, int(k in hits)))
print(json.dumps(out, ensure_ascii=False, indent=1))
