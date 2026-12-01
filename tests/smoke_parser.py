import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))
from app.ai import deterministic_analysis
sample = '''# THE LAST TRAIN
### SCENE 1 – INT. RAILWAY STATION – NIGHT
AARAV
You promised you'd come back.
### SCENE 2 – INT. WAITING AREA – NIGHT
MEERA
Are you waiting for someone?
### SCENE 3 – EXT. PLATFORM – NIGHT
AARAV
Then tell me why she disappeared.
### SCENE 4 – INT. TRAIN – NIGHT
MOTHER (V.O.)
Sometimes leaving is the only way.
### SCENE 5 – EXT. PLATFORM – NIGHT
FADE OUT.
THE END'''
r = deterministic_analysis(sample)
assert len(r['scenes']) == 5, r['scenes']
assert [x['name'] for x in r['characters']] == ['AARAV', 'MEERA', 'MOTHER'], r['characters']
print('PASS: 5 scenes and 3 characters extracted; title/end markers excluded.')
