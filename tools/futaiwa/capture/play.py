"""Record the actual R4.2 client on an ephemeral Linux display."""

import json
import math
import os
from pathlib import Path
import re
import subprocess as sp
import time
from uuid import UUID

import nbtlib


trial = Path(os.environ["TRIAL"])
runtime = trial / "runtime"
game = trial / "game"
output = trial / "output"
world = "Futaiwa-09102-R4"
save = game / "saves" / world
moddev = runtime / "build/moddev"
owner = UUID(bytes=nbtlib.load(save / "level.dat")["Data"]["singleplayer_uuid"].astype(">i4").tobytes())


def state():
    p = nbtlib.load(save / "players/data" / f"{owner}.dat")
    stats = save / "players/stats" / f"{owner}.json"
    walk = json.loads(stats.read_bytes())["stats"].get("minecraft:custom", {}) if stats.exists() else {}
    return dict(position=list(map(float, p["Pos"])), rotation=list(map(float, p["Rotation"])),
                dimension=str(p["Dimension"]), walked_cm=walk.get("minecraft:walk_one_cm", 0))


def shot(name):
    sp.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-f", "x11grab", "-video_size", "854x480",
            "-i", os.environ["DISPLAY"], "-frames:v", "1", "-threads", "1", str(output / (name + ".png"))],
           timeout=15, check=True)


def session(number):
    args = ["java", "-Xmx3600m", "-XX:ActiveProcessorCount=4", "-cp", (runtime / "classpath.txt").read_text(),
            f"@{moddev}/clientRunVmArgs.txt", "-Dliferp.diagnose=false", "-Dliferp.originalSurface=false",
            "net.neoforged.devlaunch.Main", f"@{moddev}/clientRunProgramArgs.txt",
            "--gameDir", str(game), "--username", "FutaiwaReview", "--uuid", str(owner),
            "--width", "854", "--height", "480", "--fullscreen", "--quickPlaySingleplayer", world]
    raw = trial / f"session-{number}.mp4"
    begin = time.monotonic()
    recorder = sp.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "x11grab",
                         "-framerate", "12", "-video_size", "854x480", "-i", os.environ["DISPLAY"],
                         "-an", "-c:v", "libx264", "-preset", "ultrafast", "-threads", "2",
                         "-pix_fmt", "yuv420p", str(raw)], stdin=sp.PIPE)
    console = trial / f"console-{number}.txt"
    with console.open("w") as stream:
        client = sp.Popen(args, cwd=game, stdout=stream, stderr=sp.STDOUT)
    try:
        deadline = begin + 240
        while time.monotonic() < deadline:
            log = console.read_text(errors="replace")
            matches = re.search(r'logged in with entity id \d+ at \(([-\d., ]+)\)', log)
            if matches:
                joined = time.monotonic()
                break
            if client.poll() is not None:
                raise RuntimeError("client exited before entry")
            time.sleep(0.5)
        else:
            raise RuntimeError("entry timed out")
        time.sleep(18)
        if client.poll() is not None:
            raise RuntimeError("client exited after entry")
        windows = sp.check_output(["wmctrl", "-lp"], text=True)
        window = next(line.split()[0] for line in windows.splitlines()
                      if len(line.split()) >= 5 and "minecraft" in line.lower())
        sp.run(["wmctrl", "-ia", window], check=True)
        shot("ridge" if number == 1 else "reentry")
        if number == 1:
            for _ in range(8):
                sp.run(["xdotool", "mousemove_relative", "--", "10", "3"], check=True)
                time.sleep(0.12)
            time.sleep(1)
            shot("look")
            sp.run(["xdotool", "keydown", "w"], check=True)
            try:
                time.sleep(1.5)
            finally:
                sp.run(["xdotool", "keyup", "w"], check=True)
            time.sleep(3)
            shot("after-walk")
        quit_time = time.monotonic()
        sp.run(["wmctrl", "-ic", window], check=True)
        if client.wait(timeout=75) != 0:
            raise RuntimeError("client exited abnormally during save")
        log = console.read_text(errors="replace")
        if "Saving players" not in log or "Saving worlds" not in log or "Preparing crash report" in log:
            raise RuntimeError("normal shutdown and save not confirmed")
        return dict(entry=list(map(float, matches[1].split(","))), joined=joined-begin,
                    seconds_before_quit=quit_time-joined, saved=state())
    except Exception:
        # Do not publish console dumps or the private runtime. Only retain a game screenshot for diagnosis.
        shot(f"interrupted-{number}")
        lines = console.read_text(errors="replace").splitlines()
        for line in [s for s in lines if re.search(r'Exception|Caused by|ERROR|FATAL', s)][-12:]:
            print(line[:320], flush=True)
        raise
    finally:
        if client.poll() is None:
            client.terminate()
        recorder.communicate(input=b"q", timeout=30)


def main():
    sp.Popen(["openbox"], stdout=sp.DEVNULL, stderr=sp.DEVNULL)
    (game / "options.txt").write_text("version:4790\nautoJump:false\nfov:0.0\nguiScale:2\n"
            "fullscreen:true\nrenderDistance:5\nsimulationDistance:5\nmaxFps:30\n"
            "onboardAccessibility:false\ntutorialStep:none\npauseOnLostFocus:false\nrawMouseInput:false\n")
    initial = state()
    first = session(1)
    second = session(2)
    result = {"initial": initial, "first": first, "second": second}
    (output / "observations.json").write_text(json.dumps(result, indent=2))
    for i, run in enumerate((first, second), 1):
        sp.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(max(0, run["joined"]-1)),
                "-i", str(trial / f"session-{i}.mp4"), "-t", str(run["seconds_before_quit"]+1),
                "-c:v", "libx264", "-preset", "fast", "-crf", "22", "-movflags", "+faststart",
                str(output / f"play-{i}.mp4")], check=True)
    if (first["saved"]["walked_cm"] <= initial["walked_cm"]
            or math.dist(first["saved"]["rotation"], initial["rotation"]) < 0.1
            or math.dist(first["saved"]["position"], initial["position"]) < 0.01
            or math.dist(first["saved"]["position"], second["entry"]) > 0.001):
        raise RuntimeError("movement or saved position did not match")


if __name__ == "__main__":
    main()
