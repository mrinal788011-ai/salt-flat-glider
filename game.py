"""Pilot a wind-driven glider across a seeded salt flat."""
import argparse
import random


def fly(seed):
    rng = random.Random(seed)
    lane = 2
    hull = 3
    print("SALT FLAT GLIDER | L = left, H = hold, R = right, Q = quit")
    print("The wind shifts you AFTER steering. The rails stop sideways drift.")
    for gate in range(1, 13):
        wind = rng.choice((-1, 0, 1))
        # Place the gate within reach after wind and both rail checks.
        def landing(steer):
            steered = max(0, min(4, lane + steer))
            return max(0, min(4, steered + wind))

        target = rng.choice(sorted({landing(s) for s in (-1, 0, 1)}))
        print(f"Gate {gate}/12 | Lane {lane + 1} | Opening {target + 1} | Wind {wind:+d} | Hull {hull}")
        while True:
            key = input("Steer> ").strip().lower()
            if key == "q":
                return
            if key in ("l", "h", "r"):
                break
            print("Choose L, H or R.")
        lane = landing({"l": -1, "h": 0, "r": 1}[key])
        if lane != target:
            hull -= 1
            print("Clipped the gate.")
        if hull == 0:
            print("Forced landing.")
            return
    print(f"Beacon reached with {hull} hull!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, help="repeat the same wind sequence")
    try:
        fly(parser.parse_args().seed)
    except (EOFError, KeyboardInterrupt):
        print("Flight ended.")
