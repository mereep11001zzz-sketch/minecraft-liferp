"""Summarise marked sections of external presentation logs for the R4 review.

frames CSV: recording,frame_id,present_ns
sections CSV: recording,version,site,run,action,pose,pass,start_ns,end_ns
Times are integer nanoseconds on the same monotonic presentation clock per recording.
"""
import argparse
import bisect
import csv
import itertools
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

VERSIONS = ("old", "reported", "candidate")
SITES = ("flower-family", "gravel")
ACTIONS = ("standing", "flight")
POSES = ("front_1", "down", "front_2")


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def statistics_ms(intervals):
    values = [v / 1e6 for _, v in intervals]
    ordered = sorted(values)
    def nearest(q):
        return ordered[math.ceil(q * len(ordered)) - 1]
    return dict(n=len(values), p50=statistics.median(values), p95=nearest(.95), p99=nearest(.99),
                maximum=max(values), over16=sum(t > 16.67 for t in values),
                over33=sum(t > 33.33 for t in values))


def summarize(frames_file, sections_file):
    times, ids = defaultdict(list), defaultdict(list)
    for row in rows(frames_file):
        rec = row["recording"]
        fid, ns = int(row["frame_id"]), int(row["present_ns"])
        if times[rec] and (ns <= times[rec][-1] or fid != ids[rec][-1]+1):
            raise ValueError(f"{rec}: incomplete or unordered frame sequence at {fid}")
        times[rec].append(ns)
        ids[rec].append(fid)
    groups, sections, used = defaultdict(dict), [], defaultdict(list)
    for row in rows(sections_file):
        rec, version, site = (row[k] for k in ("recording","version","site"))
        run, action, pose, number = int(row["run"]), row["action"], row["pose"], int(row["pass"])
        key = version,site,run,action,pose
        expected = 1 if action == "standing" else 5
        if (version not in VERSIONS or site not in SITES or run not in range(1,6) or action not in ACTIONS
                or pose not in POSES or not 1 <= number <= expected or number in groups[key]):
            raise ValueError(f"invalid section {key} pass {number}")
        start,end = int(row["start_ns"]),int(row["end_ns"])
        if end-start != (15 if action=="standing" else 3)*10**9:
            raise ValueError(f"invalid capture duration at {key}")
        if not times[rec] or start<times[rec][0] or end>times[rec][-1]:
            raise ValueError(f"{rec}: incomplete presentation log")
        if any(start < b and end > a for a,b in used[rec]):
            raise ValueError(f"overlapping marks for {rec}")
        used[rec].append((start,end))
        first = bisect.bisect_left(times[rec],start)
        stop = bisect.bisect_right(times[rec],end)
        intervals = [(ids[rec][i],times[rec][i]-times[rec][i-1]) for i in range(first+1,stop)]
        if not intervals:
            raise ValueError(f"{key}: no complete presented intervals")
        groups[key][number] = intervals
        stats = statistics_ms(intervals)
        for label, limit in (("16",16_670_000),("33",33_330_000)):
            longest = current = 0
            for _, duration in intervals:
                current = current+duration if duration>limit else 0
                longest = max(current,longest)
            stats["longest_over"+label+"_ms"] = longest/1e6
        sections.append(dict(**row, first_frame=ids[rec][first], last_frame=ids[rec][stop-1],
                             worst_frame=max(intervals,key=lambda x:x[1])[0], **stats))
    values, missing, summary = {}, [], []
    for key in itertools.product(VERSIONS,SITES,range(1,6),ACTIONS,POSES):
        passes = groups[key]
        if len(passes) != (1 if key[3]=="standing" else 5):
            missing.append(key)
            continue
        stats = statistics_ms([i for p in passes.values() for i in p])
        values[key] = stats
        summary.append(dict(version=key[0],site=key[1],run=key[2],action=key[3],pose=key[4],
                            within_8_33=stats["p95"]<=8.33, **stats))
    relative = []
    for site,action,metric in itertools.product(SITES,ACTIONS,("p50","p95")):
        for label in (*POSES,"down-front_1","front_2-front_1"):
            def samples(version):
                result = []
                for run in range(1,6):
                    parts = [values[version,site,run,action,p][metric] for p in label.split("-")]
                    result.append(parts[0] if len(parts)==1 else parts[0]-parts[1])
                return result
            try:
                old, new = samples("old"), samples("candidate")
            except KeyError:
                continue
            limit = statistics.median(old) + max(old)-min(old)
            relative.append(dict(site=site,action=action,metric=metric,pose=label,old=old,
                                 candidate=new,limit=limit,within_limit=statistics.median(new)<=limit))
    return dict(sections=sections, trials=summary, relative=relative, missing=missing)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    parser.add_argument("sections", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.frames,args.sections), indent=2))
