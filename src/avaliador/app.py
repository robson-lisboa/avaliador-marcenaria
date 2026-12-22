"""Interface desktop inicial usando apenas a biblioteca padrão do Python."""

import os
import sys
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .checks import validate_project
from .io import ProjectFormatError, load_project
from .report import save_html_report


def configure_tcl_environment() -> None:
    """Locate Tcl/Tk data files in common Windows Python installation layouts."""
    base = Path(sys.base_prefix)
    roots = (base / "tcl", base / "lib", base / "Library")
    tcl_candidates = ("tcl8.6", "tcl8.6.14", "tcl8.7")
    tk_candidates = ("tk8.6", "tk8.6.14", "tk8.7")

    for root in roots:
        for folder in tcl_candidates:
            candidate = root / folder
            if (candidate / "init.tcl").is_file():
                os.environ["TCL_LIBRARY"] = str(candidate)
                break
        if "TCL_LIBRARY" in os.environ:
            break

    for root in roots:
        for folder in tk_candidates:
            candidate = root / folder
            if (candidate / "tk.tcl").is_file():
                os.environ["TK_LIBRARY"] = str(candidate)
                break
        if "TK_LIBRARY" in os.environ:
            break


class EvaluatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Avaliador Técnico de Marcenaria")
        self.root.geometry("900x570")
        self.root.minsize(720, 440)
        self.project = None
        self.findings = []

        container = ttk.Frame(root, padding=16)
        container.pack(fill="both", expand=True)

        ttk.Label(
            container,
            text="Avaliador Técnico de Marcenaria",
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w")
        ttk.Label(
            container,
            text="Primeira versão: leitura de projeto JSON e detecção de colisões entre peças.",
        ).pack(anchor="w", pady=(4, 14))

        actions = ttk.Frame(container)
        actions.pack(fill="x", pady=(0, 12))
        ttk.Button(actions, text="Abrir projeto JSON", command=self.open_project).pack(side="left")
        self.report_button = ttk.Button(
            actions, text="Exportar relatório HTML", command=self.export_report, state="disabled"
        )
        self.report_button.pack(side="left", padx=8)

        self.project_label = ttk.Label(container, text="Nenhum projeto carregado.")
        self.project_label.pack(anchor="w", pady=(0, 8))

        columns = ("severity", "code", "title", "parts")
        self.table = ttk.Treeview(container, columns=columns, show="headings")
        self.table.heading("severity", text="Nível")
        self.table.heading("code", text="Código")
        self.table.heading("title", text="Apontamento")
        self.table.heading("parts", text="Peças envolvidas")
        self.table.column("severity", width=90, stretch=False)
        self.table.column("code", width=90, stretch=False)
        self.table.column("title", width=330)
        self.table.column("parts", width=180)
        self.table.pack(fill="both", expand=True)

        self.details = tk.Text(container, height=7, wrap="word", state="disabled")
        self.details.pack(fill="x", pady=(10, 0))
        self.table.bind("<<TreeviewSelect>>", self.show_selected)

        self.status = ttk.Label(container, text="Aguardando arquivo de projeto.", foreground="#555")
        self.status.pack(anchor="w", pady=(10, 0))

    def open_project(self) -> None:
        path = filedialog.askopenfilename(
            title="Selecione o projeto",
            filetypes=[("Projeto JSON", "*.json"), ("Todos os arquivos", "*.*")],
        )
        if not path:
            return
        try:
            self.project = load_project(path)
            self.findings = validate_project(self.project)
        except ProjectFormatError as exc:
            messagebox.showerror("Não foi possível analisar", str(exc))
            return

        for item in self.table.get_children():
            self.table.delete(item)
        for index, finding in enumerate(self.findings):
            self.table.insert(
                "", "end", iid=str(index),
                values=(
                    finding.severity.upper(),
                    finding.code,
                    finding.title,
                    ", ".join(finding.part_ids) or "—",
                ),
            )
        self.project_label.config(
            text=f"Projeto: {self.project.name} | Peças: {len(self.project.parts)}"
        )
        self.report_button.config(state="normal")
        errors = sum(item.severity == "error" for item in self.findings)
        self.status.config(
            text=f"Análise concluída: {errors} erro(s), {len(self.findings)} apontamento(s)."
            if self.findings else "Análise concluída: nenhuma colisão ou inconsistência básica encontrada."
        )
        self.set_details(
            "Selecione um apontamento na tabela para ver a descrição e a recomendação."
            if self.findings else
            "Nenhum apontamento nas verificações disponíveis nesta versão. Isso não significa aprovação completa para fabricação."
        )

    def show_selected(self, _event=None) -> None:
        selected = self.table.selection()
        if not selected:
            return
        finding = self.findings[int(selected[0])]
        self.set_details(
            f"{finding.title}\n\n{finding.description}\n\n"
            f"Recomendação: {finding.recommendation}"
        )

    def set_details(self, text: str) -> None:
        self.details.config(state="normal")
        self.details.delete("1.0", "end")
        self.details.insert("1.0", text)
        self.details.config(state="disabled")

    def export_report(self) -> None:
        if self.project is None:
            return
        path = filedialog.asksaveasfilename(
            title="Salvar relatório",
            defaultextension=".html",
            filetypes=[("Relatório HTML", "*.html")],
            initialfile="relatorio_marcenaria.html",
        )
        if not path:
            return
        try:
            output = save_html_report(self.project, self.findings, path)
        except OSError as exc:
            messagebox.showerror("Erro ao salvar", str(exc))
            return
        messagebox.showinfo(
            "Relatório exportado",
            f"Relatório salvo em:\n{output}\n\nAbra no navegador e use Imprimir > Salvar como PDF.",
        )


def main() -> None:
    configure_tcl_environment()
    root = tk.Tk()
    EvaluatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
