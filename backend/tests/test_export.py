from fastapi.testclient import TestClient
import csv
import io
import asyncio


def test_csv_neutralizes_formulas():
    from app.routers.export import _csv_response

    async def read():
        response = _csv_response([["=1+1", " @SUM(A1)", "normal", "\t=1"]], "test.csv")
        return "".join([chunk async for chunk in response.body_iterator])

    row = next(csv.reader(io.StringIO(asyncio.run(read()))))
    assert row == ["'=1+1", "' @SUM(A1)", "normal", "'\t=1"]


def test_export_security_posture_csv_returns_csv():
    from app.main import create_app
    client = TestClient(create_app())
    response = client.get("/api/export/security-posture.csv")
    assert response.status_code == 200
    assert "text/csv" in response.headers["content-type"]
    lines = response.text.splitlines()
    assert lines[0].startswith("severity,rule_type")


def test_export_inventory_csv_returns_csv():
    from app.main import create_app
    client = TestClient(create_app())
    response = client.get("/api/export/inventory.csv")
    assert response.status_code == 200
    assert "text/csv" in response.headers["content-type"]
    lines = response.text.splitlines()
    assert lines[0].startswith("resource_type,name")


def test_inventory_export_filters_vcns():
    from types import SimpleNamespace

    from app.dependencies import get_network_inventory_service
    from app.main import create_app

    class Inventory:
        def list_vcns(self, **kwargs):
            return [SimpleNamespace(id=value, name=value, region="uk-london-1",
                                    compartment_id="compartment", lifecycle_state="AVAILABLE",
                                    cidr_blocks=["10.42.0.0/16"]) for value in ("selected", "other")]

        def list_subnets(self, **kwargs):
            return []

        def list_gateways(self, **kwargs):
            return []

    app = create_app()
    app.dependency_overrides[get_network_inventory_service] = Inventory
    response = TestClient(app).get("/api/export/inventory.csv?vcn_id=selected")
    rows = list(csv.DictReader(io.StringIO(response.text)))
    assert [row["id"] for row in rows] == ["selected"]


def test_export_completeness_csv_returns_csv():
    from app.main import create_app
    client = TestClient(create_app())
    response = client.get("/api/export/completeness.csv?regions=eu-frankfurt-1")
    assert response.status_code == 200
    assert "text/csv" in response.headers["content-type"]
    lines = response.text.splitlines()
    assert lines[0].startswith("region,subscribed,requested,status")
    assert "eu-frankfurt-1" in lines[1]


def test_export_security_posture_csv_accepts_region_filter():
    from app.main import create_app
    client = TestClient(create_app())
    response = client.get("/api/export/security-posture.csv?regions=me-abudhabi-1")
    assert response.status_code == 200
