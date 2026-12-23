"""Offline release self-test using the public CSV source files, not a blind model benchmark."""
import argparse,tempfile
p=argparse.ArgumentParser();p.add_argument("--root",required=True);ROOT=p.parse_args().root

def expect_error(call):
    try: call()
    except (ValueError,KeyError,FileNotFoundError): return
    raise AssertionError("Expected rejection")

from quality import audit
r=audit(ROOT)
assert (r["metrics"],r["structural_gates"],r["control_records"],r["scenarios"],r["coordinates"],r["unmeasured_dimensions"])==(66,16,12,4,131,9)
assert r["coordinates_with_all_three_reported_modalities"]==131

print("PASS")
