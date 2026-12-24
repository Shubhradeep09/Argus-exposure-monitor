import database
from matcher import scan_text
from collectors import lookalike, kev

W = {"domain": "examplefinance.in", "email_domain": "examplefinance.in",
     "ip_ranges": ["203.0.113.0/24"], "software": [{"vendor": "fortinet", "product": "fortios"}]}

def test_scan_masks_and_ignores_others(tmp_path):
    text = open("sample_data/fake_leak.txt").read()
    found = scan_text(text, "x", W, "t")
    assert sorted(f["kind"] for f in found) == ["AWS access key", "Company IP address", "Company email"]
    assert "AKIAFAKEFAKEFAKE1234" not in str(found)
    db = database.connect(tmp_path / "t.db")
    assert database.save(db, found) == 3
    assert database.save(db, found) == 0

def test_lookalike():
    hits = lookalike.collect(W, check=lambda d: d == "examplefinance.com")
    assert [h["detail"] for h in hits] == ["examplefinance.com"]

def test_kev():
    v = [{"vendorProject": "Fortinet", "product": "FortiOS", "cveID": "CVE-0000-0000", "vulnerabilityName": "fake"}]
    assert len(kev.match(v, W)) == 1

def test_form_input_is_checked():
    import company
    watch, errors = company.build_watch("A", "https://www.Example.in/x", "example.in",
                                        "s@example.in", "203.0.113.5/24", "Fortinet, FortiOS")
    assert not errors and watch["domain"] == "example.in"
    assert watch["ip_ranges"] == ["203.0.113.0/24"]
    _, errors = company.build_watch("", "../../etc", "x", "bad", "999.1.1.1", "FortiOS")
    assert len(errors) == 6
