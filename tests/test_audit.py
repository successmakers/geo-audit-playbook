import sys;sys.path.insert(0,'src')
from audit import score,CHECKS
def test_full(): assert score({k:True for k in CHECKS})['score']==100.0
def test_empty(): r=score({}); assert r['score']==0 and len(r['missing'])==12
