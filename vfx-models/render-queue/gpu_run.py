"""Render queue for this PC (4 GB GPU, 16 GB RAM), shared by all agents.

Usage: python gpu_run.py <label> <command> [args...]
Runs up to two jobs at once: the second only starts when enough memory is free.
Agents go in ORDER (oldest first): a job waits while an earlier agent has one waiting.
A lock frees itself if its process dies.
"""
import ctypes, msvcrt, os, subprocess, sys, time

here = os.path.dirname(os.path.abspath(__file__))
ORDER = ["clothing", "world", "ui", "earth", "tai-ken", "nin-med", "fuin-gen"]
MIN_FREE_RAM_MB = 3000
MAX_GPU_USED_MB = 2200


class MemStatus(ctypes.Structure):
    _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
        (n, ctypes.c_ulonglong) for n in ("total", "avail", "tp", "ap", "tv", "av", "ae")]


def room_for_second():
    m = MemStatus()
    m.length = ctypes.sizeof(m)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    if m.avail / 1048576 < MIN_FREE_RAM_MB:
        return False
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=10).stdout
        return int(out.split()[0]) < MAX_GPU_USED_MB
    except Exception:
        return False


def try_lock(f):
    try:
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        return True
    except OSError:
        return False


def beat(rank):
    with open(os.path.join(here, f"waiting-{rank}"), "w") as f:
        f.write(str(time.time()))


def earlier_waiting(rank):
    for r in range(rank):
        try:
            if time.time() - os.path.getmtime(os.path.join(here, f"waiting-{r}")) < 6:
                return True
        except OSError:
            pass
    return False


def main():
    label, cmd = sys.argv[1], sys.argv[2:]
    a = open(os.path.join(here, "gpu.lock"), "a+b")
    b = open(os.path.join(here, "gpu2.lock"), "a+b")
    start = time.time()
    next_b = 0
    rank = ORDER.index(label) if label in ORDER else len(ORDER)
    while True:
        beat(rank)
        if earlier_waiting(rank):
            time.sleep(1)
            continue
        waited = time.time() - start
        if try_lock(a):
            slot, name = a, 1
            break
        if time.time() >= next_b:
            next_b = time.time() + 4
            if try_lock(b):
                if room_for_second():
                    slot, name = b, 2
                    break
                b.seek(0)
                msvcrt.locking(b.fileno(), msvcrt.LK_UNLCK, 1)
        time.sleep(0.1 if waited > 120 else 0.4 if waited > 30 else 1.5)
    waited = time.time() - start
    t = time.time()
    code = subprocess.call(cmd)
    with open(os.path.join(here, "log.txt"), "a", encoding="utf-8") as log:
        log.write(f"{time.strftime('%H:%M:%S')} {label} slot {name} waited {waited:.0f}s "
                  f"ran {time.time() - t:.0f}s exit {code}\n")
    slot.seek(0)
    msvcrt.locking(slot.fileno(), msvcrt.LK_UNLCK, 1)
    sys.exit(code)


main()
