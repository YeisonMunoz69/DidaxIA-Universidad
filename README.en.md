<p align="right"><a href="README.md" lang="es">Español</a> · <strong>English</strong></p>

<h1 align="center"><img src="frontend/publico/favicon.svg" width="36" alt=""> DidaxIA</h1>
<p align="center"><strong>A Spanish-language tutor for differential calculus</strong></p>
<p align="center">
  <a href="https://didaxia.pro/">Platform</a> ·
  <a href="https://app.didaxia.pro/">Sign in</a> ·
  <a href="https://didaxia.pro/investigacion">Study</a> ·
  <a href="docs/installation.md">Installation</a>
</p>

**“Where did that 2x come from?”** To answer that question, it helps to know which function the student is differentiating and what they just tried. DidaxIA is an artificial intelligence tutor that keeps track of the exercise across messages. Students working on limits and derivatives can share their reasoning, ask for a hint and pick up where they got stuck.

<p align="center">
  <a href="OE3/var-conversacion-computador-claro-electrico.png"><img src="OE3/var-conversacion-computador-claro-electrico.png" width="65%" alt="On a laptop, the tutor shows the derivative of a polynomial and marks the calculation it checked."></a>
  <a href="OE3/Cal-2.png"><img src="OE3/Cal-2.png" width="29%" alt="On a phone, the graph compares the parabola y = x² with its derivative y = 2x."></a>
</p>

The desktop view keeps the conversation and the expressions for the exercise side by side. On a phone, students can use a math keyboard and plot a function alongside its derivative.

<details>
<summary><strong>Watch a student go from a hint to a graph · 18 s</strong></summary>

A student opens the graph from the conversation, changes the scale and checks the table of values.

[![Thesis defense demo. The student zooms in on the curve and checks the coordinates of several points.](docs/videos/tutor-grafica.webp)](docs/videos/tutor-grafica.mp4?raw=1)

[Download the graphing demo](docs/videos/tutor-grafica.mp4?raw=1) · Silent MP4 · Spanish interface · 2.09 MB

</details>

<details>
<summary><strong>Watch the research team check group activity · 9 s</strong></summary>

The research team checks weekly activity and opens the download dialog for the seven-day return report.

[![Thesis defense demo. The dashboard shows usage statistics and lets the team select a report to download as a PDF.](docs/videos/indicadores.webp)](docs/videos/indicadores.mp4?raw=1)

[Download the research dashboard demo](docs/videos/indicadores.mp4?raw=1) · Silent MP4 · Spanish interface · 1.03 MB

</details>

