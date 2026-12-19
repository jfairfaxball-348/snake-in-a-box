#!/usr/bin/env python3
"""Fetch the external witnesses used by S027, pinned by git blob SHA, into ./inputs.

External data is not vendored: the Caltech data repository has no licence file.
Requires the GitHub CLI (`gh`) to be authenticated. Run from this directory:
    python fetch_inputs.py
"""
import base64, csv, io, json, os, subprocess

PINS = {
    # daniel-munro/leaps-in-bounds (MIT), commit 8c54c102b7c0d1c073725987d04f6acb4a871903
    "lib191": ("daniel-munro/leaps-in-bounds", "3da7200fece0780a94fe16fc64ed65cf218c2930"),
    "lib98": ("daniel-munro/leaps-in-bounds", "56a061529d90130c3b4df9305c9efa426cf9923e"),
    "lib50": ("daniel-munro/leaps-in-bounds", "d829351caab440a477115bcc2acfa63103d2dbee"),
    "lib26": ("daniel-munro/leaps-in-bounds", "f2a2614b6e0bd5b7b41958e597683201dc4a48b6"),
    # Math-AI-Caltech/Snake-in-the-Box (no licence file), commit 46c765399353a588ea50444a5d6610f53102b1c2
    "coils": ("Math-AI-Caltech/Snake-in-the-Box", "524b75cf899b1b120291997809d18409694fdbdd"),
    "beam190": ("Math-AI-Caltech/Snake-in-the-Box", "ae26bcfe5aa5bc63862336ca16d227fd380e0269"),
}


def blob(repo, sha):
    out = subprocess.run(["gh", "api", f"repos/{repo}/git/blobs/{sha}"], check=True,
                         capture_output=True, text=True).stdout
    return base64.b64decode(json.loads(out)["content"]).decode()


def yml_data(text):
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("data:"):
            return line.split(":", 1)[1].strip().strip("'\"")
    raise ValueError("no data field")


def main():
    os.makedirs("inputs/b190", exist_ok=True)
    open("inputs/s9-lower-191.txt", "w").write(blob(*PINS["lib191"]).strip())
    open("inputs/s8.txt", "w").write(yml_data(blob(*PINS["lib98"])))
    open("inputs/s7.txt", "w").write(yml_data(blob(*PINS["lib50"])))
    open("inputs/s6.txt", "w").write(yml_data(blob(*PINS["lib26"])))
    rows = list(csv.DictReader(io.StringIO(blob(*PINS["coils"]))))
    coil = [r for r in rows if r["n"] == "9"][0]
    open("inputs/coil192.txt", "w").write("".join(coil["actions"].split()))
    rows = list(csv.DictReader(io.StringIO(blob(*PINS["beam190"]))))
    for i, r in enumerate(rows):
        open(f"inputs/b190/b{i:03d}.txt", "w").write(r["actions"])
    open("inputs/beam190.csv", "w").write(blob(*PINS["beam190"]))
    print("fetched", 6 + len(rows), "inputs")


if __name__ == "__main__":
    main()
