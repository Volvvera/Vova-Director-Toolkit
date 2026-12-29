"""Read-only LibTV video field checks. Never creates or runs a node."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess


def query(*args):
    cli = Path.home() / ".libtv" / ("libtv.exe" if os.name == "nt" else "libtv")
    if not cli.is_file():
        cli = shutil.which("libtv") or cli
    result = subprocess.run([str(cli), *args], capture_output=True, timeout=45)
    if result.returncode:
        raise ValueError("CLI query failed; check login and network")
    return json.loads(result.stdout)


def check(schema, mode, tier, resolution, seconds):
    props = schema["properties"]
    settings = schema["config"]["settings"]
    items = props.get("modeType", {}).get("items", {})
    if isinstance(settings, dict):
        fields = settings.get(mode)
    elif mode in items:
        fields = settings
    else:
        fields = None
    if not fields or "duration" not in fields:
        raise ValueError("Mode or duration not explicitly supported")
    if tier == "final" and resolution < 720:
        raise ValueError("HD requires at least 720p, demo approval and tier authorization")
    if tier == "sample" and not 400 <= resolution < 500:
        raise ValueError("Choose an available 400-499p demo tier")
    keys = [k for k in fields if k == "resolution" or k.startswith("resolution_")]
    if len(keys) != 1:
        raise ValueError("No unique resolution field; do not infer pixels from quality")
    res = props[keys[0]]
    matches = []
    for option in res["enum"]:
        opt = option if isinstance(option, dict) else {"value": option}
        label = str(opt.get("displayName", opt["value"])).strip().lower().split("\uff08")[0]
        if label == f"{resolution}p" or (resolution == 2160 and label == "4k"):
            matches.append(opt["value"])
    if len(matches) != 1:
        raise ValueError("Resolution not supported in this mode")
    duration = props["duration"]
    if "enum" in duration:
        choices = [x["value"] if isinstance(x, dict) else x for x in duration["enum"]]
        valid = any(str(x) == str(seconds) for x in choices)
    else:
        lo, hi, step = duration["min"], duration["max"], duration["step"]
        valid = lo <= seconds <= hi and step > 0 and (seconds - lo) % step == 0
    if not valid or seconds <= 0:
        raise ValueError("Duration outside allowed range, steps or choices")
    return {"basic_fields_only": True, "mode": mode, "input_limits": items.get(mode),
            "resolution_field": keys[0], "resolution_value": matches[0], "seconds": seconds,
            "verify": "rules, inputs, permissions, price, node settings and authorization"}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("key")
    ap.add_argument("mode")
    ap.add_argument("tier", choices=["sample", "final"])
    ap.add_argument("resolution", type=int)
    ap.add_argument("seconds", type=int)
    args = ap.parse_args()
    try:
        data = query("model", args.key)
        if data["modality"] != "video" or data["modelKey"] != args.key:
            raise ValueError("Unexpected video model")
        if args.key in {"happywan-prime", "star-video2.6-flash"} and args.tier == "sample" and args.resolution != 480:
            raise ValueError("Start with a 480p demo for these models")
        print(json.dumps(check(data["schema"], args.mode, args.tier,
                               args.resolution, args.seconds), ensure_ascii=False))
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
        ap.exit(1, f"Stopped: {error}\n")
