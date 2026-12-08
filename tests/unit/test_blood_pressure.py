import pytest
from blood_pressure import BloodPressure, BPCategory


class TestCategoryLow:
    def test_low_systolic_and_diastolic(self):
        bp = BloodPressure(systolic=80, diastolic=50)
        assert bp.category == BPCategory.LOW

    def test_low_systolic_boundary(self):
        bp = BloodPressure(systolic=89, diastolic=65)
        assert bp.category == BPCategory.LOW

    def test_low_diastolic_boundary(self):
        bp = BloodPressure(systolic=100, diastolic=59)
        assert bp.category == BPCategory.LOW

    def test_minimum_values(self):
        bp = BloodPressure(systolic=71, diastolic=40)
        assert bp.category == BPCategory.LOW


class TestCategoryIdeal:
    def test_typical_ideal(self):
        bp = BloodPressure(systolic=110, diastolic=70)
        assert bp.category == BPCategory.IDEAL

    def test_ideal_lower_boundary(self):
        bp = BloodPressure(systolic=90, diastolic=60)
        assert bp.category == BPCategory.IDEAL

    def test_ideal_upper_boundary(self):
        bp = BloodPressure(systolic=119, diastolic=79)
        assert bp.category == BPCategory.IDEAL


class TestCategoryPreHigh:
    def test_elevated_systolic(self):
        bp = BloodPressure(systolic=130, diastolic=70)
        assert bp.category == BPCategory.PRE_HIGH

    def test_elevated_diastolic(self):
        bp = BloodPressure(systolic=110, diastolic=85)
        assert bp.category == BPCategory.PRE_HIGH

    def test_prehigh_systolic_lower_boundary(self):
        bp = BloodPressure(systolic=120, diastolic=70)
        assert bp.category == BPCategory.PRE_HIGH

    def test_prehigh_diastolic_lower_boundary(self):
        bp = BloodPressure(systolic=100, diastolic=80)
        assert bp.category == BPCategory.PRE_HIGH

    def test_prehigh_upper_boundary(self):
        bp = BloodPressure(systolic=139, diastolic=89)
        assert bp.category == BPCategory.PRE_HIGH


class TestCategoryHigh:
    def test_high_systolic(self):
        bp = BloodPressure(systolic=150, diastolic=85)
        assert bp.category == BPCategory.HIGH

    def test_high_diastolic(self):
        bp = BloodPressure(systolic=130, diastolic=95)
        assert bp.category == BPCategory.HIGH

    def test_high_both(self):
        bp = BloodPressure(systolic=160, diastolic=100)
        assert bp.category == BPCategory.HIGH

    def test_high_systolic_lower_boundary(self):
        bp = BloodPressure(systolic=140, diastolic=70)
        assert bp.category == BPCategory.HIGH

    def test_high_diastolic_lower_boundary(self):
        bp = BloodPressure(systolic=100, diastolic=90)
        assert bp.category == BPCategory.HIGH

    def test_maximum_values(self):
        bp = BloodPressure(systolic=190, diastolic=100)
        assert bp.category == BPCategory.HIGH


class TestPulsePressure:
    def test_pulse_pressure_calculation(self):
        bp = BloodPressure(systolic=120, diastolic=80)
        assert bp.pulse_pressure == 40

    def test_pulse_pressure_low_status(self):
        bp = BloodPressure(systolic=100, diastolic=70)
        assert bp.pulse_pressure == 30
        assert bp.pulse_pressure_status == "Low"

    def test_pulse_pressure_normal_status(self):
        bp = BloodPressure(systolic=120, diastolic=80)
        assert bp.pulse_pressure == 40
        assert bp.pulse_pressure_status == "Normal"

    def test_pulse_pressure_high_status(self):
        bp = BloodPressure(systolic=160, diastolic=90)
        assert bp.pulse_pressure == 70
        assert bp.pulse_pressure_status == "High"

    def test_pulse_pressure_boundary_39(self):
        bp = BloodPressure(systolic=120, diastolic=81)
        assert bp.pulse_pressure == 39
        assert bp.pulse_pressure_status == "Low"

    def test_pulse_pressure_boundary_60(self):
        bp = BloodPressure(systolic=150, diastolic=90)
        assert bp.pulse_pressure == 60
        assert bp.pulse_pressure_status == "Normal"

    def test_pulse_pressure_boundary_61(self):
        bp = BloodPressure(systolic=151, diastolic=90)
        assert bp.pulse_pressure == 61
        assert bp.pulse_pressure_status == "High"


class TestMeanArterialPressure:
    def test_map_typical(self):
        bp = BloodPressure(systolic=120, diastolic=80)
        assert bp.mean_arterial_pressure == 93

    def test_map_normal_status(self):
        bp = BloodPressure(systolic=120, diastolic=80)
        assert bp.map_status == "Normal"

    def test_map_low_status(self):
        bp = BloodPressure(systolic=80, diastolic=50)
        assert bp.map_status == "Low"

    def test_map_high_status(self):
        bp = BloodPressure(systolic=160, diastolic=100)
        assert bp.map_status == "High"

    def test_map_boundary_low(self):
        bp = BloodPressure(systolic=90, diastolic=60)
        assert bp.mean_arterial_pressure == 70
        assert bp.map_status == "Normal"

    def test_map_boundary_high(self):
        bp = BloodPressure(systolic=140, diastolic=90)
        assert bp.mean_arterial_pressure == 107
        assert bp.map_status == "High"


class TestBPCategoryEnumValues:
    def test_low_value(self):
        assert BPCategory.LOW.value == "Low Blood Pressure"

    def test_ideal_value(self):
        assert BPCategory.IDEAL.value == "Ideal Blood Pressure"

    def test_prehigh_value(self):
        assert BPCategory.PRE_HIGH.value == "Pre-High Blood Pressure"

    def test_high_value(self):
        assert BPCategory.HIGH.value == "High Blood Pressure"
