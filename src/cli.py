import argparse
from .planner import Exercise, Workout, add_workout, list_days, suggest_split


def main(argv=None):
    p = argparse.ArgumentParser(prog="workout")
    sub = p.add_subparsers(dest="cmd")

    a = sub.add_parser("add")
    a.add_argument("day")
    a.add_argument("--ex", action="append", default=[], help="exercise spec name:sets:reps")

    sub.add_parser("list")
    sub.add_parser("suggest")

    ns = p.parse_args(argv)
    if ns.cmd == "add":
        exercises = []
        for spec in ns.ex:
            try:
                name, sets, reps = spec.split(":")
                exercises.append(Exercise(name=name, sets=int(sets), reps=int(reps)))
            except ValueError:
                raise SystemExit(f"bad --ex '{spec}', expected name:sets:reps")
        add_workout(Workout(day=ns.day, exercises=exercises))
        print("added", ns.day)
    elif ns.cmd == "list":
        for d in list_days():
            print(d)
    elif ns.cmd == "suggest":
        for s in suggest_split():
            print(s)
    else:
        p.print_help()

if __name__ == "__main__":
    main()
