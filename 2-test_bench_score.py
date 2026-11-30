"""f55 regression baseline: benchmark the v3 score path in-process (with JD = full model path).
Fixtures are repo-local so the same test runs locally and on CI runners."""
from pathlib import Path
from ats_score.core import score

FIXDIR = Path(__file__).parent / "fixtures"
FIX = FIXDIR / "resume_ml.docx"
JD = FIXDIR / "jd_ml.txt"

def test_score_bench_no_jd(benchmark):
    r = benchmark(score, FIX)
    assert r is not None

def test_score_bench_with_jd(benchmark):
    r = benchmark(score, FIX, JD)
    assert r is not None
