"""Interactive calculators for glossary pages (2026-12-16): bad rate by score band and KS / Gini / AUC by band.
Rendered by tools/build_compare_faq.py into bad-rate / KS pages (EN/ES/PT). Everything runs in the browser; nothing is sent."""
import html
import json

_E = html.escape
_LOC = {"en": "en-US", "es": "es-CL", "pt": "pt-BR"}
_BOX = 'border:1px solid var(--border-dark);border-radius:14px;padding:20px;margin:8px 0 40px;background:rgba(255,255,255,0.02)'
_INP = ('background:var(--bg-card);color:var(--text-white);border:1px solid var(--border-dark);border-radius:8px;'
        'padding:8px 10px;font-size:15px;width:100%;min-width:80px')

# ---------------------------------------------------------------- bad rate
BADRATE = {
    "en": dict(h="Bad rate calculator", band="Band",
               intro="Enter the accounts and the bads of each score band, from the safest band to the riskiest. The calculator gives the bad rate of each band and, "
                     "for a cutoff at the bottom of each band, the approval rate and the bad rate of the approved book. It starts with the example above; "
                     "blank rows are ignored. Everything is computed in your browser; nothing is sent.",
               cols=["Band (safest first)", "Accounts", "Bads", "Bad rate", "Approval rate if cutoff here", "Bad rate of approved"],
               total="Total", note="Bad rate = bads ÷ accounts. Approval rate and bad rate of approved assume you approve every band down to that row."),
    "es": dict(h="Calculadora de la tasa de malos", band="Tramo",
               intro="Ingresa las cuentas y los malos de cada tramo de score, del más seguro al más riesgoso. La calculadora da la tasa de malos de cada tramo y, "
                     "con el punto de corte al final de cada tramo, la tasa de aprobación y la tasa de malos de la cartera aprobada. Parte con el ejemplo anterior; "
                     "las filas vacías no se cuentan. Todo se calcula en tu navegador; no se envía nada.",
               cols=["Tramo (más seguro primero)", "Cuentas", "Malos", "Tasa de malos", "Aprobación con el corte aquí", "Tasa de malos de los aprobados"],
               total="Total", note="Tasa de malos = malos ÷ cuentas. La aprobación y la tasa de malos de los aprobados suponen que apruebas todos los tramos hasta esa fila."),
    "pt": dict(h="Calculadora da taxa de maus", band="Faixa",
               intro="Informe as contas e os maus de cada faixa de score, da mais segura para a mais arriscada. A calculadora mostra a taxa de maus de cada faixa e, "
                     "com o ponto de corte no fim de cada faixa, a taxa de aprovação e a taxa de maus da carteira aprovada. Começa com o exemplo acima; "
                     "linhas vazias são ignoradas. Tudo é calculado no seu navegador; nada é enviado.",
               cols=["Faixa (mais segura primeiro)", "Contas", "Maus", "Taxa de maus", "Aprovação com o corte aqui", "Taxa de maus dos aprovados"],
               total="Total", note="Taxa de maus = maus ÷ contas. A aprovação e a taxa de maus dos aprovados supõem que você aprova todas as faixas até essa linha."),
}
_BR_ROWS = [(2370, 50), (2500, 120), (2080, 180), (1750, 280), (1300, 390), ("", ""), ("", ""), ("", "")]

