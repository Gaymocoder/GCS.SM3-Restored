import sys, os
sys.path.insert(0, os.path.expanduser("~/SM3-archive/research/script_vm/tools"))
import sx, chuck_disasm as dz
from pack_dir import read_dir
pack, targets = sys.argv[1], sys.argv[2:]
d = open(pack, "rb").read()
end, base, recs = read_dir(d)
for h, t, o, s in recs:
    if t != 13: continue
    p = sx.parse(d[o:o+s])
    idx = {i: st for i, st in enumerate(p["strings"]) if any(st.startswith(x) for x in targets)}
    if not idx: continue
    for ob in p["objects"]:
        for f in ob["funcs"]:
            try: ins = dz.disasm_function(p, f)
            except Exception: continue
            strs = [p["strings"][x[5][0]] for x in ins if x[3] == 2 and x[5] and x[5][1] == 0 and x[5][0] < len(p["strings"])]
            hit = [x for x in strs if x in idx.values()]
            if hit:
                print(p["name"], "func", f.get("name") or hex(f["fullname"]), "|", " ".join(x for x in strs if "_" in x)[:600])
