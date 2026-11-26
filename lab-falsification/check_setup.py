"""Setup check: python check_setup.py  (run it from the lab folder)."""
import sys

def fail(msg):
    print("\n[ERROR]", msg); sys.exit(1)

print("Python", sys.version.split()[0])
if sys.version_info < (3, 10):
    fail("Python 3.10 or newer is needed.")
try:
    import numpy, matplotlib, torch
    from staliro import staliro, TestOptions, Trace
    from staliro.models import blackbox
    from staliro.specifications import rtamt
except ImportError as e:
    if getattr(e, "name", None) in (None, "staliro.models") or "blackbox" in str(e):
        fail("PSY-TaLiRo has the wrong version: run 'pip install psy-taliro==1.0.0'.")
    fail(f"missing package ({e.name}). Did you activate the environment and run "
         f"'pip install -r requirements.txt'?")
print("torch", torch.__version__, "| numpy", numpy.__version__, "| matplotlib", matplotlib.__version__)

# the robustness of 'always (ad > 0)' on a trace whose minimum is 2 must be 2
spec = rtamt.parse_dense("always (ad > 0)", {"ad": 0})
rob = spec.evaluate(Trace(times=[0.0, 1.0, 2.0], states=[[5.0], [2.0], [7.0]])).value
if abs(float(rob) - 2.0) > 1e-9:
    fail(f"the STL robustness is wrong ({rob} instead of 2).")

# the network loads
from elements import ACCNetFull
net = ACCNetFull(in_dim=5)
net.load_state_dict(torch.load("model.pth"))

print("\nAll good. You can run the scripts, starting from 0_lead_dynamics.py.")
