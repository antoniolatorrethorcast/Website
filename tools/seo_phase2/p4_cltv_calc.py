"""2026-12-22: the CLTV glossary page gets an interactive calculator (tools/seo_calcs.py) and says so in its title and description.
Also makes clear that CLTV here is customer lifetime value, not combined loan-to-value (Google mixes both)."""
NEW = {
    "en": ("Customer Lifetime Value (CLTV): Formula + Calculator",
           "Free CLTV calculator: enter margin, retention and discount rate to get customer lifetime value, year by year. Plus the formula and its use in retention.",
           ("Is CLTV the same as combined loan-to-value?", "No. Here CLTV is customer lifetime value, the margin a customer brings over the relationship. In mortgages, CLTV also stands for combined loan-to-value, the ratio of all loans secured by a property to its value.")),
    "es": ("Valor de vida del cliente (CLTV): fórmula y calculadora",
           "Calculadora gratis de CLTV: ingresa margen, retención y tasa de descuento y obtén el valor de vida del cliente, año a año. Con la fórmula y su uso en retención.",
           ("¿El CLTV es lo mismo que el combined loan-to-value?", "No. Aquí CLTV es el valor de vida del cliente, el margen que aporta durante la relación. En hipotecas, CLTV también significa combined loan-to-value, la razón entre todos los créditos garantizados por una propiedad y su valor.")),
    "pt": ("Valor do tempo de vida do cliente (CLTV): calculadora",
           "Calculadora grátis de CLTV: informe margem, retenção e taxa de desconto e obtenha o valor do tempo de vida do cliente, ano a ano. Com a fórmula e o uso na retenção.",
           ("O CLTV é o mesmo que combined loan-to-value?", "Não. Aqui CLTV é o valor do tempo de vida do cliente, a margem que ele traz durante o relacionamento. Em financiamento imobiliário, CLTV também significa combined loan-to-value, a razão entre todos os empréstimos garantidos por um imóvel e o seu valor.")),
}


def apply(GLC, TOPICS):
    for lang, (title, desc, faq) in NEW.items():
        d = GLC.CLTV[lang]
        d["TITLE"], d["DESC"], d["MODIFIED"], d["CALC"] = title, desc, "2026-12-22", "cltv"
        if faq not in d["FAQ"]:
            d["FAQ"].append(faq)
