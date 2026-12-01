import json
import http.client
import http.server
import threading
from collections.abc import Iterator
from typing import Any

import pytest

import gradebook


@pytest.fixture
def port(state: dict[str, Any], monkeypatch: pytest.MonkeyPatch) -> Iterator[int]:
    state["students"]["S1"] = {
        "id": "S1",
        "name": "Ayesha",
        "joined": "2026-01-01",
    }
    monkeypatch.setattr(gradebook, "STATE", state)
    server = http.server.HTTPServer(("127.0.0.1", 0), gradebook.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server.server_port
    server.shutdown()
    server.server_close()


def send(port: int, method: str, path: str, body: bytes | None = None) -> tuple[int, bytes]:
    connection = http.client.HTTPConnection("127.0.0.1", port)
    connection.request(method, path, body=body)
    response = connection.getresponse()
    return response.status, response.read()
@pytest.mark.parametrize(
    "path",
    [
        "/students/S1",
        "/students/S1/",
        "/students/S1?format=json",
    ],
)
def test_get_student_paths(port: int, path: str) -> None:
    status, _ = send(port, "GET", path)
    assert status == 200


def test_get_unknown_student_with_trailing_slash(port: int) -> None:
    status, _ = send(port, "GET", "/students/NOPE/")
    assert status == 404
def test_report_lists_students_and_percentages_in_insertion_order(
    port: int, state: dict[str, Any]
) -> None:
    state["students"].clear()

    state["students"]["S2"] = {
        "id": "S2",
        "name": "Bilal",
    }
    state["students"]["S1"] = {
        "id": "S1",
        "name": "Ayesha",
    }

    state["assessments"]["A1"] = {
        "id": "A1",
        "title": "Quiz 1",
        "weight": 10,
        "total": 20,
    }

    state["marks"].append({
        "student": "S2",
        "assessment": "A1",
        "score": 15,
    })

    status, body = send(port, "GET", "/report")

    assert status == 200
    assert json.loads(body) == [
        {"id": "S2", "name": "Bilal", "pct": "7.5"},
        {"id": "S1", "name": "Ayesha", "pct": "0"},
    ]
