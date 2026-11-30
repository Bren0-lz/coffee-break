#!/usr/bin/env python3
"""Orquestrador principal: analisa a pesquisa empírica e gera todos os 9 documentos da Avaliação A2."""

from analisar_pesquisa import analyze_survey, main as print_survey_report
from common import OUTPUT_DIR
from gerar_01_pmc import generate_pmc_docx, generate_pmc_html
from gerar_02_tap import generate_tap_docx
from gerar_03_atas import generate_atas_docx
from gerar_04_eap_cronograma import generate_eap_docx, generate_gantt_xlsx
from gerar_05_apresentacao import generate_pptx
from gerar_06_design_thinking import generate_dt_docx, generate_dt_html


def main() -> None:
    stats = analyze_survey()
    assert stats["n"] == 14, f"Esperado n = 14 respostas no CSV, encontrado {stats['n']}"
    print_survey_report()
    print()

    outputs = [
        generate_pmc_docx(OUTPUT_DIR),
        generate_pmc_html(OUTPUT_DIR),
        generate_tap_docx(OUTPUT_DIR),
        generate_atas_docx(OUTPUT_DIR),
        generate_eap_docx(OUTPUT_DIR),
        generate_gantt_xlsx(OUTPUT_DIR),
        generate_pptx(OUTPUT_DIR),
        generate_dt_docx(OUTPUT_DIR),
        generate_dt_html(OUTPUT_DIR),
    ]

    print(f"=== {len(outputs)} entregáveis gerados em {OUTPUT_DIR} ===")
    for path in outputs:
        size_kb = path.stat().st_size / 1024.0
        print(f"  [OK] {path.name} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
