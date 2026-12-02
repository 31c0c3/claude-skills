"""Print beats between START and END seconds, with onset strength.

Usage: beats.py AUDIO START END
"""

import sys

import librosa
import numpy as np

path, start, end = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
y, sr = librosa.load(path, sr=None)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
print("tempo:", np.round(tempo, 1))
onset_env = librosa.onset.onset_strength(y=y, sr=sr)
times = librosa.times_like(onset_env, sr=sr)
for b in beats:
    if start <= b <= end:
        strength = onset_env[np.argmin(np.abs(times - b))]
        print(f"beat {b:6.2f}s  onset {strength:5.2f}")
