#!/usr/bin/env python3
"""Unit checks: switch count must equal Aruba stack member count."""

from aruba_scan import parse_stack_member_count, stack_switch_total


def test_explicit_members_in_stack():
    outputs = {"show system": "Members in Stack : 3\nHostname : BONDM-AS01\n"}
    assert parse_stack_member_count(outputs) == 3


def test_aos_s_stack_table():
    outputs = {
        "show stack": """
Member ID  MAC Address         Model          Priority  Status
1          aabbccddeeff        JL075A         255       Commander
2          aabbccddee00        JL075A         128       Member
3          aabbccddee01        JL075A         128       Member
"""
    }
    assert parse_stack_member_count(outputs) == 3


def test_vsf_table():
    outputs = {
        "show vsf": """
Member  Role       Status
1       primary    ready
2       secondary  ready
"""
    }
    assert parse_stack_member_count(outputs) == 2


def test_standalone_defaults_to_one():
    outputs = {"show system": "Hostname : BONDM-AS01\nSystem Description : Aruba 2930F\n"}
    assert parse_stack_member_count(outputs) == 1


def test_site_total_sums_stack_members():
    entries = [
        {"reachable": True, "stack_members": 3, "switch_count": 3},
        {"reachable": True, "stack_members": 2, "switch_count": 2},
    ]
    assert stack_switch_total(entries) == 5


if __name__ == "__main__":
    test_explicit_members_in_stack()
    test_aos_s_stack_table()
    test_vsf_table()
    test_standalone_defaults_to_one()
    test_site_total_sums_stack_members()
    print("all stack count tests passed")
