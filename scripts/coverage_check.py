"""Measure Python source lines reached by unittest using only the standard library."""
from pathlib import Path
import sys
import trace
import unittest

root=Path(__file__).resolve().parents[1]
files={str(p.resolve()):set() for p in (root/"src/finguard").glob("*.py")}


def count(frame,event,arg):
    name=frame.f_code.co_filename
    if name not in files:
        return None
    if event=="line":
        files[name].add(frame.f_lineno)
    return count


sys.settrace(count)
suite=unittest.defaultTestLoader.discover(str(root/"tests"))
result=unittest.TextTestRunner(verbosity=1).run(suite)
sys.settrace(None)
covered=total=0
for name,hits in sorted(files.items()):
    possible=set(trace._find_executable_linenos(name))
    covered+=len(possible & hits)
    total+=len(possible)
    print(Path(name).name,len(possible & hits),"/",len(possible))
print(f"Python executable line estimate: {covered}/{total} ({100*covered/total:.1f}%)")
sys.exit(not result.wasSuccessful())
