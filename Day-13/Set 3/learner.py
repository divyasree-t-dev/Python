
class Learner:
    def __init__(self, learner_id, name):
        self.learner_id = learner_id
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented
        return self.learner_id == other.learner_id

    def __hash__(self):
        return hash(self.learner_id)

    def __str__(self):
        return f"{self.learner_id} - {self.name}"

    def __repr__(self):
        return (
            f"Learner(learner_id={self.learner_id!r}, "
            f"name={self.name!r})"
        )

    @staticmethod
    def is_valid_id(learner_id):
        return (
            isinstance(learner_id, str)
            and learner_id.startswith("L")
            and learner_id[1:].isdigit()
            and len(learner_id) == 4
        )

    @classmethod
    def from_dict(cls, data):
        learner_id = data["learner_id"]
        name = data["name"]

        if not cls.is_valid_id(learner_id):
            raise ValueError("Invalid learner ID")

        return cls(learner_id, name)


class Course:
    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name

    def __eq__(self, other):
        if not isinstance(other, Course):
            return NotImplemented
        return self.course_id == other.course_id

    def __hash__(self):
        return hash(self.course_id)

    def __str__(self):
        return f"{self.course_id} - {self.course_name}"

    def __repr__(self):
        return (
            f"Course(course_id={self.course_id!r}, "
            f"course_name={self.course_name!r})"
        )
