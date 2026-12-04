import json
import sys
from collections import Counter
from pathlib import Path

RISK_LABELS = {"3": "Alto", "2": "Medio", "1": "Bajo", "0": "Informativo"}
REPORTED_RISKS = ("3", "2", "1")


def load_alerts(report_path: Path) -> list[dict]:
    report = json.loads(report_path.read_text(encoding="utf-8"))
    alerts = []
    for site in report.get("site", []):
        for alert in site.get("alerts", []):
            alerts.append(alert)
    return alerts


def build_summary(alerts: list[dict]) -> str:
    counts = Counter(str(alert.get("riskcode", "0")) for alert in alerts)
    lines = [
        "# Resumen de escaneo OWASP ZAP",
        "",
        "| Severidad | Alertas |",
        "| --- | ---: |",
    ]
    for code in REPORTED_RISKS:
        lines.append(f"| {RISK_LABELS[code]} | {counts.get(code, 0)} |")
    lines += ["", "## Hallazgos", "", "| Severidad | Alerta | Instancias | Solucion |", "| --- | --- | ---: | --- |"]
    ordered = sorted(
        (alert for alert in alerts if str(alert.get("riskcode", "0")) in REPORTED_RISKS),
        key=lambda alert: int(alert.get("riskcode", 0)),
        reverse=True,
    )
    for alert in ordered:
        instances = len(alert.get("instances", []))
        solution = str(alert.get("solution", "")).replace("\n", " ").replace("|", "/").strip()
        lines.append(
            f"| {RISK_LABELS[str(alert.get('riskcode', '0'))]} | {alert.get('alert', '')} | {instances} | {solution} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    if len(sys.argv) != 3:
        print("Uso: summarize_zap_report.py <zap-report.json> <resumen.md>", file=sys.stderr)
        return 2
    report_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    alerts = load_alerts(report_path)
    summary = build_summary(alerts)
    output_path.write_text(summary, encoding="utf-8")
    print(summary)
    blocking = [a for a in alerts if str(a.get("riskcode", "0")) in ("3", "2")]
    return 1 if blocking else 0


if __name__ == "__main__":
    raise SystemExit(main())
