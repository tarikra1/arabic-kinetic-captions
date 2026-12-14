from arabic_kinetic_captions.v2_extensions import validate_kinetic_plan


def test_validate_kinetic_plan():
    valid = {"scenes": [{"style": "arc", "text": "الذكاء", "start": 0.0, "end": 1.2}, {"style": "neon", "text": "الاصطناعي", "start": 1.2, "end": 2.5}]}
    assert validate_kinetic_plan(valid) == []

    invalid = {"scenes": [{"style": "unknown", "start": 2.0, "end": 1.0}]}
    errs = validate_kinetic_plan(invalid)
    assert len(errs) == 2
