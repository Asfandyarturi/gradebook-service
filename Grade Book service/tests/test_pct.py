import pytest

import gradebook


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        pytest.param({}, "0", id="no-marks"),
        pytest.param({"A1": 15}, "7.5", id="quiz-15-of-20"),
        pytest.param({"A1": 20}, "10.0", id="quiz-full-marks"),
        pytest.param({"A1": 0}, "0.0", id="quiz-zero-score"),
        pytest.param({"A1": 15, "A2": 40}, "31.5", id="two-assessments"),
    ],
)
def test_percentage_for_scores(state, scores, expected):
    for assessment, score in scores.items():
        state["marks"].append({
            "student": "2430-0129",
            "assessment": assessment,
            "score": score,
        })

    result = gradebook.pct(state, "2430-0129")

    assert result == expected


def test_mark_for_unknown_assessment_is_ignored(state):
    state["marks"].append({
        "student": "2430-0129",
        "assessment": "GHOST",
        "score": 15,
    })

    result = gradebook.pct(state, "2430-0129")

    assert result == "0"


def test_percentage_uses_supplied_state(state):
    state["marks"].append({
        "student": "2430-0129",
        "assessment": "A1",
        "score": 15,
    })

    result = gradebook.pct(state, "2430-0129")

    assert result == "7.5"
def test_percentage_uses_independent_states(state):
    first_state = state

    second_state = {
        "students": {
            "2430-0129": {
                "id": "2430-0129",
                "name": "Asfandyar Ali Turi",
            }
        },
        "assessments": {
            "A1": {
                "id": "A1",
                "title": "Quiz 1",
                "weight": 10,
                "total": 20,
            }
        },
        "marks": [],
    }

    first_state["marks"].append({
        "student": "2430-0129",
        "assessment": "A1",
        "score": 15,
    })

    second_state["marks"].append({
        "student": "2430-0129",
        "assessment": "A1",
        "score": 20,
    })

    assert gradebook.pct(first_state, "2430-0129") == "7.5"
    assert gradebook.pct(second_state, "2430-0129") == "10.0"
    assert gradebook.pct(first_state, "2430-0129") == "7.5"