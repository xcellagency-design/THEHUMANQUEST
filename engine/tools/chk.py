"""Draw every still of the module named in THSQ_EP at several moments of its hold, as new and as carried over, and report any that raise.
Run it before previewing: a scene that only fails at T.LT = 0 would otherwise stop the motion render.

    THSQ_EP=ep07 python3 engine/tools/chk.py"""
import sys, os, importlib, traceback
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import thsq as T, life
ep = importlib.import_module(os.environ.get("THSQ_EP", "ep01")); bad = 0; n = 0
for ui, u in enumerate(ep.U):
    for fi, f in enumerate(u[1]):
        n += 1
        for lt in (0.0, 0.02, 0.1, 0.4, 1.0, 2.5):
            try:
                T.TT = 3.0+n*1.3+lt; T.LT = lt; T.LP = min(1, lt/2.2); T.GP = .5; T.FR = n*40; T.PREV = set(); T.CUR = set(); f()
                T.PREV = set(T.CUR); T.CUR = set(); f()
            except Exception as e:
                bad += 1; print("ERR line", ui, "still", fi, getattr(f, "scene", ""), "LT", lt, repr(e)[:200]); traceback.print_exc(limit=3); break
print("stills", n, "errors", bad)
