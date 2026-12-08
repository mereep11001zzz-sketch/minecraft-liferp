"""Print the dedicated solo owner's position and movement counters without their UUID."""

import argparse
import json
from pathlib import Path
from uuid import UUID

import nbtlib


def read_state(save):
    level = nbtlib.load(save / "level.dat")["Data"]
    if str(level["LevelName"]) != "Futaiwa-09102-R4":
        raise ValueError("Expected the dedicated Futaiwa-09102-R4 save")
    owner = UUID(bytes=level["singleplayer_uuid"].astype(">i4").tobytes())
    player = nbtlib.load(save / "players/data" / f"{owner}.dat")
    stats = json.loads((save / "players/stats" / f"{owner}.json").read_bytes())
    movement = stats["stats"].get("minecraft:custom", {})
    return {
        "world": str(level["LevelName"]),
        "dimension": str(player["Dimension"]),
        "position": list(map(float, player["Pos"])),
        "rotation": list(map(float, player["Rotation"])),
        "on_ground": bool(player["OnGround"]),
        "flying": bool(player["abilities"]["flying"]),
        "movement": {key: movement.get(f"minecraft:{key}", 0)
                     for key in ("walk_one_cm", "sprint_one_cm", "crouch_one_cm", "jump")},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("save", type=Path, help="Directory of the stopped trial save")
    print(json.dumps(read_state(parser.parse_args().save), indent=2, allow_nan=False))
