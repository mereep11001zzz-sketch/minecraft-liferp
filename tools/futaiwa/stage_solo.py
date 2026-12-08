"""Stage a stopped 26.1.2 Futaiwa solo trial in a new save, once. Requires nbtlib 2.0.4."""
import argparse
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from uuid import UUID

import nbtlib as nbt

DIM = "liferp:futaiwa"
RIDGE = (16.5, 85.4375, 43.5)
PLAN = Path(__file__).resolve().parents[2] / "docs/progress/09.1-02/futaiwa/review/revision-3/capture-plan.json"


def stage(source, target, site=None):
    source, target = source.resolve(strict=True), target.resolve()
    if target.exists() or target.is_relative_to(source) or source.is_relative_to(target):
        raise ValueError("the destination must be a new, independent save")
    if not (source / "dimensions/liferp/futaiwa").is_dir():
        raise ValueError("source has no Futaiwa dimension")
    settings = nbt.load(source / "level.dat")["Data"]
    owner = UUID(bytes=settings["singleplayer_uuid"].astype(">i4").tobytes())
    owner_file = Path("players/data") / f"{owner}.dat"
    if not (source / owner_file).is_file():
        raise ValueError("the recorded solo owner has no player data")
    target.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=target.parent) as temp:
        copied = Path(temp) / "world"
        shutil.copytree(source, copied, ignore=shutil.ignore_patterns("session.lock"))
        level = nbt.load(copied / "level.dat")
        data = level["Data"]
        data["LevelName"] = nbt.String(target.name)
        data["GameType"] = nbt.Int(2)
        data["allowCommands"] = nbt.Byte(0)
        data["spawn"] = nbt.Compound(pos=nbt.IntArray([16,85,43]), dimension=nbt.String(DIM),
                                     yaw=nbt.Float(-57.086), pitch=nbt.Float(12))
        level.save()
        player = nbt.load(copied / owner_file)
        player["Dimension"] = nbt.String(DIM)
        player["Pos"] = nbt.List[nbt.Double](RIDGE)
        player["Rotation"] = nbt.List[nbt.Float]([-57.086, 12.0])
        player["Motion"] = nbt.List[nbt.Double]([0,0,0])
        player["OnGround"] = nbt.Byte(1)
        player["fall_distance"] = nbt.Double(0)
        player["FallFlying"] = nbt.Byte(0)
        player["playerGameType"] = nbt.Int(2)
        for key in ("flying","mayfly","instabuild","invulnerable","mayBuild"):
            player["abilities"][key] = nbt.Byte(0)
        if site:
            point = next(s for s in json.loads(PLAN.read_text(encoding="utf-8"))["sites"] if s["id"] == site)
            player["Pos"] = nbt.List[nbt.Double]([point["x"],point["feet_y"],point["z"]])
            player["Rotation"] = nbt.List[nbt.Float]([point["yaw_deg"],point["front_pitch_deg"]])
            player["playerGameType"] = data["GameType"] = nbt.Int(1)
            for key in ("mayfly","instabuild","invulnerable","mayBuild"):
                player["abilities"][key] = nbt.Byte(1)
            level.save()
            store = copied / "data/minecraft"
            rules = nbt.load(store/"game_rules.dat")
            for key in ("minecraft:advance_time","minecraft:advance_weather"):
                rules["data"][key] = nbt.Byte(0)
            rules.save()
            weather = nbt.load(store/"weather.dat")
            for key in ("raining","thundering"):
                weather["data"][key] = nbt.Byte(0)
            weather.save()
            clocks = nbt.load(store/"world_clocks.dat")
            clocks["data"]["minecraft:overworld"]["total_ticks"] = nbt.Long(6000)
            clocks["data"]["minecraft:overworld"]["paused"] = nbt.Byte(1)
            clocks.save()
        player.save()
        saved = nbt.load(copied / owner_file)
        assert saved["Pos"] == player["Pos"] and saved["Dimension"] == DIM
        assert not saved["abilities"]["flying"] and saved["playerGameType"] == (1 if site else 2)
        assert nbt.load(copied/"level.dat")["Data"]["spawn"]["dimension"] == DIM
        copied.rename(target)
    print(f"{target.name}: solo owner staged at {tuple(map(float,saved['Pos']))}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--site", choices=("flower-family","gravel"), help="creative daytime performance copy")
    args = parser.parse_args()
    stage(args.source, args.target, args.site)
