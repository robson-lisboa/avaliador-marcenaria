from avaliador.checks import find_overlaps, validate_project
from avaliador.models import Part, Project, Vec3


def part(part_id: str, name: str, x: float) -> Part:
    return Part(
        id=part_id,
        name=name,
        origin=Vec3(x, 0, 0),
        width=100,
        depth=18,
        height=700,
    )


def test_detects_overlapping_parts():
    findings = find_overlaps([part("P1", "Lateral esquerda", 0), part("P2", "Prateleira", 50)])
    assert len(findings) == 1
    assert findings[0].code == "GEO001"
    assert findings[0].severity == "error"


def test_face_contact_is_not_collision():
    findings = find_overlaps([part("P1", "Lateral", 0), part("P2", "Divisoria", 100)])
    assert findings == []


def test_non_overlapping_parts():
    findings = find_overlaps([part("P1", "Lateral", 0), part("P2", "Prateleira", 150)])
    assert findings == []


def test_project_validation():
    project = Project(
        name="Armário de teste",
        parts=[part("P1", "Lateral", 0), part("P1", "Prateleira", 200)],
    )
    findings = validate_project(project)
    assert any(item.code == "DATA001" for item in findings)
