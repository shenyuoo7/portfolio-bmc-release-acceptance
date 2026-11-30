import argparse
import json
from pathlib import Path

MANAGER_RESET = "#Manager.Reset"


def evaluate(expected, current):
    if current.get("status") != 200:
        return [{"uri": current.get("uri"), "failure": "request_failed", "status": current.get("status")}]
    body = current.get("body") or {}
    baseline = expected.get("body") or {}
    findings = []
    for field in ("Id","Model","FirmwareVersion","Status"):
        if not body.get(field):
            findings.append({"field":field,"failure":"missing"})
    if body.get("Id") != baseline.get("Id"):
        findings.append({"field":"Id","failure":"manager_changed"})
    if body.get("Status", {}).get("Health") != "OK":
        findings.append({"field":"Status.Health","failure":"unhealthy"})
    if not body.get("Actions",{}).get(MANAGER_RESET,{}).get("target"):
        findings.append({"field":MANAGER_RESET,"failure":"no_reset_action"})
    return findings


def main():
    p = argparse.ArgumentParser()
    p.add_argument("snapshots", type=Path, nargs="*")
    args = p.parse_args()
    if args.snapshots:
        if len(args.snapshots) != 2:
            p.error("provide baseline and candidate snapshots")
        rows = evaluate(*(json.loads(x.read_text(encoding="utf8")) for x in args.snapshots))
        print(json.dumps(rows,indent=2))
        return bool(rows)
    base = {"status":200,"uri":"/redfish/v1/Managers/bmc","body":{
        "Id":"bmc","Model":"fixture","FirmwareVersion":"v1","Status":{"Health":"OK"},
        "Actions":{MANAGER_RESET:{"target":"/redfish/v1/Managers/bmc/Actions/Manager.Reset"}}}}
    body = dict(base["body"], FirmwareVersion="v2")
    assert evaluate(base, dict(base,body=body)) == []
    failure = evaluate(base,dict(base,body=dict(body,Actions={})))
    timeout = evaluate(base,dict(base,status=504))
    assert failure[0]["field"] == MANAGER_RESET and timeout[0]["failure"] == "request_failed"
    print(json.dumps(failure + timeout,indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
