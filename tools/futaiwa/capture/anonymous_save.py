"""Export the dedicated world's terrain and neutral review player. No original player files are copied."""

import gzip
import hashlib
import io
import re
import struct
import zlib
from pathlib import Path
from uuid import UUID
from zipfile import ZipFile, ZIP_DEFLATED

import nbtlib as n


WORLD = "Futaiwa-09102-R4"
OWNER = UUID("00000000-0000-4000-8000-000000000042")
JAR = "liferp-futaiwa-0.9.1-02-r4.2.jar"
DIGEST = "770400ee668bbbacc524b208d8bb636274d5e01a14ec4ebaa02f4afeb08720a2"


def nbt_bytes(root):
    out = io.BytesIO()
    n.File(root).write(out)
    return out.getvalue()


def validate(tag, keys, strings):
    if isinstance(tag, n.Compound):
        if not set(tag) <= keys:
            raise ValueError("Unexpected NBT field")
        for value in tag.values():
            validate(value, keys, strings)
    elif isinstance(tag, n.List):
        for value in tag:
            validate(value, keys, strings)
    elif isinstance(tag, n.String) and str(tag) not in strings:
        raise ValueError("Unexpected NBT text")


def region(path):
    source = path.read_bytes()
    result = bytearray(8192)
    keys = set(("DataVersion xPos yPos zPos Status LastUpdate InhabitedTime isLightOn sections Y "
                "block_states biomes palette data SkyLight BlockLight Name Properties snowy Heightmaps "
                "WORLD_SURFACE WORLD_SURFACE_WG OCEAN_FLOOR OCEAN_FLOOR_WG MOTION_BLOCKING "
                "MOTION_BLOCKING_NO_LEAVES PostProcessing structures starts References entities "
                "block_entities fluid_ticks block_ticks").split())
    strings = set(("minecraft:full minecraft:carvers minecraft:structure_starts minecraft:initialize_light "
                   "minecraft:biomes minecraft:air minecraft:plains minecraft:the_void minecraft:bedrock "
                   "minecraft:dirt minecraft:grass_block liferp:ground true false").split())
    for slot in range(0, 4096, 4):
        start = int.from_bytes(source[slot:slot+3], "big") * 4096
        if not start:
            continue
        length = int.from_bytes(source[start:start+4], "big")
        if source[start+4] != 2:
            raise ValueError("Unexpected region compression")
        chunk = n.File.parse(io.BytesIO(zlib.decompress(source[start+5:start+4+length])))
        for name in ("entities", "block_entities", "fluid_ticks", "block_ticks"):
            if chunk.get(name):
                raise ValueError("Expected empty entity/tick lists in fixture")
        validate(chunk, keys, strings)
        chunk["InhabitedTime"] = n.Long(0)
        compressed = zlib.compress(nbt_bytes(chunk))
        record = struct.pack(">IB", len(compressed)+1, 2) + compressed
        sectors = (len(record)+4095)//4096
        result[slot:slot+4] = (len(result)//4096 * 256 + sectors).to_bytes(4, "big")
        result.extend(record.ljust(4096*sectors, b"\0"))
    return result


def pack(game, target):
    src = game / "saves" / WORLD
    data = n.load(src / "level.dat")["Data"]
    if data["LevelName"] != WORLD or int(data["DataVersion"]) != 4790:
        raise ValueError("Unexpected source save")
    jar = game / "mods" / JAR
    with jar.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != DIGEST:
            raise ValueError("Candidate hash mismatch")
    uuid_array = n.IntArray(struct.unpack(">4i", OWNER.bytes))
    level = {key: data[key] for key in ("difficulty_settings", "neoDayTimeFraction", "Time", "GameType",
             "version", "spawn", "Version", "neoDayTimePerTick", "initialized", "DataVersion",
             "allowCommands", "DataPacks")}
    validate(n.Compound(level), set(level) | set("difficulty hardcore locked pos pitch dimension yaw Snapshot "
             "Series Id Name Enabled Disabled".split()), {"peaceful", "liferp:futaiwa", "main", "26.1.2",
             "vanilla", "mod_data", "minecart_improvements", "redstone_experiments", "trade_rebalance"})
    level.update(LevelName=n.String(WORLD), singleplayer_uuid=uuid_array, confirmedExperimentalSettings=n.Byte(1))
    player = dict(DataVersion=n.Int(4790), UUID=uuid_array, Dimension=n.String("liferp:futaiwa"),
                  Pos=n.List[n.Double]([16.5, 85.4375, 43.5]), Rotation=n.List[n.Float]([-57.086,12]),
                  Motion=n.List[n.Double]([0,0,0]), OnGround=n.Byte(1), Health=n.Float(20),
                  foodLevel=n.Int(20), playerGameType=n.Int(2))
    prefix = f"saves/{WORLD}/"
    with ZipFile(target, "x", compression=ZIP_DEFLATED, compresslevel=1) as archive:
        archive.write(jar, f"mods/{JAR}")
        def write(name, value):
            archive.writestr(prefix+name, gzip.compress(nbt_bytes(value), mtime=0))
        write("level.dat", dict(Data=n.Compound(level)))
        write(f"players/data/{OWNER}.dat", player)
        for name in ("world_gen_settings", "world_clocks", "weather", "game_rules"):
            path = f"data/minecraft/{name}.dat"
            root = n.load(src / path)
            if name == "game_rules":
                # Only the settings that affect this short walk are needed.
                root["data"] = n.Compound({k: root["data"][k] for k in
                    ("minecraft:advance_time", "minecraft:advance_weather", "minecraft:spawn_mobs")
                    if k in root["data"]})
            validate(root, set(("DataVersion data bonus_chest seed generate_structures dimensions minecraft:overworld "
                "minecraft:the_end liferp:futaiwa type generator settings biome layers height block features "
                "structure_overrides lakes total_ticks paused rain_time raining thundering thunder_time "
                "clear_weather_time minecraft:advance_time minecraft:advance_weather minecraft:spawn_mobs").split()),
                {"minecraft:flat", "minecraft:overworld", "minecraft:plains", "minecraft:bedrock",
                 "minecraft:grass_block", "liferp:futaiwa", "minecraft:the_void"})
            write(path, root)
        for dim in ("minecraft/overworld", "liferp/futaiwa"):
            files = sorted((src / "dimensions" / dim / "region").glob("*.mca"))
            if not files:
                raise ValueError("Missing terrain")
            for path in files:
                if not re.fullmatch(r"r\.-?\d+\.-?\d+\.mca", path.name):
                    raise ValueError("Unexpected region name")
                archive.writestr(prefix+path.relative_to(src).as_posix(), region(path))
