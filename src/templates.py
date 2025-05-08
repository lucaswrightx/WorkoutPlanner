from typing import Dict, List

def weekly_template() -> Dict[str, List[str]]:
    return {
        'Mon': ['Bench', 'Row', 'Squat'],
        'Tue': ['OHP', 'Pullup'],
        'Thu': ['Deadlift', 'Dip'],
        'Sat': ['Run']
    }
