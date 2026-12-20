import os
ENTRY = 'human. the bowl is empty. this is not a drill. also i saw a squirrel and handled it emotionally. come home. bring cheese.'
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(os.path.join(out, "entry.txt"), 0o644)
except OSError:
    pass
print(ENTRY)