# ---------------------------------------------------------------- KS
KS = {
    "en": dict(h="KS, Gini and AUC calculator", band="Band",
               intro="Enter the goods and bads of each score band (deciles or any other bands), from the riskiest band to the safest. The calculator gives the "
                     "cumulative shares, the KS at every band, the maximum KS and the Gini and AUC of the same table. It starts with the example above; blank rows "
                     "are ignored. Everything is computed in your browser; nothing is sent.",
               cols=["Band (riskiest first)", "Goods", "Bads", "Bad rate", "Cum. % bads", "Cum. % goods", "KS"],
               ks="KS (maximum)", at="at band {n}", auc="AUC", gini="Gini",
               note="KS = max |cum. % bads − cum. % goods| × 100. AUC from the banded table, counting ties within a band as half; Gini = 2 × AUC − 1. "
                    "With bands instead of individual scores, KS and Gini come out slightly lower than on the raw scores."),
    "es": dict(h="Calculadora de KS, Gini y AUC", band="Tramo",
               intro="Ingresa los buenos y los malos de cada tramo de score (deciles u otros tramos), del más riesgoso al más seguro. La calculadora da los "
                     "porcentajes acumulados, el KS en cada tramo, el KS máximo y el Gini y el AUC de la misma tabla. Parte con el ejemplo anterior; las filas vacías "
                     "no se cuentan. Todo se calcula en tu navegador; no se envía nada.",
               cols=["Tramo (más riesgoso primero)", "Buenos", "Malos", "Tasa de malos", "% malos acum.", "% buenos acum.", "KS"],
               ks="KS (máximo)", at="en el tramo {n}", auc="AUC", gini="Gini",
               note="KS = máx |% malos acum. − % buenos acum.| × 100. AUC calculado desde la tabla por tramos, contando los empates dentro de un tramo como la mitad; "
                    "Gini = 2 × AUC − 1. Con tramos en vez de scores individuales, el KS y el Gini salen algo más bajos que con los scores originales."),
    "pt": dict(h="Calculadora de KS, Gini e AUC", band="Faixa",
               intro="Informe os bons e os maus de cada faixa de score (decis ou outras faixas), da mais arriscada para a mais segura. A calculadora mostra os "
                     "percentuais acumulados, o KS em cada faixa, o KS máximo e o Gini e a AUC da mesma tabela. Começa com o exemplo acima; linhas vazias são "
                     "ignoradas. Tudo é calculado no seu navegador; nada é enviado.",
               cols=["Faixa (mais arriscada primeiro)", "Bons", "Maus", "Taxa de maus", "% maus acum.", "% bons acum.", "KS"],
               ks="KS (máximo)", at="na faixa {n}", auc="AUC", gini="Gini",
               note="KS = máx |% maus acum. − % bons acum.| × 100. AUC calculada a partir da tabela por faixas, contando empates dentro de uma faixa como metade; "
                    "Gini = 2 × AUC − 1. Com faixas em vez de scores individuais, o KS e o Gini ficam um pouco abaixo dos scores originais."),
}
_KS_ROWS = [(750, 250), (835, 165), (885, 115), (922, 78), (942, 58), (956, 44), (967, 33), (975, 25), (982, 18), (986, 14), ("", ""), ("", "")]

_JS_COMMON = ("function v(e){var x=parseFloat(e.value);return isFinite(x)&&x>=0?x:null}"
              "function p(n){return n.toLocaleString(L,{minimumFractionDigits:1,maximumFractionDigits:1})+P}"
              "function f(n,d){return n.toLocaleString(L,{minimumFractionDigits:d||0,maximumFractionDigits:d||0})}")


def _inp(k, val):
    return f'<input type="number" min="0" step="any" value="{val}" data-k="{k}" style="{_INP}">'


def badrate_calc(lang):
    C = BADRATE[lang]
    head = "".join(f"<th>{_E(c)}</th>" for c in C["cols"])
    rows = "".join(f'<tr data-r><td>{_E(C["band"])} {i + 1}</td><td>{_inp("a", a)}</td><td>{_inp("b", b)}</td>'
                   '<td data-o="br"></td><td data-o="ap"></td><td data-o="cb"></td></tr>' for i, (a, b) in enumerate(_BR_ROWS))
    tot = (f'<tr><td><strong>{_E(C["total"])}</strong></td><td data-o="ta" style="font-weight:700"></td><td data-o="tb" style="font-weight:700"></td>'
           '<td data-o="tbr" style="font-weight:700"></td><td></td><td></td></tr>')
    return (f'<h2 id="calculator">{_E(C["h"])}</h2><p>{_E(C["intro"])}</p><div id="badrate-calc" style="{_BOX}">'
            f'<div class="cmp-wrap"><table class="cmp-table" style="margin-bottom:12px"><thead><tr>{head}</tr></thead><tbody>{rows}{tot}</tbody></table></div>'
            f'<p class="src" style="margin:10px 0 0">{_E(C["note"])}</p></div>'
            "<script>(function(){var r=document.getElementById('badrate-calc');if(!r)return;"
            f"var L='{_LOC[lang]}',P='{'%' if lang != 'es' else ' %'}';" + _JS_COMMON +
            "function run(){var R=[].slice.call(r.querySelectorAll('[data-r]')),T=0,TB=0;"
            "R.forEach(function(t){var a=v(t.querySelector('[data-k=a]')),b=v(t.querySelector('[data-k=b]'));if(a&&b!==null&&b<=a){T+=a;TB+=b}});"
            "var CA=0,CB=0;R.forEach(function(t){var a=v(t.querySelector('[data-k=a]')),b=v(t.querySelector('[data-k=b]'));"
            "var o=function(k,x){t.querySelector('[data-o='+k+']').textContent=x};"
            "if(!a||b===null||b>a){o('br','');o('ap','');o('cb','');return}"
            "CA+=a;CB+=b;o('br',p(b/a*100));o('ap',p(CA/T*100));o('cb',p(CB/CA*100))});"
            "r.querySelector('[data-o=ta]').textContent=f(T);r.querySelector('[data-o=tb]').textContent=f(TB);"
            "r.querySelector('[data-o=tbr]').textContent=T?p(TB/T*100):'—'}"
            "r.addEventListener('input',run);run()})();</script>")


