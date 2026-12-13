from search import evalcompare


def _mode(n, ranks):
    r = lambda k: sum(1 for x in ranks if x and x <= k) / n
    mrr = sum(1 / x for x in ranks if x) / n
    return {"n": n, "r@1": r(1), "r@5": r(5), "r@10": r(10), "mrr": mrr}


def _run(ranks_by_id, mrr=None):
    ids = list(ranks_by_id)
    ranks = [ranks_by_id[i] for i in ids]
    summary = _mode(len(ids), ranks)
    if mrr is not None:
        summary["mrr"] = mrr
    return {"summary": {"modes": {"hybrid": summary}},
            "detail": {"hybrid": [{"id": i, "rank": ranks_by_id[i]} for i in ids]}}


def _base(n=100):
    return {f"q{i}": 1 for i in range(n)}


def test_compare_pass():
    old = _base()
    new = dict(old, q0=2)
    shared = _run(old, mrr=0.900)
    perlib = _run(new, mrr=0.893)
    ok, report = evalcompare.compare(shared, perlib)
    assert ok
    assert "q0: 1 -> 2" in report
    assert "hybrid" in report


def test_compare_fail_r5():
    old = _base()
    new = dict(old, q1=None, q2=7)
    ok, report = evalcompare.compare(_run(old), _run(new))
    assert not ok
    assert "q1: 1 -> None" in report and "q2: 1 -> 7" in report
    assert "r@5" in report


def test_compare_fail_mrr():
    old = _base()
    ok, report = evalcompare.compare(_run(old, mrr=0.900), _run(old, mrr=0.889))
    assert not ok
    assert "mrr" in report.lower()


def test_compare_improvement_passes():
    old = {f"q{i}": (None if i < 3 else 1) for i in range(100)}
    new = dict(old, q0=3, q1=4, q2=5)
    ok, report = evalcompare.compare(_run(old), _run(new))
    assert ok
    assert "q0: None -> 3" in report


def test_compare_one_question_slack_each_level():
    old = _base()
    new = dict(old, q0=2)           # r@1 down by one question only
    ok, _ = evalcompare.compare(_run(old, mrr=0.9), _run(new, mrr=0.9))
    assert ok
    new = dict(old, q0=2, q1=2)     # r@1 down by two
    ok, report = evalcompare.compare(_run(old, mrr=0.9), _run(new, mrr=0.9))
    assert not ok and "r@1" in report
