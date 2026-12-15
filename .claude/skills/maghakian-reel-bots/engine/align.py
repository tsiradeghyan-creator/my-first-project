#!/usr/bin/env python3
"""Word timings for each beat without a speech model.

Pauses come from ffmpeg silencedetect. Words are split into as many speech
segments as there are pauses (cutting preferably at punctuation), then spread
inside each segment by length. Accurate to ~0.1-0.2 s on clean TTS, enough to
land a visual on a word.

Usage: python3 align.py episode.json  -> writes timeline.json next to it
"""
import json, os, re, subprocess, sys

PAD = 0.28          # breath between beats (s)
NOISE, MIN_SIL = "-35dB", 0.12
PUNCT = "։,՝.?՞!:;"


def duration(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", path]).decode())


def silences(path):
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                          f"silencedetect=noise={NOISE}:d={MIN_SIL}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
    e = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
    return list(zip(s, e + [None] * (len(s) - len(e))))


def speech_segments(path):
    dur = duration(path)
    segs, cur = [], 0.0
    for s, e in silences(path):
        if s > cur + 0.05:
            segs.append((cur, s))
        cur = e if e is not None else dur
    if cur < dur - 0.05:
        segs.append((cur, dur))
    return segs or [(0.0, dur)], dur


def weight(word):
    core = word.strip(PUNCT + "«»—-")
    return max(1, len(core)) + 1.5  # +1.5 ≈ word onset/offset


def split_words(words, k, seg_durs=None):
    """k groups of consecutive words. Cuts after punctuation are strongly preferred;
    ties are broken by how well each group's length matches its segment's duration."""
    n = len(words)
    if k >= n:
        return [[w] for w in words] + [[] for _ in range(k - n)]
    wts = [weight(w) for w in words]
    total = sum(wts)
    durs = seg_durs or [1.0] * k
    dtot = sum(durs)
    pref = [0]
    for x in wts:
        pref.append(pref[-1] + x)
    INF = float("inf")
    # dp[j][i] = best cost for first i words in j groups
    dp = [[INF] * (n + 1) for _ in range(k + 1)]
    back = [[0] * (n + 1) for _ in range(k + 1)]
    dp[0][0] = 0
    for j in range(1, k + 1):
        for i in range(j, n - (k - j) + 1):
            for m in range(j - 1, i):
                if dp[j - 1][m] == INF:
                    continue
                share = (pref[i] - pref[m]) / total
                cost = abs(share - durs[j - 1] / dtot)
                if j < k and words[i - 1][-1] not in PUNCT:
                    cost += 0.35
                c = dp[j - 1][m] + cost
                if c < dp[j][i]:
                    dp[j][i] = c; back[j][i] = m
    groups, i = [], n
    for j in range(k, 0, -1):
        m = back[j][i]
        groups.append(words[m:i]); i = m
    return groups[::-1]


def align_beat(text, path):
    words = text.split()
    segs, dur = speech_segments(path)
    if len(segs) > len(words):
        segs = segs[:len(words) - 1] + [(segs[len(words) - 1][0], segs[-1][1])]
    groups = split_words(words, len(segs), [b - a for a, b in segs])
    out = []
    for (a, b), g in zip(segs, groups):
        tot = sum(weight(w) for w in g) or 1
        t = a
        for w in g:
            d = (b - a) * weight(w) / tot
            out.append({"w": w, "s": round(t, 3), "e": round(t + d, 3)})
            t += d
    return out, dur


def main(ep_path):
    ep = json.load(open(ep_path))
    base = os.path.dirname(os.path.abspath(ep_path))
    t0, beats = 0.35, []          # small lead-in before the first word
    for b in ep["beats"]:
        audio = b["audio"] if os.path.isabs(b["audio"]) else os.path.join(base, b["audio"])
        words, dur = align_beat(b["voice"], audio)
        for w in words:
            w["s"] = round(w["s"] + t0, 3); w["e"] = round(w["e"] + t0, 3)
        beats.append({"start": round(t0, 3), "dur": round(dur, 3), "audio": audio, "words": words})
        t0 += dur + PAD
    tl = {"beats": beats, "end_card_start": round(t0, 3), "total": round(t0 + ep.get("end_card", 2.6), 3)}
    out = os.path.join(base, "timeline.json")
    json.dump(tl, open(out, "w"), ensure_ascii=False, indent=1)
    for i, b in enumerate(beats):
        print(i + 1, " ".join(f"{w['w']}@{w['s']:.2f}" for w in b["words"]))
    print("total", tl["total"])


if __name__ == "__main__":
    main(sys.argv[1])
