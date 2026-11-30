#!/usr/bin/env python3
"""Análise estatística e qualitativa da base empírica RespostasPesquisa.csv (n = 14)."""

import csv
from collections import Counter
from pathlib import Path
from common import CSV_PATH


def analyze_survey(csv_path: Path = CSV_PATH) -> dict:
    """Lê RespostasPesquisa.csv e calcula os indicadores estatísticos usados nos entregáveis A2."""
    with open(csv_path, encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = [r for r in reader if any(cell.strip() for cell in r)]

    n = len(rows)
    daily_hours = Counter(r[1].strip() for r in rows)
    unconscious_picks = Counter(r[2].strip() for r in rows)
    wake_action = Counter(r[3].strip() for r in rows)

    apps_counter = Counter()
    for r in rows:
        raw_apps = r[4]
        for cat in ("Redes sociais", "Vídeos curtos", "Mensagens", "Streaming", "Jogos", "Notícias"):
            if cat.lower() in raw_apps.lower():
                apps_counter[cat] += 1

    study_freq = [int(r[5]) for r in rows]
    notif_impact = [int(r[6]) for r in rows]
    refocus_time = Counter(r[7].strip() for r in rows)
    social_meals = Counter(r[8].strip() for r in rows)

    methods_counter = Counter()
    for r in rows:
        raw_m = r[9]
        for m in ("Modo não perturbe", "Deixar o celular longe", "Desativar notificações", "Limite de tempo nos apps"):
            if m.lower() in raw_m.lower():
                methods_counter[m] += 1

    prod_harm = [int(r[10]) for r in rows]

    pct = lambda count: round(100.0 * count / n, 1)

    over_2h = sum(v for k, v in daily_hours.items() if k in ("2h a 4h", "4h a 6h", "Mais de 6h"))
    over_4h = sum(v for k, v in daily_hours.items() if k in ("4h a 6h", "Mais de 6h"))
    picks_11_plus = sum(v for k, v in unconscious_picks.items() if k != "Até 10 vezes")
    wake_phone = sum(v for k, v in wake_action.items() if k != "Levanto da cama")
    study_3_to_5 = sum(1 for x in study_freq if x >= 3)
    refocus_1m_plus = sum(v for k, v in refocus_time.items() if k != "Menos de 1 minuto")
    prod_3_to_5 = sum(1 for x in prod_harm if x >= 3)

    return {
        "n": n,
        "header": header,
        "daily_hours": dict(daily_hours),
        "pct_2h_or_more": pct(over_2h),
        "pct_4h_or_more": pct(over_4h),
        "unconscious_picks": dict(unconscious_picks),
        "pct_picks_11_plus": pct(picks_11_plus),
        "pct_wake_check": pct(wake_phone),
        "apps": dict(apps_counter),
        "pct_redes_sociais": pct(apps_counter["Redes sociais"]),
        "pct_videos_curtos": pct(apps_counter["Vídeos curtos"]),
        "pct_mensagens": pct(apps_counter["Mensagens"]),
        "pct_study_3_to_5": pct(study_3_to_5),
        "avg_study_freq": round(sum(study_freq) / n, 2),
        "pct_notif_4_to_5": pct(sum(1 for x in notif_impact if x >= 4)),
        "refocus_time": dict(refocus_time),
        "pct_refocus_1m_plus": pct(refocus_1m_plus),
        "pct_meals_sometimes_or_freq": pct(
            social_meals.get("Frequentemente", 0) + social_meals.get("Às vezes", 0)
        ),
        "methods": dict(methods_counter),
        "pct_dnd": pct(methods_counter["Modo não perturbe"]),
        "pct_keep_away": pct(methods_counter["Deixar o celular longe"]),
        "pct_disable_notif": pct(methods_counter["Desativar notificações"]),
        "pct_prod_harm_3_to_5": pct(prod_3_to_5),
        "avg_prod_harm": round(sum(prod_harm) / n, 2),
    }


def main() -> None:
    stats = analyze_survey()
    print(f"=== Consolidação Empírica: RespostasPesquisa.csv (n = {stats['n']}) ===")
    print(f"- Uso diário >= 2h: {stats['pct_2h_or_more']}% (>= 4h: {stats['pct_4h_or_more']}%)")
    print(f"- Acionamentos sem motivo (11 a >60x/dia): {stats['pct_picks_11_plus']}%")
    print(f"- Checagem imediata ao acordar: {stats['pct_wake_check']}%")
    print(
        f"- Principais distratores: Redes Sociais ({stats['pct_redes_sociais']}%), "
        f"Vídeos Curtos ({stats['pct_videos_curtos']}%), Mensagens ({stats['pct_mensagens']}%)"
    )
    print(f"- Uso em aulas/estudos (níveis 3-5): {stats['pct_study_3_to_5']}% (média {stats['avg_study_freq']})")
    print(f"- Tempo de retomada >= 1 min: {stats['pct_refocus_1m_plus']}%")
    print(f"- Percepção de prejuízo na produtividade (níveis 3-5): {stats['pct_prod_harm_3_to_5']}% (média {stats['avg_prod_harm']})")
    print(
        f"- Medidas já tentadas: Não Perturbe ({stats['pct_dnd']}%), "
        f"Deixar longe ({stats['pct_keep_away']}%), Desativar notificações ({stats['pct_disable_notif']}%)"
    )


if __name__ == "__main__":
    main()
