"""ghbuddy - fictional greenhouse monitor CLI (case study, ND01).

Deliberately small: this file exists so AGENTS.md, skills, prompts and
harness checks have real code to reference. It is not production code.
"""

import argparse
import sys


def cmd_status(args):
    # Live path goes through robotos_edge only - never serial directly.
    src = "replay:" + args.replay if args.replay else "live board"
    print(f"[ghbuddy] status from {src}")
    print("  lost=0  t_us=...  (snapshot omitted in case study)")
    return 0


def cmd_record(args):
    print(f"[ghbuddy] record -> {args.output} (replay={args.replay})")
    return 0


def cmd_alert_test(args):
    print("[ghbuddy] alert-test: threshold path OK (simulated)")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="ghbuddy")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("status", cmd_status), ("record", cmd_record),
                     ("alert-test", cmd_alert_test)):
        sp = sub.add_parser(name)
        sp.add_argument("--replay", help="CSV recording instead of live board")
        if name == "record":
            sp.add_argument("-o", "--output", required=True)
        sp.set_defaults(fn=fn)
    args = p.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
