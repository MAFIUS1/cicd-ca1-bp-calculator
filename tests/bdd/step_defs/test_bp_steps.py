import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from blood_pressure import BloodPressure

scenarios("../features/blood_pressure.feature")


@pytest.fixture
def bp_data():
    return {}


@given(parsers.parse("I have a systolic reading of {systolic:d}"), target_fixture="bp_data")
def systolic_reading(systolic):
    return {"systolic": systolic}


@given(parsers.parse("I have a diastolic reading of {diastolic:d}"))
def diastolic_reading(bp_data, diastolic):
    bp_data["diastolic"] = diastolic


@when("I calculate the blood pressure category")
def calculate_bp(bp_data):
    bp = BloodPressure(systolic=bp_data["systolic"], diastolic=bp_data["diastolic"])
    bp_data["result"] = bp


@then(parsers.parse('the category should be "{category}"'))
def check_category(bp_data, category):
    assert bp_data["result"].category.value == category


@then(parsers.parse("the pulse pressure should be {expected:d}"))
def check_pulse_pressure(bp_data, expected):
    assert bp_data["result"].pulse_pressure == expected


@then(parsers.parse('the pulse pressure status should be "{status}"'))
def check_pulse_pressure_status(bp_data, status):
    assert bp_data["result"].pulse_pressure_status == status
