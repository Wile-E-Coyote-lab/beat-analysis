"""
analyze.py - prints BPM, key guess, and section boundaries for an audio file.

Usage:
    python analyze.py yourfile.wav

Paste the full output back to Claude.
"""
import sys
import numpy as np
import librosa

MAJOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MINOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def fmt(t):
    return "%d:%05.2f" % (int(t // 60), t % 60)


def estimate_key(y, sr):
    y_h = librosa.effects.harmonic(y)
    chroma = librosa.feature.chroma_cqt(y=y_h, sr=sr).mean(axis=1)
    scores = []
    for i in range(12):
        for mode, prof in (("major", MAJOR), ("minor", MINOR)):
            r = np.corrcoef(chroma, np.roll(prof, i))[0, 1]
            scores.append((r, NOTES[i], mode))
    scores.sort(reverse=True)
    return scores[:3]


def find_sections(y, sr, k=6):
    mfcc = librosa.feature.mfcc(y=y, sr=sr)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
    feats = np.vstack([
        librosa.util.normalize(mfcc, axis=1),
        librosa.util.normalize(chroma, axis=1),
    ])
    k = max(2, min(k, feats.shape[1] - 1))
    bounds = librosa.segment.agglomerative(feats, k)
    times = list(librosa.frames_to_time(bounds, sr=sr))
    times.append(librosa.get_duration(y=y, sr=sr))
    rms = librosa.feature.rms(y=y)[0]
    rms_times = librosa.times_like(rms, sr=sr)
    out = []
    for a, b in zip(times[:-1], times[1:]):
        mask = (rms_times >= a) & (rms_times < b)
        level = float(rms[mask].mean()) if mask.any() else 0.0
        out.append((a, b, level))
    return out


def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze.py yourfile.wav")
        sys.exit(1)

    path = sys.argv[1]
    y, sr = librosa.load(path, sr=22050, mono=True)
    duration = librosa.get_duration(y=y, sr=sr)

    tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
    tempo = float(np.atleast_1d(tempo)[0])

    print("=== ANALYSIS: %s ===" % path)
    print("Length: %s" % fmt(duration))
    print("Tempo estimate: %.1f BPM (could really be %.1f or %.1f, check by ear)"
          % (tempo, tempo / 2, tempo * 2))
    print("Beats detected: %d" % len(beats))

    print("Key guesses (best first):")
    for r, note, mode in estimate_key(y, sr):
        print("  %s %s (confidence %.2f)" % (note, mode, r))

    secs = find_sections(y, sr)
    peak = max(s[2] for s in secs) or 1.0
    print("Sections (loudness 0-10):")
    for i, (a, b, level) in enumerate(secs, 1):
        print("  %d. %s - %s   loudness %.1f" % (i, fmt(a), fmt(b), 10 * level / peak))
    print("=== END ===")


if __name__ == "__main__":
    main()
