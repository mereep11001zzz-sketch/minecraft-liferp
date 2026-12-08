"""Exercise FML's client transformer on the packaged mod. No display, client main or world."""
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

READY = "LifeRP diagnostic hooks applied: ReviewFrame, ReviewPick, ReviewOutline"
FRAME = "dev/liferp/mixin/ReviewFrame.class"


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def run(args):
    with TemporaryDirectory() as work:
        root = Path(work)
        broken = root / "broken.jar"
        with ZipFile(args.old) as old, ZipFile(args.candidate) as new, ZipFile(broken, "w") as out:
            for entry in new.infolist():
                data = old.read(FRAME) if entry.filename == FRAME else new.read(entry)
                out.writestr(entry, data)
        cases = {}
        for name, jar, diagnose, should_load in (
                ("old-off", args.old, False, False),
                ("candidate-off", args.candidate, False, True),
                ("candidate-on", args.candidate, True, True),
                ("broken-off", broken, False, True),
                ("broken-on", broken, True, False)):
            folder = root / name
            mods = folder / "mods"
            mods.mkdir(parents=True)
            shutil.copyfile(jar, mods / "trial.jar")
            cmd = [str(args.java.resolve()), "-Djava.awt.headless=true", "-XX:ActiveProcessorCount=2",
                   "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8", "-Dstderr.encoding=UTF-8",
                   "-Dliferp.diagnose=" + str(diagnose).lower(), "@" + str(args.classpath_args.resolve()),
                   "@" + str(args.vm_args.resolve()), str(Path(__file__).with_name("VerifyReviewMixins.java").resolve())]
            result = subprocess.run(cmd, cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    encoding="utf8", errors="replace", timeout=90)
            log = result.stdout
            expected = ["Not loading early display in headless mode."]
            if should_load:
                expected.append("Entity: 1 handlers present")
                state = "present" if diagnose else "absent"
                for target, count in (("Minecraft",4),("LocalPlayer",1),("LevelRenderer",6)):
                    expected.append(f"{target}: {count} handlers {state}")
            else:
                expected.extend(["liferp$beforePick", "(0/1) succeeded. Scanned 0 target(s)."])
            if diagnose:
                expected.append("計測不能")
            elif name != "old-off":
                expected.append("LifeRP diagnostics OFF")
            if ((result.returncode == 0) != should_load or (READY in log) != (diagnose and should_load)
                    or not all(s in log for s in expected)):
                raise RuntimeError(f"{name}: unexpected transformer result (exit {result.returncode})\n{log}")
            cases[name] = dict(diagnostics=diagnose, exit_code=result.returncode,
                               all_hooks_applied=READY in log, expected_result_observed=True)
        return dict(old_sha256=sha(args.old), candidate_sha256=sha(args.candidate), cases=cases)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("java", "classpath-args", "vm-args", "old", "candidate"):
        parser.add_argument("--"+option, type=Path, required=True)
    print(json.dumps(run(parser.parse_args()), indent=2))
