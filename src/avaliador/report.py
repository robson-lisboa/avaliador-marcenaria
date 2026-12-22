"""Geração de relatório HTML que pode ser impresso ou salvo como PDF."""

from html import escape
from pathlib import Path

from .models import Finding, Project


def build_html_report(project: Project, findings: list[Finding]) -> str:
    counts = {
        "error": sum(item.severity == "error" for item in findings),
        "warning": sum(item.severity == "warning" for item in findings),
        "info": sum(item.severity == "info" for item in findings),
    }
    rows = []
    for item in findings:
        parts = ", ".join(item.part_ids) if item.part_ids else "—"
        rows.append(
            "<tr>"
            f"<td>{escape(item.severity.upper())}</td>"
            f"<td>{escape(item.code)}</td>"
            f"<td>{escape(item.title)}</td>"
            f"<td>{escape(item.description)}</td>"
            f"<td>{escape(parts)}</td>"
            f"<td>{escape(item.recommendation)}</td>"
            "</tr>"
        )
    if not rows:
        rows.append('<tr><td colspan="6">Nenhum problema foi encontrado nas verificações disponíveis.</td></tr>')

    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Relatório técnico - {escape(project.name)}</title>
<style>
body{{font:14px Arial,sans-serif;color:#202124;margin:32px}}
h1{{margin-bottom:6px}} .muted{{color:#5f6368}}
.summary{{display:flex;gap:12px;margin:22px 0;flex-wrap:wrap}}
.summary div{{border:1px solid #ccc;border-radius:8px;padding:12px 18px}}
table{{width:100%;border-collapse:collapse;margin-top:18px}}
th,td{{border:1px solid #ccc;padding:9px;text-align:left;vertical-align:top}}
th{{background:#f1f3f4}} .note{{margin-top:24px;color:#555;font-size:12px}}
@media print{{body{{margin:14mm}}}}
</style>
</head>
<body>
<h1>Relatório de análise técnica</h1>
<div class="muted">Projeto: {escape(project.name)} | Unidades: milímetros</div>
<div class="summary">
<div><strong>{len(project.parts)}</strong><br>peças analisadas</div>
<div><strong>{counts["error"]}</strong><br>erros</div>
<div><strong>{counts["warning"]}</strong><br>alertas</div>
<div><strong>{counts["info"]}</strong><br>observações</div>
</div>
<h2>Apontamentos</h2>
<table>
<thead><tr><th>Nível</th><th>Código</th><th>Verificação</th><th>Descrição</th><th>Peças</th><th>Recomendação</th></tr></thead>
<tbody>{''.join(rows)}</tbody>
</table>
<p class="note">Este relatório cobre somente as verificações implementadas nesta versão. A ausência de apontamentos não comprova que o projeto esteja totalmente correto ou pronto para fabricação.</p>
</body></html>"""


def save_html_report(project: Project, findings: list[Finding], path: str | Path) -> Path:
    output = Path(path)
    output.write_text(build_html_report(project, findings), encoding="utf-8")
    return output
