from src.report_generator import export_json


def test_json_report(tmp_path, monkeypatch):
    import src.report_generator as rg
    monkeypatch.setattr(rg, "REPORT_DIR", tmp_path)
    path = export_json({"value": 1}, "test")
    assert path.exists()
