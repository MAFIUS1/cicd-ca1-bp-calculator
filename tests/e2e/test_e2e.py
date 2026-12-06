import os
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.environ.get("BASE_URL", "http://localhost:5000")


def test_home_page_title(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title("BP Category Calculator")


def test_home_page_has_form(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("#systolic")).to_be_visible()
    expect(page.locator("#diastolic")).to_be_visible()
    expect(page.locator("button[type=submit]")).to_be_visible()


def test_default_values_prefilled(page: Page):
    page.goto(BASE_URL)
    assert page.input_value("#systolic") == "120"
    assert page.input_value("#diastolic") == "80"


def test_low_blood_pressure_result(page: Page):
    page.goto(BASE_URL)
    page.fill("#systolic", "80")
    page.fill("#diastolic", "50")
    page.click("button[type=submit]")
    expect(page.locator("body")).to_contain_text("Low Blood Pressure")


def test_ideal_blood_pressure_result(page: Page):
    page.goto(BASE_URL)
    page.fill("#systolic", "110")
    page.fill("#diastolic", "70")
    page.click("button[type=submit]")
    expect(page.locator("body")).to_contain_text("Ideal Blood Pressure")


def test_pre_high_blood_pressure_result(page: Page):
    page.goto(BASE_URL)
    page.fill("#systolic", "130")
    page.fill("#diastolic", "85")
    page.click("button[type=submit]")
    expect(page.locator("body")).to_contain_text("Pre-High Blood Pressure")


def test_high_blood_pressure_result(page: Page):
    page.goto(BASE_URL)
    page.fill("#systolic", "150")
    page.fill("#diastolic", "95")
    page.click("button[type=submit]")
    expect(page.locator("body")).to_contain_text("High Blood Pressure")


def test_pulse_pressure_displayed(page: Page):
    page.goto(BASE_URL)
    page.fill("#systolic", "120")
    page.fill("#diastolic", "80")
    page.click("button[type=submit]")
    expect(page.locator("#pulse-pressure")).to_contain_text("40 mmHg")
    expect(page.locator("#pulse-pressure")).to_contain_text("Normal")


def test_validation_systolic_equal_diastolic(page: Page):
    page.goto(BASE_URL)
    page.fill("#systolic", "80")
    page.fill("#diastolic", "80")
    page.click("button[type=submit]")
    expect(page.locator(".alert-danger")).to_contain_text("Systolic must be greater than Diastolic")


def test_result_section_not_shown_on_error(page: Page):
    page.goto(BASE_URL)
    page.fill("#systolic", "80")
    page.fill("#diastolic", "80")
    page.click("button[type=submit]")
    expect(page.locator("#result-section")).not_to_be_visible()
