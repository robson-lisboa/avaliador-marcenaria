"""Verificações geométricas iniciais do MVP."""

from .models import Finding, Part, Project


def find_overlaps(parts: list[Part], tolerance: float = 0.01) -> list[Finding]:
    """Detecta interseção volumétrica entre caixas alinhadas aos eixos.

    A tolerância está em milímetros. Encostar face com face não é considerado
    colisão; é necessário haver sobreposição positiva nos três eixos.
    """
    findings: list[Finding] = []

    for index, first in enumerate(parts):
        ax1, ay1, az1, ax2, ay2, az2 = first.bounds

        for second in parts[index + 1 :]:
            bx1, by1, bz1, bx2, by2, bz2 = second.bounds

            overlap_x = min(ax2, bx2) - max(ax1, bx1)
            overlap_y = min(ay2, by2) - max(ay1, by1)
            overlap_z = min(az2, bz2) - max(az1, bz1)

            if (
                overlap_x > tolerance
                and overlap_y > tolerance
                and overlap_z > tolerance
            ):
                findings.append(
                    Finding(
                        code="GEO001",
                        severity="error",
                        title="Colisão entre peças",
                        description=(
                            f'As peças "{first.name}" e "{second.name}" '
                            "ocupam o mesmo volume."
                        ),
                        part_ids=[first.id, second.id],
                        recommendation=(
                            "Revise as posições e dimensões das peças; "
                            "confirme se a sobreposição é intencional."
                        ),
                    )
                )

    return findings


def validate_project(project: Project) -> list[Finding]:
    """Executa as verificações disponíveis para o projeto."""
    findings: list[Finding] = []
    seen_ids: set[str] = set()

    for part in project.parts:
        if part.id in seen_ids:
            findings.append(
                Finding(
                    code="DATA001",
                    severity="error",
                    title="Identificador de peça duplicado",
                    description=f'O identificador "{part.id}" aparece mais de uma vez.',
                    part_ids=[part.id],
                    recommendation="Atribua um identificador único para cada peça.",
                )
            )
        seen_ids.add(part.id)

    findings.extend(find_overlaps(project.parts))
    return findings
