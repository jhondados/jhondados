"""Gera o README e o banner do perfil a partir do catálogo do repositório portfolio.

Uso: python tools/build.py ../portfolio
A lista de artigos, atualizada por uma rotina do GitHub, é preservada."""
import base64
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
SRC = Path(sys.argv[1])
CAT = json.loads((SRC / "data/catalog.json").read_text(encoding="utf-8"))
HIST = json.loads((SRC / "data/historias.json").read_text(encoding="utf-8"))
ITEMS = {i["s"]: i for i in CAT["items"]}
RUN, CODE, SITE = "https://jhondados.github.io/portfolio", "https://github.com/jhondados/portfolio/tree/main/demos", "https://jhonmartinez.com"
IMG = "https://raw.githubusercontent.com/jhondados/portfolio/main/assets/previews"
EN = "en.html" if (SRC / "data/ingles-pronto").exists() else ""  # as páginas em inglês só entram quando estiverem no ar
STAR = ["fraude-pix-realtime", "llm-security-red-teaming", "agentic-rag-system", "sre-cluster-ao-vivo"]


def banner():
    """Um cluster em miniatura: um pod falha, o tráfego desvia e um novo pod assume. Tudo em CSS, sem script."""
    font = base64.b64encode((SRC / "assets/marca/plus-jakarta-sans.woff2").read_bytes()).decode()
    logo = (SRC / "assets/marca/ia-on-claro.svg").read_text(encoding="utf-8").replace("<svg ", '<svg x="64" y="44" width="150" height="53" ', 1)
    dx, dy, out = 34, 17, []

    def iso(x, y, z=0):
        return 905 + (x - y) * dx, 118 + (x + y) * dy - z

    def poly(pts, fill, extra=""):
        return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" {extra}/>'

    def box(x, y, w, d, z, h, top, left, right, extra=""):
        a, b, c, e = iso(x, y, z + h), iso(x + w, y, z + h), iso(x + w, y + d, z + h), iso(x, y + d, z + h)
        b0, c0, e0 = iso(x + w, y, z), iso(x + w, y + d, z), iso(x, y + d, z)
        return f"<g {extra}>" + poly([e, c, c0, e0], left) + poly([c, b, b0, c0], right) + poly([a, b, c, e], top) + "</g>"

    cores = [("#8fd0ff", "#1e6fe0", "#134aa6"), ("#8ff0d4", "#0fae8c", "#08725c"), ("#c9b8ff", "#7657ea", "#4b34a8"), ("#ffd98a", "#eda41c", "#a86f07")]
    nos, k = [(0, 0), (5, 0), (0, 5), (5, 5)], 0
    links = [((2, 2), (7, 2)), ((2, 2), (2, 7)), ((7, 2), (7, 7)), ((2, 7), (7, 7))]
    for i, (p, q) in enumerate(links):
        a, b = iso(*p), iso(*q)
        out.append(f'<path d="M{a[0]:.0f},{a[1]:.0f}L{b[0]:.0f},{b[1]:.0f}" stroke="#4fb6ff" stroke-width="2" stroke-dasharray="3 9" stroke-linecap="round" class="fl" style="animation-delay:-{i}s"/>')
    for n, (x, y) in enumerate(nos):
        out.append(box(x, y, 4, 4, -10, 10, "#24509f", "#132f66", "#0c2250", 'stroke="#6fb6ff" stroke-opacity=".35"'))
        for i, (px, py) in enumerate([(.45, .45), (2.35, .45), (.45, 2.35), (2.35, 2.35)]):
            c = cores[(n + i) % 4]
            falha = n == 3 and i == 1
            out.append(box(x + px, y + py, 1.2, 1.2, 0, 26 + (k * 7) % 17, *c, f'class="{"cai" if falha else "pod"}" style="animation-delay:-{k * .37:.2f}s"'))
            if falha:
                out.append(box(x + px, y + py, 1.2, 1.2, 0, 30, "#ff9d9d", "#e0393c", "#971d22", 'class="erro"'))
            k += 1
    for i, (p, q) in enumerate(links):
        a, b = iso(*p, 8), iso(*q, 8)
        out.append(f'<circle r="4.500" fill="#d9f1ff"><animateMotion dur="{2.6 + i * .5}s" repeatCount="indefinite" path="M{a[0]:.0f},{a[1]:.0f}L{b[0]:.0f},{b[1]:.0f}"/></circle>')
    pills = [("32 live projects", 168), ("Agents, RAG, MCP", 184), ("Kubernetes and SRE", 196)]
    x, pl = 64, []
    for t, w in pills:
        pl.append(f'<rect x="{x}" y="338" width="{w}" height="40" rx="20" fill="#fff" fill-opacity=".1" stroke="#9fd0ff" stroke-opacity=".35"/><text x="{x + w / 2}" y="364" text-anchor="middle" font-size="17" font-weight="600" fill="#e7f2ff">{t}</text>')
        x += w + 12
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 440" role="img" aria-label="Jhon Martinez. I put AI into production and keep it running. Animated cluster: a pod fails and a new one takes over.">
<defs><style>@font-face{{font-family:J;src:url(data:font/woff2;base64,{font}) format("woff2");font-weight:200 800}}text{{font-family:J,"Segoe UI",sans-serif}}
.pod{{animation:p 4s ease-in-out infinite}}@keyframes p{{50%{{transform:translateY(-5px)}}}}.fl{{animation:f 1.6s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-24}}}}
.cai{{animation:c 9s ease-in-out infinite}}@keyframes c{{0%,28%{{opacity:1;transform:none}}32%,58%{{opacity:0;transform:none}}59%{{opacity:0;transform:translateY(-70px)}}68%,100%{{opacity:1;transform:none}}}}
.erro{{opacity:0;animation:e 9s linear infinite}}@keyframes e{{0%,28%{{opacity:0}}31%,36%,41%{{opacity:1}}33.5%,38.5%{{opacity:.3}}54%{{opacity:1}}58%,100%{{opacity:0}}}}
.m1,.m2,.m3{{opacity:0;animation:m1 9s linear infinite}}.m2{{animation-name:m2}}.m3{{animation-name:m3}}@keyframes m1{{0%,28%,71%,100%{{opacity:1}}30%,69%{{opacity:0}}}}@keyframes m2{{0%,29%{{opacity:0}}31%,56%{{opacity:1}}58%,100%{{opacity:0}}}}@keyframes m3{{0%,57%{{opacity:0}}59%,69%{{opacity:1}}71%,100%{{opacity:0}}}}
.lu{{animation:l 9s ease-in-out infinite}}@keyframes l{{50%{{transform:translate(-50px,24px)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.m1{{opacity:1}}}}</style>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1f4a"/><stop offset=".55" stop-color="#123a86"/><stop offset="1" stop-color="#0a1b40"/></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="#4aa8ff" stop-opacity=".6"/><stop offset="1" stop-color="#4aa8ff" stop-opacity="0"/></radialGradient><radialGradient id="g2"><stop offset="0" stop-color="#8d6bff" stop-opacity=".42"/><stop offset="1" stop-color="#8d6bff" stop-opacity="0"/></radialGradient>
<linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="#8fd3ff"/><stop offset="1" stop-color="#d9f3ff"/></linearGradient>
<pattern id="gr" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#a9ccff" stroke-opacity=".07"/></pattern><clipPath id="r"><rect width="1280" height="440" rx="28"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="1280" height="440" fill="url(#bg)"/><rect width="1280" height="440" fill="url(#gr)"/><ellipse class="lu" cx="930" cy="220" rx="430" ry="270" fill="url(#g1)"/><ellipse cx="1240" cy="30" rx="330" ry="240" fill="url(#g2)"/>
{logo}
<text x="64" y="176" font-size="22" font-weight="600" fill="#a9cdf7">Jhon Martinez, AI &amp; ML Engineer and SRE</text>
<text x="61" y="238" font-size="51" font-weight="800" letter-spacing="-2" fill="#fff">I put AI into production</text><text x="61" y="298" font-size="51" font-weight="800" letter-spacing="-2" fill="url(#t)">and keep it running.</text>
{"".join(pl)}
{"".join(out)}
<g font-size="17" font-weight="650" text-anchor="middle"><g class="m1"><rect x="1050" y="34" width="190" height="40" rx="20" fill="#0fae8c"/><text x="1145" y="60" fill="#fff">16 of 16 pods ready</text></g><g class="m2"><rect x="1050" y="34" width="190" height="40" rx="20" fill="#d9363a"/><text x="1145" y="60" fill="#fff">1 pod is down</text></g><g class="m3"><rect x="1050" y="34" width="190" height="40" rx="20" fill="#d98a06"/><text x="1145" y="60" fill="#fff">Replacing it</text></g></g></g></svg>'''
    (ROOT / "assets/banner.svg").write_text(svg, encoding="utf-8", newline="\n")


def links(s, sep=" · "):
    return sep.join([f"[**Run it**]({RUN}/demos/{s}/{EN})", f"[Story]({SITE}/en/github/{s})", f"[Code]({CODE}/{s})"])


def card(s):
    n, h = ITEMS[s]["en"][0], HIST[s]["en"]
    return (f'<td width="50%" valign="top"><a href="{RUN}/demos/{s}/{EN}"><img src="{IMG}/{s}.jpg" alt="Screen of {n}" width="100%"></a><br><b>{n}</b><br>{h["cena"]}<br><br>'
            f'<a href="{RUN}/demos/{s}/{EN}"><b>Run it</b></a> · <a href="{SITE}/en/github/{s}">Story</a> · <a href="{CODE}/{s}">Code</a></td>')


def readme():
    old = (ROOT / "README.md").read_text(encoding="utf-8")
    blog = re.search(r"<!-- BLOG-POST-LIST:START -->.*?<!-- BLOG-POST-LIST:END -->", old, re.S).group()
    cards = "\n".join(f"<tr>\n{card(a)}\n{card(b)}\n</tr>" for a, b in zip(STAR[::2], STAR[1::2]))
    areas = ""
    for k, a in enumerate(CAT["areas"]):
        its = [i for i in CAT["items"] if i["a"] == k]
        areas += f"<details>\n<summary><b>{a['en']}</b> ({len(its)} projects)</summary>\n\n| When this happens | See it working |\n|---|---|\n"
        areas += "".join(f"| {HIST[i['s']]['en']['cena']} | **{i['en'][0]}**<br>{links(i['s'])} |\n" for i in its) + "\n</details>\n\n"
    text = f"""<!-- Gerado por tools/build.py. Edite lá. -->
<a href="{SITE}"><img src="assets/banner.svg" alt="Jhon Martinez, AI and ML Engineer and SRE. I put AI into production and keep it running." width="100%"></a>

<p align="center"><a href="{RUN}/"><b>Run the 32 projects</b></a> · <a href="{SITE}/en/github"><b>Stories</b></a> · <a href="{SITE}"><b>Website</b></a> · <a href="https://www.linkedin.com/in/jhon-e-martinez/"><b>LinkedIn</b></a> · <a href="{SITE}/curriculo"><b>Resume</b></a> · <a href="https://www.skills.google/public_profiles/ff80f506-4763-40a4-953a-45d798b0e9e8"><b>Google Cloud credentials</b></a></p>

I started with store prices, moved to credit risk at a fintech, and now build AI agents. That path taught me to ask one question first: **what does a wrong answer cost?**

Today I am a Senior Data Analyst at Santillana Brasil and a consultant in AI, ML and SRE for a Google Cloud Premier Partner. I have worked with data for more than 10 years.

## Proof, including what failed

| I tested | Result | What it does not prove |
|---|---|---|
| **Does an agent that follows policies cause less damage?** [Agent Eval Lab](https://github.com/jhondados/agent-eval-lab) | Unsafe runs fell from **43.3% to 3.3%** in 30 tasks | Both agents follow fixed rules, with no language model |
| **Can a RAG assistant leak a restricted document?** [RAG Quality Lab](https://github.com/jhondados/rag-quality-lab) | **No leaks in 3,150 search results** | It missed all 11 questions written in other words. Semantic search is the next step |
| **Can a model find rare Pix fraud?** [Payment fraud]({RUN}/demos/fraude-pix-realtime/{EN}) | **AUC of 0.85** on 12,000 transfers it had never seen | The transfers are simulated. A real bank needs its own test |

**Do not take my word for it.** Open a project, move a control and watch the numbers change.

## Start here

<table>
{cards}
</table>

## What is going wrong at your company?

Find the scene you know, and open the project that answers it.

{areas}Most projects use simulated data and say so on the page. Two use real public datasets. Each page ends with its method and its limits.

## Clone it and make it yours

```bash
git clone https://github.com/jhondados/portfolio.git
cd portfolio
python -m http.server 8765
```

Open `http://localhost:8765`. One clone brings all 32 projects. Each one lives in its own folder under `demos/`.

## Python projects with automated tests

| Project | What it does |
|---|---|
| [Agent Eval Lab](https://github.com/jhondados/agent-eval-lab) | Tests AI agents by what they change in a simulated store, not only by what they say |
| [RAG Quality Lab](https://github.com/jhondados/rag-quality-lab) | Answers questions with citations and permissions, and measures its own quality |
| [LLM Security Red Teaming](https://github.com/jhondados/llm-security-red-teaming) | Finds system prompt leaks with a planted secret |
| [RAG Evaluation Framework](https://github.com/jhondados/rag-evaluation-framework) | Scores RAG answers with RAGAS metrics and an LLM judge |
| [Vertex AI Agent Loop](https://github.com/jhondados/vertex-ai-multi-agent-framework) | A small Gemini agent with tools, memory and a step limit |

## How I work

- **The decision comes first.** I start with who decides, and what an error costs.
- **People approve what matters.** My agents ask for human review before they change data.
- **Limits are part of the result.** Every project says what it does not prove.
- **Security is tested.** I attack my own prompts and check permissions before ranking.
- **AI helps me code, and I say so.** The commits record it. Tests and published limits let you check the result.

I speak Spanish (native), Portuguese (fluent) and English (intermediate, professional use).

**Tools:** Python, Google Cloud, Vertex AI, Gemini, BigQuery, LangChain, scikit-learn, Kubernetes, Terraform, Docker, Grafana.

## Latest writing

{blog}

More at [jhonmartinez.com/blog](https://jhonmartinez.com/blog), and free study paths for SRE, DevOps and AI at [jhonmartinez.com/trilhas](https://jhonmartinez.com/trilhas), in Portuguese.

<details>
<summary><b>Em português</b></summary>

Comecei com preços de loja, passei por risco de crédito em uma fintech e hoje construo agentes de IA. Esse caminho me ensinou a perguntar primeiro: **quanto custa uma resposta errada?**

Sou Analista de Dados Sênior na Santillana Brasil e consultor de IA, ML e SRE para uma parceira Premier do Google Cloud.

- Um agente que segue políticas reduziu as execuções inseguras de **43,3% para 3,3%** em 30 tarefas. Os dois agentes testados usam regras fixas.
- Meu assistente de RAG **não vazou documentos restritos** em 3.150 resultados de busca. Ele errou as 11 perguntas escritas com outras palavras, e esse é o próximo passo.
- Meu modelo de fraude em Pix chegou a uma **AUC de 0,85** em 12 mil transferências simuladas que ele não conhecia.

Não acredite em mim: [teste os 32 projetos]({RUN}/), leia [a história de cada um]({SITE}/github) e clone o código.
</details>

<details>
<summary><b>En español</b></summary>

Empecé con precios de tienda, pasé por riesgo de crédito en una fintech y hoy construyo agentes de IA. Ese camino me enseñó a preguntar primero: **¿cuánto cuesta una respuesta equivocada?**

Soy Analista de Datos Sénior en Santillana Brasil y consultor de IA, ML y SRE para un partner Premier de Google Cloud.

No me crea: [pruebe los 32 proyectos]({RUN}/), lea [la historia de cada uno]({SITE}/es/github) y clone el código.
</details>

<p align="center">Hiring for data, AI engineering or AI security? <a href="{SITE}/contato"><b>Let's talk</b></a>.</p>
"""
    (ROOT / "README.md").write_text(text, encoding="utf-8", newline="\n")


banner()
readme()
print("ok")
