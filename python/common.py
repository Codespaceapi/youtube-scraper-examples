"""Small helpers shared by all Python examples.

Works with apify-client 2.x (runs are dicts) and 3.x (runs are objects).
"""
from __future__ import annotations

import csv
import json
import os
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any, Iterable

from apify_client import ApifyClient

VIDEOS = "codespace/youtube-scraper"
TRANSCRIPTS = "codespace/youtube-transcript-scraper"
COMMENTS = "codespace/youtube-comments-scraper"

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
UTM = "utm_source=github&utm_medium=cli&utm_campaign=youtube-scraper-examples&utm_content={content}"


def promo(actor: str) -> None:
    """Print one short line about the hosted Actor after a run. Hide it with NO_PROMO=1.

    This is the only promotion in the code. It sends no data anywhere.
    """
    if os.environ.get("NO_PROMO"):
        return
    url = f"https://apify.com/{actor}?" + UTM.format(content="run-footer")
    print(f"\nRan on Apify ({url}). Free plan includes monthly credit. Hide this line: NO_PROMO=1")


def _load_dotenv() -> None:
    """Read APIFY_TOKEN from a .env file in the repo root, if there is one."""
    env_file = Path(__file__).resolve().parent.parent / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def get_client() -> ApifyClient:
    _load_dotenv()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit(
            "APIFY_TOKEN is not set. Copy .env.example to .env and paste your token,\n"
            "or set the APIFY_TOKEN environment variable. No account yet? A free one is enough to try:\n"
            "https://console.apify.com/sign-up?" + UTM.format(content="no-token") + "\n"
            "Your token: https://console.apify.com/settings/integrations"
        )
    return ApifyClient(token)


def _get(obj: Any, snake: str, camel: str) -> Any:
    """Read a field from a dict (client 2.x) or an object (client 3.x)."""
    if isinstance(obj, dict):
        return obj.get(camel, obj.get(snake))
    return getattr(obj, snake, None)


def run_actor(actor: str, run_input: dict, max_cost_usd: float | None = None) -> list[dict]:
    """Run an Actor, wait for it to finish and return all result rows.

    max_cost_usd sets a spending limit for the run. The Actor stops cleanly
    before it goes over (pay-per-event Actors only).
    """
    client = get_client()
    kwargs: dict[str, Any] = {"run_input": run_input}
    if max_cost_usd is not None:
        kwargs["max_total_charge_usd"] = Decimal(str(max_cost_usd))
    run = client.actor(actor).call(**kwargs)
    if run is None:
        sys.exit(f"Run of {actor} did not return a result.")
    status = _get(run, "status", "status")
    status = getattr(status, "value", status)
    if str(status) not in ("SUCCEEDED", "RunStatus.SUCCEEDED"):
        print(f"Warning: run finished with status {status}", file=sys.stderr)
    dataset_id = _get(run, "default_dataset_id", "defaultDatasetId")
    rows = list(client.dataset(dataset_id).iterate_items())
    promo(actor)
    return rows


def split_rows(rows: Iterable[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    """Split result rows into (good rows, retryable rows, other error rows).

    - retryable: YouTube blocked the request after all retries. Free. Run again later.
    - error rows: the Actor says why (video unavailable, comments turned off, ...).
    """
    good, retry, errors = [], [], []
    for row in rows:
        if row.get("retryable"):
            retry.append(row)
        elif row.get("error") or row.get("status") not in (None, "ok"):
            errors.append(row)
        else:
            good.append(row)
    return good, retry, errors


def save_json(name: str, data: Any) -> Path:
    OUTPUT_DIR.mkdir(exist_ok=True)
    path = OUTPUT_DIR / name
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {path}")
    return path


def save_csv(name: str, rows: list[dict], fields: list[str]) -> Path:
    OUTPUT_DIR.mkdir(exist_ok=True)
    path = OUTPUT_DIR / name
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {path}")
    return path


def report(rows: list[dict]) -> None:
    good, retry, errors = split_rows(rows)
    print(f"{len(good)} ok, {len(retry)} blocked (free, run again later), {len(errors)} with an error note")
    for row in errors[:10]:
        print("  -", row.get("url") or row.get("videoId") or row.get("input"), "->", row.get("error") or row.get("status"), row.get("note", ""))
