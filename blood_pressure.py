from enum import Enum
from dataclasses import dataclass


class BPCategory(Enum):
    LOW = "Low Blood Pressure"
    IDEAL = "Ideal Blood Pressure"
    PRE_HIGH = "Pre-High Blood Pressure"
    HIGH = "High Blood Pressure"


@dataclass
class BloodPressure:
    SYSTOLIC_MIN = 70
    SYSTOLIC_MAX = 190
    DIASTOLIC_MIN = 40
    DIASTOLIC_MAX = 100

    systolic: int
    diastolic: int

    @property
    def category(self) -> BPCategory:
        if self.systolic >= 140 or self.diastolic >= 90:
            return BPCategory.HIGH
        if self.systolic >= 120 or self.diastolic >= 80:
            return BPCategory.PRE_HIGH
        if self.systolic < 90 or self.diastolic < 60:
            return BPCategory.LOW
        return BPCategory.IDEAL

    @property
    def pulse_pressure(self) -> int:
        return self.systolic - self.diastolic

    @property
    def pulse_pressure_status(self) -> str:
        pp = self.pulse_pressure
        if pp < 40:
            return "Low"
        if pp <= 60:
            return "Normal"
        return "High"

    @property
    def mean_arterial_pressure(self) -> int:
        return round((self.systolic + 2 * self.diastolic) / 3)

    @property
    def map_status(self) -> str:
        map_val = self.mean_arterial_pressure
        if map_val < 70:
            return "Low"
        if map_val <= 100:
            return "Normal"
        return "High"
