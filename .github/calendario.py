"""Dibuja el calendario de contribuciones del perfil con el diseño de la cabecera.

Uso: python .github/calendario.py USUARIO
Lee el calendario público, el mismo que ve cualquier visitante del perfil. No necesita claves ni librerías.
Escribe assets/actividad-claro.svg y assets/actividad-oscuro.svg.
"""

import re
import sys
import urllib.request
from datetime import date

MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()
FUENTE = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
TEMAS = {
    "claro": dict(fondo="#F6F8FA", borde="#D1D9E0", tinta="#14202E", tenue="#526070", acento="#0B5CAD",
                  niveles=["#E3E8EE", "#A9CBEC", "#67A3DB", "#2C7AC4", "#0B4A8C"]),
    "oscuro": dict(fondo="#0F1722", borde="#2B3645", tinta="#F0F4F8", tenue="#9AA8B8", acento="#6CB6FF",
                   niveles=["#1E2A38", "#1F4E7E", "#2C75B8", "#4A9AE6", "#9CD0FF"]),
}
X0, Y0, PASO, LADO = 84, 124, 20, 16


def leer(html: str) -> tuple[int, list[tuple[date, int]]]:
    """Total de contribuciones y nivel (0 a 4) de cada día, en orden."""
    total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    dias = []
    for celda in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
        dia, nivel = re.search(r'data-date="([\d-]+)"', celda), re.search(r'data-level="([0-4])"', celda)
        if dia and nivel:
            dias.append((date.fromisoformat(dia[1]), int(nivel[1])))
    if not total or len(dias) < 350:  # si GitHub cambia la página, se conserva el dibujo anterior
        raise SystemExit("No se ha podido leer el calendario: puede que GitHub haya cambiado la página.")
    return int(total[1].replace(",", "")), sorted(dias)


def dibujar(total: int, dias: list[tuple[date, int]], t: dict) -> str:
    activos = sum(nivel > 0 for _, nivel in dias)
    resumen = f"{total} {'contribución' if total == 1 else 'contribuciones'} en {activos} {'día' if activos == 1 else 'días'}"
    inicio, semanas = dias[0][0], (dias[-1][0] - dias[0][0]).days // 7
    celdas, meses, anterior, ultima = [], [], None, -99
    for dia, nivel in dias:
        semana, fila = divmod((dia - inicio).days, 7)  # el calendario empieza siempre en domingo
        x = X0 + semana * PASO
        celdas.append(f'<rect x="{x}" y="{Y0 + fila * PASO}" width="{LADO}" height="{LADO}" rx="3" fill="{t["niveles"][nivel]}"/>')
        if fila == 0 and dia.month != anterior:
            anterior = dia.month
            if semana - ultima >= 3 and semana < semanas:
                meses.append(f'<text x="{x}" y="{Y0 - 12}">{MESES[dia.month - 1]}</text>')
                ultima = semana
    ejes = "".join(f'<text x="60" y="{Y0 + f * PASO + 13}" text-anchor="end">{n}</text>' for f, n in ((1, "lun"), (3, "mié"), (5, "vie")))
    leyenda = "".join(f'<rect x="{1002 + i * PASO}" y="280" width="{LADO}" height="{LADO}" rx="3" fill="{c}"/>' for i, c in enumerate(t["niveles"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" role="img" aria-labelledby="t">
<title id="t">Actividad en GitHub: {resumen} durante el último año.</title>
<rect x="1" y="1" width="1198" height="318" rx="14" fill="{t['fondo']}" stroke="{t['borde']}" stroke-width="2"/>
<g font-family="{FUENTE}">
<text x="60" y="62" font-size="28" font-weight="700" fill="{t['tinta']}">Actividad del último año</text>
<text x="1140" y="62" font-size="22" font-weight="600" text-anchor="end" fill="{t['acento']}">{resumen}</text>
<g font-size="15" fill="{t['tenue']}">{"".join(meses)}{ejes}
<text x="992" y="293" text-anchor="end">Menos</text><text x="1106" y="293">Más</text></g>
</g>
{"".join(celdas)}
{leyenda}
</svg>
'''


def main() -> None:
    peticion = urllib.request.Request(f"https://github.com/users/{sys.argv[1]}/contributions", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=30) as r:
        total, dias = leer(r.read().decode())
    for nombre, tema in TEMAS.items():
        with open(f"assets/actividad-{nombre}.svg", "w", encoding="utf-8") as f:
            f.write(dibujar(total, dias, tema))


if __name__ == "__main__":
    main()