The [public site](https://didaxia.pro/) offers a tour in Spanish without signing in. Chatting with the tutor requires an authorized institutional account.

## How the tutor checks a step

The team designed a [ten-turn exercise](https://github.com/YeisonMunoz69/didaxia-research-artifacts/blob/v0.2.0/technical/README.md) to see how the tutor handled a partially correct attempt. The exercise involved taking logarithms before differentiating. On turn seven, the proposed derivative of **−½ ln(x² + 1)** was **−½ · 1/(x² + 1)**. One factor was missing, the derivative of the expression inside the natural logarithm (ln).

The next attempt applied the chain rule. Multiplying by **2x**, the derivative of x² + 1, gave **−x/(x² + 1)**. The tutor accepted the step and kept the problem open. There were still other terms to combine, and the derivative had to be isolated. The exercise closed on turn ten when the tutor checked the complete result.

The [record of the exercise](https://github.com/YeisonMunoz69/didaxia-research-artifacts/blob/v0.2.0/technical/scripted-calculus-case.csv) pairs the team’s scripted inputs with the decisions the system recorded. It shows how the tutor distinguished a correct intermediate step from a complete solution. Student conversations from the pilot remain restricted.

## From design to classroom use

DidaxIA began as an undergraduate thesis at Institución Universitaria Colegio Mayor del Cauca (UNIMAYOR) in Colombia. One research question concerned what signs of difficulty a conversation can reveal. For instance, if a student repeats a step after a correction, it helps to look at the feedback they received before attributing the error to a misconception.

An initial review of 117 reports informed the design in July 2026. In August, two calculus instructors helped clarify how to offer hints and what information would help them follow a class’s work. The team defined 30 functional requirements. In October, they revisited the design decisions in light of 162 reports selected for the systematic review.

### What the pilot showed

The four-week pilot ran from **September 16 to October 9, 2026**. Participation was voluntary. The analysis covered **251 conversations involving 113 people** and 1,473 complete exchanges. An exchange consists of a student message and the tutor’s recorded reply.

Of the 83 closing questionnaires, 82 included a numerical rating for overall satisfaction. **62 of those 82 ratings (75.61%)** were a 4 or 5 on a five-point scale.

In a subsequent review, both instructors gave the highest rating on all four criteria for using the dashboard. They both rated 13 of the 26 content criteria favorably. They recommended stating the domain of each expression, meaning the values the variable can take.

Chapter 5 of the thesis illustrates a limit of automated analysis. For example, the system flagged two expressions of tension in 758 turns it could assess for that feature. The count describes what appeared in writing. It cannot tell us how many students felt tense.

The pilot documented how participants used DidaxIA and what they thought of the experience. Assessing whether it helped students learn calculus would require a way to compare their performance. The study took place at one institution and did not include that comparison.

[Aggregate data and verification script](https://github.com/YeisonMunoz69/didaxia-research-artifacts/tree/v0.2.0) · [How the results were calculated](https://github.com/YeisonMunoz69/didaxia-research-artifacts/blob/v0.2.0/analysis-guide.md) · [Survey items](https://github.com/YeisonMunoz69/didaxia-research-artifacts/tree/v0.2.0/instruments)

## A tour of the platform

Each role offers a different view of the work behind an exercise. Open any screenshot to see it at full size. The figures in the demonstration screens illustrate the interface and are separate from the pilot results.

<details>
<summary><strong>Students · How can I explore a function?</strong></summary>

Students can enter an expression, plot its curve and inspect a table of values. When comparing a parabola with its derivative, for example, they can examine the slope near the vertex and check the values on either side.

<p align="center">
  <a href="OE3/var-grafica-computador-claro-electrico.png"><img src="OE3/var-grafica-computador-claro-electrico.png" width="74%" alt="The desktop graphing tool shows an expression alongside a parabola."></a>
  <a href="OE3/Cal-1.png"><img src="OE3/Cal-1.png" width="24%" alt="Table of function values on a phone."></a>
</p>

Students can also open a passage cited by the tutor and return to the problem. The library points to the relevant chapter so they can read the explanation in context.

[Math keyboard](imagenes/teclado-celular.webp) · [Library](OE3/var-biblioteca-computador-claro-electrico.png) · [Guided worksheet](OE3/var-diapositivas-computador-claro-electrico.png) · [Reading preferences](OE3/colores-1.png)

</details>

<details>
<summary><strong>Instructors · What should we revisit in class?</strong></summary>

The dashboard summarizes class activity over a selected period. Instructors can see the concepts students worked on and how often they consulted materials. They can examine cases flagged for review to understand a particular difficulty.

<p align="center"><a href="imagenes/docente-computador.webp"><img src="imagenes/docente-computador.webp" width="82%" alt="A demonstration class dashboard with a date range and participation figures."></a></p>

When an instructor corrects a reply, the student receives the clarification in a follow-up message. The [review screen](frontend/src/docente/rutas/ColaDeSupervision.svelte) preserves the original explanation so the student can see what changed.

</details>

<details>
<summary><strong>Researchers · Which materials informed a reply?</strong></summary>

The dashboard distinguishes between occasions when the system retrieved a passage from the library and occasions when someone opened a source. Retrieval and consultation are separate events. Neither event alone shows whether a student understood the material.

<p align="center"><a href="OE3/var-investigadorcomputador-claro-electrico.png"><img src="OE3/var-investigadorcomputador-claro-electrico.png" width="92%" alt="The dashboard reports passage retrieval and source opening separately."></a></p>

Researchers can also prepare [surveys and presentations](imagenes/recursos-celular.webp) for classes. A person’s role and the applicable permissions determine access to individual records.

</details>

## How the tutor works

The Svelte interface sends each question to a Python server through FastAPI. The server identifies the active exercise and coordinates the search for course materials, the choice of a hint and the mathematical checks. The path depends on the question and the information available.

<picture>
  <source media="(max-width: 650px)" srcset="docs/figuras/turno.en.movil.svg">
  <img src="docs/figuras/turno.en.svg" width="100%" alt="The tutor identifies the exercise and the proposed step, looks up course material if needed and chooses how to help. It checks the operations it supports and records whether the exercise is still open.">
</picture>

The dashed arrow shows how the tutor picks up an unfinished exercise. When the student asks “Where did that 2x come from?”, the tutor can relate the question to the previous step.

When a source is needed, the search service retrieves course passages from PostgreSQL using pgvector, an extension that helps find text related to a question. SymPy, the symbolic mathematics engine, checks supported operations. The **“Verificado simbólicamente”** label means that the marked expression passed a symbolic check. A language model can still make mistakes in the explanation even when the calculation is correct.

Before integrating the calculator into DidaxIA, we tested symbolic calculations with SymPy in a [working prototype](https://github.com/YeisonMunoz69/Prototipo-Inicial-Calculadora-Didaxia#readme). You can use it to differentiate **−½ ln(x² + 1)** from the example above and compare the function with its derivative on the same graph.

The [processing sequence](adaptadores/entrantes/http/composicion.py) traces a request from the server to the recorded response. To examine individual decisions, see how the tutor [tracks the exercise](dominio/filtros/continuidad.py), [assesses a proposed step](dominio/filtros/intento.py), [selects a teaching strategy](dominio/filtros/estrategia.py) and [checks the reply](dominio/filtros/verificacion.py).

<details>
<summary><strong>What the team tested during development</strong></summary>

Integration run 88 recorded 8,127 passing automated tests, with 6,869 on the server and 1,258 in the interface. These checks covered exercise continuity, permissions and error handling, among other behaviors. Chapter 6 of the thesis documents this run. The public release includes the application code and a [conversation check](docs/installation.md#5-check-a-conversation), but does not include the full development test suite.

</details>

## Installing the university release

The [university release](https://github.com/YeisonMunoz69/DidaxIA-Universidad/tree/entrega-universitaria) contains the application and the materials used for passage retrieval. Run these commands in Bash from the repository root to check the files before installation.

```bash
cat VERSION-ENTREGA.txt
sha256sum -c MANIFIESTO-CORPUS.sha256
docker compose version
```

The [installation guide](docs/installation.md) covers Docker on a local machine or server, importing course materials and checking a test conversation. Even a local installation relies on external services for institutional sign-in and response generation. To check the pilot figures, all you need is the [study package](https://github.com/YeisonMunoz69/didaxia-research-artifacts/tree/v0.2.0) and Python 3.10 or later.

<details>
<summary><strong>Check the published results without installing the tutor</strong></summary>

In a separate working directory, download version 0.2.0 of the study package and run the verification script. It checks the totals and distributions in the aggregate tables and the sequence of the ten-turn example. It does not contact the tutor or access individual records.

```bash
git clone --branch v0.2.0 --depth 1 https://github.com/YeisonMunoz69/didaxia-research-artifacts.git
cd didaxia-research-artifacts
python verify.py
```

</details>

## Team

**[Fabián Armando Hoyos Cerón](https://github.com/fdk06)** and **[Yeison Javier Muñoz Gómez](https://github.com/YeisonMunoz69)** developed DidaxIA for their undergraduate thesis in Ingeniería Informática at UNIMAYOR, supervised by **Juan José Caiza Narváez**. Yeison led the research and software development from the literature review through deployment and the classroom pilot.

[Public repository](https://github.com/YeisonMunoz69/DidaxIA-Universidad) · [Release information](VERSION-ENTREGA.txt) · [Permissions for each work](contenido/corpus/fuentes.json)
