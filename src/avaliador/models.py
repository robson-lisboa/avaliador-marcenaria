"""Modelos de dados independentes de qualquer software CAD."""

from dataclasses import dataclass, field
from typing import Literal


Severity = Literal["info", "warning", "error"]


@dataclass(frozen=True)
class Vec3:
    """Coordenada 3D em milímetros."""

    x: float
    y: float
    z: float


@dataclass(frozen=True)
class Part:
    """Peça retangular alinhada aos eixos, representada por uma caixa 3D."""

    id: str
    name: str
    origin: Vec3
    width: float
    depth: float
    height: float
    material: str | None = None

    def __post_init__(self) -> None:
        for field_name in ("width", "depth", "height"):
            value = getattr(self, field_name)
            if value <= 0:
                raise ValueError(f"{field_name} deve ser maior que zero.")

    @property
    def bounds(self) -> tuple[float, float, float, float, float, float]:
        """Retorna xmin, ymin, zmin, xmax, ymax, zmax em milímetros."""
        return (
            self.origin.x,
            self.origin.y,
            self.origin.z,
            self.origin.x + self.width,
            self.origin.y + self.depth,
            self.origin.z + self.height,
        )


@dataclass
class Finding:
    """Problema ou observação encontrado durante a análise."""

    code: str
    severity: Severity
    title: str
    description: str
    part_ids: list[str] = field(default_factory=list)
    recommendation: str = ""


@dataclass
class Project:
    """Projeto simplificado composto por peças."""

    name: str
    parts: list[Part] = field(default_factory=list)
