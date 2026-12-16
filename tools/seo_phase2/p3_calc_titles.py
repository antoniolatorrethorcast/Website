"""2026-12-16: bad rate and KS pages get an interactive calculator (tools/seo_calcs.py); say so in the title and description shown on Google."""
NEW = {
    "BADRATE": {
        "en": ("Bad Rate in Credit Risk: Formula + Free Calculator",
               "Free bad rate calculator by score band, plus the bad rate formula, approval rate and bad rate at each cutoff, and bad rate vs default and delinquency."),
        "es": ("Tasa de malos (bad rate): fórmula y calculadora gratis",
               "Calculadora gratis de la tasa de malos por tramo de score, con la fórmula, la aprobación y la tasa de malos en cada punto de corte, y ejemplos."),
        "pt": ("Taxa de maus (bad rate): fórmula e calculadora grátis",
               "Calculadora grátis da taxa de maus por faixa de score, com a fórmula, a aprovação e a taxa de maus em cada ponto de corte, e exemplos."),
    },
    "KS": {
        "en": ("KS Statistic in Credit Scoring: Formula + Calculator",
               "Free KS calculator: enter goods and bads by decile and get the KS, Gini and AUC. Plus the KS formula, a worked example and what a good KS is."),
        "es": ("Estadístico KS en scoring: fórmula y calculadora",
               "Calculadora gratis de KS: ingresa buenos y malos por decil y obtén el KS, el Gini y el AUC. Con la fórmula, un ejemplo resuelto y qué KS es bueno."),
        "pt": ("Estatística KS em credit scoring: fórmula e calculadora",
               "Calculadora grátis de KS: informe bons e maus por decil e obtenha o KS, o Gini e a AUC. Com a fórmula, um exemplo resolvido e que KS é bom."),
    },
}


def apply(GLC, TOPICS):
    for key, langs in NEW.items():
        for lang, (title, desc) in langs.items():
            d = getattr(GLC, key)[lang]
            d["TITLE"], d["DESC"], d["MODIFIED"] = title, desc, "2026-12-16"
            d["CALC"] = key.lower()
