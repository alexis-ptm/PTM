"""
Weekly competitor ad pull: scrape, compare with the previous run, list what changed.

    python .claude/skills/weekly-ad-report/scripts/weekly_run.py <market>

Run from the repository root. Reads  ad-research/<market>/config.json
Writes ad-research/<market>/runs/<date>/raw-all.json and changes.json

changes.json is written last, so a run folder without it is a failed run and is
never used as a baseline. Exits 1, with no changes.json, if Meta blocked the pull.
"""
import argparse
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

RESEARCH = Path(__file__).resolve().parents[2] / "ad-library-research" / "scripts"
sys.path.insert(0, str(RESEARCH))

from adlib_filter import DEFAULT_CTAS, annotate, by_competitor  # noqa: E402
from adlib_winners import is_real_copy  # noqa: E402

GROUPS = ("competitors", "metro", "national")


def read_queries(cfg):
    queries = []
    for group in GROUPS:
        for q in cfg.get(group, []):
            if "REPLACE" in q:
                raise SystemExit(f"config.json still has a placeholder: {q!r}")
            if q.strip() and q not in queries:
                queries.append(q)
    if not queries:
        raise SystemExit("config.json has no searches in it.")
    return queries


def previous_run(runs_dir, today):
    done = [d for d in runs_dir.iterdir()
            if d.name < today and (d / "changes.json").exists()]
    return max(done, key=lambda d: d.name, default=None)


def ids(ads):
    return {str(a["ad_archive_id"]) for a in ads if a.get("ad_archive_id")}


def compare(now, before, min_days, keep_ctas=DEFAULT_CTAS):
    """now / before: {query: [ads]}; before is None on the first run."""
    now = {q: [annotate(a, keep_ctas) for a in ads] for q, ads in now.items()}
    if before is not None:
        before = {q: [annotate(a, keep_ctas) for a in ads] for q, ads in before.items()}
    unique = {str(a["ad_archive_id"]): a
              for ads in now.values() for a in ads if a.get("ad_archive_id")}
    ranked = sorted(unique.values(),
                    key=lambda a: a.get("days_running") or 0, reverse=True)
    result = {
        "total_ads": len(unique),
        "queries": {q: len(ads) for q, ads in now.items()},
        "empty_queries": [q for q, ads in now.items() if not ads],
        "first_run": before is None,
        "buckets": dict(Counter(a["bucket"] for a in ranked)),
        "dropped_because": dict(Counter(
            a["filter_reason"] for a in ranked if a["bucket"] == "excluded")),
        "competitors": by_competitor(ranked),
        "call_message_ads": [a for a in ranked if a["bucket"] == "call_message"],
        "winners": [a for a in ranked if a["bucket"] == "qualifying"
                    and (a.get("days_running") or 0) >= min_days
                    and is_real_copy(a.get("body_text"))],
        "new_ads": [],
        "no_longer_seen": [],
    }
    if before is None:
        return result

    # Only compare searches that returned ads in BOTH runs. Otherwise a new or
    # throttled search looks like a market-wide launch or shutdown.
    shared = [q for q in now if now[q] and before.get(q)]
    seen_before = set().union(*(ids(ads) for ads in before.values()))
    new_ids = set().union(*(ids(now[q]) for q in shared)) - seen_before
    result["compared_queries"] = shared
    result["new_ads"] = [a for a in ranked if str(a["ad_archive_id"]) in new_ids]
    gone = {str(a["ad_archive_id"]): a for q in shared for a in before[q]
            if a.get("ad_archive_id") and str(a["ad_archive_id"]) not in unique}
    result["no_longer_seen"] = sorted(
        gone.values(), key=lambda a: a.get("days_running") or 0, reverse=True)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("market", help="folder name under ad-research/")
    args = ap.parse_args()

    base = Path.cwd() / "ad-research" / args.market
    config = base / "config.json"
    if not config.exists():
        raise SystemExit(f"No {config}. Copy templates/config.example.json there first.")
    cfg = json.loads(config.read_text(encoding="utf-8"))
    queries = read_queries(cfg)

    today = date.today().isoformat()
    run_dir = base / "runs" / today
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "changes.json").unlink(missing_ok=True)

    from adlib_playwright import scrape_many
    try:
        now = scrape_many(queries, scrolls=cfg.get("scrolls", 8))
    except RuntimeError as e:
        print(f"\nPULL FAILED: {e}", file=sys.stderr)
        return 1
    (run_dir / "raw-all.json").write_text(json.dumps(now, indent=2), encoding="utf-8")

    prev = previous_run(base / "runs", today)
    before = json.loads((prev / "raw-all.json").read_text(encoding="utf-8")) if prev else None
    result = compare(now, before, cfg.get("min_days", 60),
                     cfg.get("keep_ctas", DEFAULT_CTAS))
    result["compared_with"] = prev.name if prev else None
    (run_dir / "changes.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"\n{result['total_ads']} ads | {result['buckets'].get('qualifying', 0)} qualifying | "
          f"{len(result['winners'])} long-runners | "
          f"{len(result['new_ads'])} new | {len(result['no_longer_seen'])} no longer seen")
    print(f"-> {run_dir / 'changes.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
