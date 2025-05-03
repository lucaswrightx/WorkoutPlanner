from __future__ import annotations
import json
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
from typing import List, Dict, Any

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)
DB_PATH = DATA_DIR / "workouts.json"

@dataclass
class Exercise:
    name: str
    sets: int
    reps: int

@dataclass
class Workout:
    day: str  # e.g., 'Mon'
    exercises: List[Exercise]


def load_db() -> Dict[str, Any]:
    if DB_PATH.exists():
        return json.loads(DB_PATH.read_text())
    return {"workouts": []}


def save_db(db: Dict[str, Any]) -> None:
    DB_PATH.write_text(json.dumps(db, indent=2))


def add_workout(w: Workout) -> None:
    db = load_db()
    db.setdefault("workouts", []).append({
        "day": w.day,
        "exercises": [asdict(e) for e in w.exercises],
        "created": date.today().isoformat(),
    })
    save_db(db)


def list_days() -> List[str]:
    db = load_db()
    return [item["day"] for item in db.get("workouts", [])]


def suggest_split() -> List[str]:
    # naive 4-day split
    return ["Push", "Pull", "Legs", "Full Body"]
