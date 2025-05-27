import json, sys
from pathlib import Path
p = Path('data/workouts.json')
if not p.exists():
    sys.exit(0)
obj = json.loads(p.read_text()).get('workouts', [])
for row in obj:
    print(json.dumps(row))
