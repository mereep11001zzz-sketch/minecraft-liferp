"""Open only the verified Futaiwa singleplayer copy using the local offline runtime."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tomllib
from uuid import UUID
from zipfile import BadZipFile, ZipFile

import nbtlib


ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "run/revision42-solo"
WORLD = "Futaiwa-09102-R4"
VERSION = "0.9.1-02-r4.2"
JAR = f"liferp-futaiwa-{VERSION}.jar"
SHA256 = "770400ee668bbbacc524b208d8bb636274d5e01a14ec4ebaa02f4afeb08720a2"
# Verified against the two gameplay recordings from GitHub Actions run 47987785319.
PLAY_VERIFIED_SHA256 = "770400ee668bbbacc524b208d8bb636274d5e01a14ec4ebaa02f4afeb08720a2"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def file(path):
    require(path.is_file() and path.stat().st_size > 0, f"必要なファイルがありません。{path}")
    return path


def check_mods(directory):
    jars = sorted(p.name for p in directory.iterdir() if p.suffix.lower() == ".jar")
    require(jars == [JAR], f"専用 mods の JAR が一致しません。必要 {JAR} ／ 検出 {', '.join(jars) or 'なし'}")
    jar = file(directory / JAR)
    with jar.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    require(digest == SHA256, f"{JAR} の SHA-256 が一致しません。検出 {digest}")
    with ZipFile(jar) as archive:
        mods = tomllib.loads(archive.read("META-INF/neoforge.mods.toml").decode())["mods"]
    require([(m["modId"], m["version"]) for m in mods] == [("liferp", VERSION)],
            "JAR 内の LifeRP の版が一致しません。")


def command():
    check_mods(GAME / "mods")
    save = GAME / "saves" / WORLD
    require(save.resolve() == save and GAME.resolve() == GAME, "専用セーブの実パスが一致しません。")
    data = nbtlib.load(file(save / "level.dat"))["Data"]
    require(str(data["LevelName"]) == WORLD, "level.dat のワールド名が一致しません。")
    owner = UUID(bytes=data["singleplayer_uuid"].astype(">i4").tobytes())
    file(save / "players/data" / f"{owner}.dat")
    require(any((save / "dimensions/liferp/futaiwa/region").glob("*.mca")), "双岩沢の地形データがありません。")
    file(GAME / "options.txt")

    jdk = ROOT / ".work/jdk/jdk-25.0.5.1+2"
    java = file(jdk / "bin/java.exe")
    require('JAVA_VERSION="25.0.5.1"' in file(jdk / "release").read_text(), "専用 JDK の版が違います。")
    cp = file(ROOT / "run/vegetation-solo/classpath.txt")
    lines = cp.read_text(encoding="utf-8").splitlines()
    require(len(lines) == 2 and lines[0] == "-cp" and lines[1].startswith('"') and lines[1].endswith('"'),
            "専用クラスパスの形式が違います。")
    jars = [file(Path(s)) for s in lines[1][1:-1].split(";")]
    names = {p.name for p in jars}
    require(all(p.is_absolute() and p.suffix == ".jar" and not p.name.lower().startswith("liferp")
                for p in jars), "専用クラスパスに想定外の MOD またはディレクトリがあります。")
    require({"minecraft-patched-26.1.2.130.jar", "neoforge-26.1.2.130-universal.jar",
             "DevLaunch-1.0.2.jar"} <= names, "固定版のクライアントまたは NeoForge がありません。")

    moddev = ROOT / "build/moddev"
    args = [s.strip() for s in file(moddev / "clientRunProgramArgs.txt").read_text().splitlines()
            if s.strip() and not s.startswith("#")]
    require(len(args) == 7 and args[:-1] == ["net.neoforged.fml.startup.Client", "--version",
            "26.1.2.130", "--assetIndex", "30", "--assetsDir"], "固定版の起動引数が一致しません。")
    assets = Path(args[-1].replace("\\\\", "\\"))
    index = json.loads(file(assets / "indexes/30.json").read_bytes())["objects"]
    require(bool(index), "アセット索引が空です。")
    for obj in index.values():
        digest = obj["hash"]
        path = assets / "objects" / digest[:2] / digest
        require(path.is_file() and path.stat().st_size == obj["size"], f"アセットが不足しています。{digest}")
    log_config = file(moddev / "clientLog4j2.xml")
    return [str(java), "-XX:ActiveProcessorCount=4", "-Xmx2400m", f"@{cp}",
            "--sun-misc-unsafe-memory-access=allow", "--enable-native-access=ALL-UNNAMED",
            "--add-opens", "java.base/java.lang.invoke=ALL-UNNAMED",
            "--add-exports", "jdk.naming.dns/com.sun.jndi.dns=java.naming",
            f"-Dlog4j2.configurationFile={log_config}", "-Djava.net.preferIPv6Addresses=system",
            "-Dliferp.diagnose=false", "-Dliferp.originalSurface=false",
            "net.neoforged.devlaunch.Main", *args[:-1], str(assets),
            "--gameDir", str(GAME), "--uuid", str(owner), "--quickPlaySingleplayer", WORLD]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="ファイル検査のみ")
    args = parser.parse_args()
    try:
        launch = command()
        print(f"ファイル確認済み　{JAR}\nSHA-256　{SHA256}", flush=True)
        if args.check:
            print("ファイル検査のみ。Minecraft は起動していません。")
            return 0
        require(SHA256 == PLAY_VERIFIED_SHA256,
                "R4.2 は実プレイ未検証です。初回描画・歩行・保存後の再入場の確認待ちです。")
        env = os.environ.copy()
        for name in ("MOD_CLASSES", "CLASSPATH", "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS", "_JAVA_OPTIONS"):
            env.pop(name, None)
        return subprocess.run(launch, cwd=GAME, env=env).returncode
    except (OSError, ValueError, KeyError, BadZipFile) as error:
        print(f"起動を中止しました。{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
