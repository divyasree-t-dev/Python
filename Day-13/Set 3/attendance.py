
from dataclasses import dataclass


@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    learner_name: str
    date: str
    status: str

    def __post_init__(self):
        if self.status not in ("P", "A"):
            raise ValueError("Status must be P or A")

        if len(self.date) != 10:
            raise ValueError("Invalid date format")

    def __str__(self):
        return (
            f"{self.learner_id} | "
            f"{self.learner_name} | "
            f"{self.date} | {self.status}"
        )
