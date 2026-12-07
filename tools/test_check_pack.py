from check_pack import check

REQ = {"roost-ultimate", "kubejs", "modular-machinery-reborn", "ftb-quests", "ftb-teams", "jei"}

def mod(slug, side="both"): return {"name": slug, "filename": slug + ".jar", "side": side, "slug": slug}
def base(n=200): return [mod(s) for s in REQ] + [mod(f"m{i}") for i in range(n)]

def test_ok():                 assert check(base(), {"mystical-agriculture"}, REQ, 200) == []
def test_too_few():            assert any("200" in v for v in check(base(10), set(), REQ, 200))
def test_excluded_present():   assert any("mystical-agriculture" in v for v in check(base() + [mod("mystical-agriculture")], {"mystical-agriculture"}, REQ, 200))
def test_excluded_prefix():    assert any("gregtech" in v for v in check(base() + [mod("gregtechceu-modern")], {"gregtech*"}, REQ, 200))
def test_required_missing():   assert any("kubejs" in v for v in check([m for m in base() if m["slug"] != "kubejs"], set(), REQ, 200))
def test_bad_side():           assert any("side" in v for v in check(base() + [mod("x", side="")], set(), REQ, 200))
def test_duplicate_slug():     assert any("m1" in v for v in check(base() + [mod("m1")], set(), REQ, 200))
