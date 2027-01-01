from tools.api_inventory import build_api_inventory


def test_api_inventory_contains_primary_namespaces():
    inventory = build_api_inventory()

    assert "analysis" in inventory
    assert "aerospace" in inventory
    assert "maintenance" in inventory
    assert "numerics" in inventory
    assert "reliability" in inventory


def test_api_inventory_contains_public_signatures():
    inventory = build_api_inventory()

    assert "operating_hours" in inventory["analysis"]["mtbf_hours"]
    assert "failures" in inventory["analysis"]["mtbf_hours"]
    assert "component_reliabilities" in inventory["reliability"][
        "series_system_reliability"
    ]
