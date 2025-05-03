from src.planner import Exercise, Workout, add_workout, list_days, load_db

def test_add_and_list(tmp_path, monkeypatch):
    monkeypatch.setattr('src.planner.DATA_DIR', tmp_path)
    monkeypatch.setattr('src.planner.DB_PATH', tmp_path / 'workouts.json')
    add_workout(Workout(day='Mon', exercises=[Exercise('Bench', 3, 8)]))
    assert list_days() == ['Mon']
    db = load_db()
    assert 'workouts' in db and len(db['workouts']) == 1
