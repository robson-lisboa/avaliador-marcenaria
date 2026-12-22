"""Leitura de projetos no formato JSON do Avaliador de Marcenaria."""

import json
from pathlib import Path
from typing import Any

from .models import Part, Project, Vec3


class ProjectFormatError(ValueError):
    """Erro de estrutura ou conteúdo no arquivo do projeto."""


def _number(data: dict[str, Any], key: str, context: str) -> float:
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ProjectFormatError(f"{context}: '{key}' precisa ser um número.")
    return float(value)


def project_from_dict(data: dict[str, Any]) -> Project:
    if not isinstance(data, dict):
        raise ProjectFormatError("A raiz do arquivo precisa ser um objeto JSON.")

    name = data.get("name")
    raw_parts = data.get("parts")
    if not isinstance(name, str) or not name.strip():
        raise ProjectFormatError("Informe o nome do projeto em 'name'.")
    if not isinstance(raw_parts, list):
        raise ProjectFormatError("'parts' precisa ser uma lista de peças.")

    parts: list[Part] = []
    for index, raw in enumerate(raw_parts, start=1):
        context = f"Peça {index}"
        if not isinstance(raw, dict):
            raise ProjectFormatError(f"{context}: cada peça precisa ser um objeto.")
        part_id = raw.get("id")
        part_name = raw.get("name")
        origin = raw.get("origin")
        if not isinstance(part_id, str) or not part_id.strip():
            raise ProjectFormatError(f"{context}: informe um 'id' não vazio.")
        if not isinstance(part_name, str) or not part_name.strip():
            raise ProjectFormatError(f"{context}: informe um 'name' não vazio.")
        if not isinstance(origin, dict):
            raise ProjectFormatError(f"{context}: 'origin' precisa ter x, y e z.")
        try:
            parts.append(
                Part(
                    id=part_id,
                    name=part_name,
                    origin=Vec3(
                        _number(origin, "x", f"{context}, origem"),
                        _number(origin, "y", f"{context}, origem"),
                        _number(origin, "z", f"{context}, origem"),
                    ),
                    width=_number(raw, "width", context),
                    depth=_number(raw, "depth", context),
                    height=_number(raw, "height", context),
                    material=raw.get("material"),
                )
            )
        except ValueError as exc:
            raise ProjectFormatError(f"{context}: {exc}") from exc

    return Project(name=name.strip(), parts=parts)


def load_project(path: str | Path) -> Project:
    file_path = Path(path)
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ProjectFormatError(
            f"JSON inválido na linha {exc.lineno}, coluna {exc.colno}: {exc.msg}"
        ) from exc
    except OSError as exc:
        raise ProjectFormatError(f"Não foi possível abrir o arquivo: {exc}") from exc
    return project_from_dict(data)
