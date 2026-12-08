from arsenal.privesc.enum import nume, GTFO


def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}


def test_filtrare_periculoase():
    noi = {"/bin/cp", "/usr/bin/custom_safe"}
    periculoase = [c for c in sorted(noi) if nume(c) in GTFO]
    assert periculoase == ["/bin/cp"]
