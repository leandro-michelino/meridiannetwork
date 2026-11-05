from app.config import Settings


def test_scope_environment_accepts_csv(monkeypatch):
    monkeypatch.setenv("MERIDIAN_ACTIVE_REGIONS", "uk-london-1, eu-madrid-1")
    monkeypatch.setenv("MERIDIAN_COMPARTMENT_IDS", "compartment-a,compartment-b")
    settings = Settings(_env_file=None)
    assert settings.active_regions == ["uk-london-1", "eu-madrid-1"]
    assert settings.compartment_ids == ["compartment-a", "compartment-b"]


def test_scope_environment_still_accepts_json(monkeypatch):
    monkeypatch.setenv("MERIDIAN_ACTIVE_REGIONS", '["uk-london-1"]')
    assert Settings(_env_file=None).active_regions == ["uk-london-1"]
