import pytest

from avaliador.io import ProjectFormatError, project_from_dict


def test_loads_valid_project():
    project = project_from_dict({
        "name": "Teste",
        "units": "mm",
        "parts": [{
            "id": "P1",
            "name": "Lateral",
            "origin": {"x": 0, "y": 0, "z": 0},
            "width": 18,
            "depth": 500,
            "height": 700,
        }],
    })
    assert project.name == "Teste"
    assert len(project.parts) == 1
    assert project.parts[0].width == 18


def test_rejects_missing_dimensions():
    with pytest.raises(ProjectFormatError):
        project_from_dict({
            "name": "Teste",
            "parts": [{
                "id": "P1",
                "name": "Lateral",
                "origin": {"x": 0, "y": 0, "z": 0},
                "width": 18,
                "depth": 500,
            }],
        })


def test_rejects_zero_dimension():
    with pytest.raises(ProjectFormatError):
        project_from_dict({
            "name": "Teste",
            "parts": [{
                "id": "P1",
                "name": "Lateral",
                "origin": {"x": 0, "y": 0, "z": 0},
                "width": 0,
                "depth": 500,
                "height": 700,
            }],
        })