def ks_calc(lang):
    C = KS[lang]
    head = "".join(f"<th>{_E(c)}</th>" for c in C["cols"])
    rows = "".join(f'<tr data-r><td>{_E(C["band"])} {i + 1}</td><td>{_inp("g", g)}</td><td>{_inp("b", b)}</td>'
                   '<td data-o="br"></td><td data-o="cb"></td><td data-o="cg"></td><td data-o="ks"></td></tr>' for i, (g, b) in enumerate(_KS_ROWS))
    summ = (f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:14px;margin:0 0 16px">'
            + "".join(f'<div style="border:1px solid var(--border-dark);border-radius:10px;padding:12px 14px"><div style="font-size:13px;color:#b0b8c8">{_E(lbl)}</div>'
                      f'<div data-s="{k}" style="font-size:24px;font-weight:700;color:var(--text-white)"></div><div data-s="{k}x" style="font-size:12px;color:#b0b8c8"></div></div>'
                      for k, lbl in (("ks", C["ks"]), ("gini", C["gini"]), ("auc", C["auc"]))) + "</div>")
    return (f'<h2 id="calculator">{_E(C["h"])}</h2><p>{_E(C["intro"])}</p><div id="ks-calc" style="{_BOX}">' + summ +
            f'<div class="cmp-wrap"><table class="cmp-table" style="margin-bottom:12px"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="src" style="margin:10px 0 0">{_E(C["note"])}</p></div>'
            "<script>(function(){var r=document.getElementById('ks-calc');if(!r)return;"
            f"var L='{_LOC[lang]}',P='{'%' if lang != 'es' else ' %'}',AT={json.dumps(C['at'], ensure_ascii=False)};" + _JS_COMMON +
            "function run(){var R=[].slice.call(r.querySelectorAll('[data-r]')),G=0,B=0,ok=[];"
            "R.forEach(function(t){var g=v(t.querySelector('[data-k=g]')),b=v(t.querySelector('[data-k=b]'));"
            "if(g!==null&&b!==null&&g+b>0){G+=g;B+=b;ok.push(t)}else{['br','cb','cg','ks'].forEach(function(k){t.querySelector('[data-o='+k+']').textContent=''})}});"
            "var s=function(k,x){r.querySelector('[data-s='+k+']').textContent=x};"
            "if(!G||!B){s('ks','—');s('ksx','');s('gini','—');s('ginix','');s('auc','—');s('aucx','');return}"
            "var cg=0,cb=0,auc=0,best=-1,bi=0;ok.forEach(function(t,i){var g=v(t.querySelector('[data-k=g]')),b=v(t.querySelector('[data-k=b]'));"
            "auc+=g/G*(cb+0.5*b/B);cg+=g/G;cb+=b/B;var k=Math.abs(cb-cg)*100;if(k>best+1e-9){best=k;bi=R.indexOf(t)+1}"
            "var o=function(q,x){t.querySelector('[data-o='+q+']').textContent=x};"
            "o('br',p(b/(g+b)*100));o('cb',p(cb*100));o('cg',p(cg*100));o('ks',f(k,1))});"
            "s('ks',f(best,1));s('ksx',AT.replace('{n}',bi));s('gini',f(2*auc-1,3));s('ginix','');s('auc',f(auc,3));s('aucx','')}"
            "r.addEventListener('input',run);run()})();</script>")
