import json
from pathlib import Path
import subprocess
import sys


def test_inventory_carries_terraform_scope():
    root = Path(__file__).resolve().parents[2]
    values = {
        "instance_public_ip": "203.0.113.20",
        "region": "uk-london-1",
        "tenancy_ocid": "test-tenancy",
        "workload_compartment_ocid": "test-compartment",
    }
    result = subprocess.run(
        [sys.executable, str(root / "scripts/render_inventory.py")],
        input=json.dumps({key: {"value": value} for key, value in values.items()}),
        capture_output=True, text=True, check=True,
    )
    assert 'meridian_home_region="uk-london-1"' in result.stdout
    assert 'meridian_active_regions="uk-london-1"' in result.stdout
    assert 'meridian_tenancy_ocid="test-tenancy"' in result.stdout
    assert 'meridian_compartment_ids="test-compartment"' in result.stdout
