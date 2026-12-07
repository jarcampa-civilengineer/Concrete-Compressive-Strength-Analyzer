from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class StrengthTest:
    project: str
    sample_id: str
    mix_id: str
    pour_location: str
    test_age_days: int
    specimen_diameter_in: float
    failure_load_lbf: float
    specified_strength_psi: float
    test_date: str
    testing_lab: str
    calculated_strength_psi: float
    strength_percent: float
    screening_status: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
