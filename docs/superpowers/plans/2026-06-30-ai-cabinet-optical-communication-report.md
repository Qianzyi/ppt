# AI Cabinet Optical Communication Report Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a standalone, investor-readable HTML report explaining the AI cabinet optical communication industry chain from first principles, with diagrams, tables, examples, and public-source references.

**Architecture:** Create one self-contained local HTML report under `reports/ai-cabinet-optical-communication/index.html`, using embedded CSS and inline SVG diagrams so the report is portable and later PPT conversion is straightforward. Use public web research for current facts and standards, then write the report in a technology-education-first structure with investment frameworks as supporting sections.

**Tech Stack:** Static HTML5, embedded CSS, inline SVG diagrams, small vanilla JavaScript for table-of-contents highlighting and glossary toggles, browser rendering via local file open.

---

## File Structure

- Create: `reports/ai-cabinet-optical-communication/index.html`
  - Self-contained HTML report with embedded styles, diagrams, references, and light JavaScript.
- Read: `docs/superpowers/specs/2026-06-30-ai-cabinet-optical-communication-report-design.md`
  - Approved design spec and acceptance criteria.
- Use but do not modify: local workspace root
  - Do not use existing meeting notes, audio transcripts, or local report materials as source inputs.

## Scope Check

The spec describes one deliverable: a standalone HTML deep report. It has many sections, but they are all part of the same artifact and can be implemented in one plan. No subsystem split is required.

## Tasks

### Task 1: Source Map And Fact Baseline

**Files:**
- Read: `docs/superpowers/specs/2026-06-30-ai-cabinet-optical-communication-report-design.md`
- Create later in Task 3: `reports/ai-cabinet-optical-communication/index.html`

- [ ] **Step 1: Re-read the approved spec**

Run:

```powershell
Get-Content -Path 'docs\superpowers\specs\2026-06-30-ai-cabinet-optical-communication-report-design.md' -Raw
```

Expected: The command prints the approved report design, including the sections on optical module teardown, optical chips, DSP, MPO/FAU, switches, industry chain, case studies, and investor framework.

- [ ] **Step 2: Gather public source links for technical standards and roadmaps**

Use web research and prioritize these source categories:

- IEEE 802.3 Ethernet standards or public Ethernet roadmap pages for high-speed Ethernet context.
- OIF public implementation agreements or CEI public materials for electrical interface context.
- Ethernet Alliance public roadmaps for 400G/800G/1.6T/3.2T framing.
- OSFP MSA and QSFP-DD MSA public pages for module form factors.
- NVIDIA public networking or data center architecture pages for AI networking examples.
- Broadcom public Tomahawk/Jericho or switch silicon pages for switch ASIC examples.
- Marvell public PAM4 DSP, electro-optics, or interconnect pages for DSP examples.
- Coherent and Lumentum public pages or annual reports for laser/optical component examples.

Expected: A working list of source URLs for references, with no private or local document inputs.

- [ ] **Step 3: Gather public source links for company and industry-chain examples**

Use web research and prioritize official public pages, filings, or investor materials for these company groups:

- Switch and compute ecosystem: NVIDIA, Broadcom, Marvell, Arista, Cisco.
- Optical components and modules: Coherent, Lumentum, Innolight, Eoptolink, Accelink, Huagong Tech, TFC, Source Photonics-style peers where public information is available.
- Standards and ecosystem groups: OIF, Ethernet Alliance, OSFP MSA, QSFP-DD MSA.

Expected: A source list sufficient to support the references section and current market/company statements.

- [ ] **Step 4: Decide which claims need approximate language**

Mark market-size, ASP, vendor-share, shipment, and adoption-timing statements as approximate unless a company or standards body directly discloses them. Use language such as:

```text
公开资料与行业口径通常将该趋势描述为...
大致可以理解为...
不同机构预测存在差异，本文只把它作为方向性指标...
```

Expected: No unsupported precision in later writing.

### Task 2: HTML Skeleton, Navigation, And Design System

**Files:**
- Create: `reports/ai-cabinet-optical-communication/index.html`

- [ ] **Step 1: Create the report directory**

Run:

```powershell
New-Item -ItemType Directory -Force -Path 'reports\ai-cabinet-optical-communication'
```

Expected: Directory exists at `reports\ai-cabinet-optical-communication`.

- [ ] **Step 2: Create the initial HTML scaffold**

Create `reports/ai-cabinet-optical-communication/index.html` with this structure:

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AI机柜光通信产业链深度报告</title>
  <style>
    :root {
      --ink: #17202a;
      --muted: #5d6978;
      --paper: #f7f8fb;
      --surface: #ffffff;
      --line: #d9e0ea;
      --blue: #1f5eff;
      --green: #178f6d;
      --amber: #b56a00;
      --red: #c23b3b;
      --violet: #7048c8;
      --shadow: 0 14px 34px rgba(23, 32, 42, 0.08);
    }
    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", Arial, sans-serif;
      color: var(--ink);
      background: var(--paper);
      line-height: 1.72;
      letter-spacing: 0;
    }
    a { color: var(--blue); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .layout {
      display: grid;
      grid-template-columns: minmax(220px, 280px) minmax(0, 1fr);
      min-height: 100vh;
    }
    .toc {
      position: sticky;
      top: 0;
      align-self: start;
      height: 100vh;
      overflow: auto;
      padding: 28px 18px;
      background: #101820;
      color: #f3f6fb;
      border-right: 1px solid rgba(255,255,255,0.08);
    }
    .toc h1 {
      margin: 0 0 18px;
      font-size: 18px;
      line-height: 1.35;
      font-weight: 760;
    }
    .toc nav a {
      display: block;
      padding: 8px 10px;
      border-radius: 8px;
      color: #cfd8e6;
      font-size: 13px;
      line-height: 1.35;
    }
    .toc nav a.active,
    .toc nav a:hover {
      color: #ffffff;
      background: rgba(255,255,255,0.09);
      text-decoration: none;
    }
    main {
      width: min(1180px, 100%);
      margin: 0 auto;
      padding: 36px 44px 80px;
    }
    .report-header {
      padding: 34px 0 22px;
      border-bottom: 1px solid var(--line);
    }
    .eyebrow {
      margin: 0 0 8px;
      color: var(--green);
      font-size: 13px;
      font-weight: 760;
      text-transform: uppercase;
    }
    h2 {
      margin: 48px 0 16px;
      font-size: clamp(26px, 3vw, 42px);
      line-height: 1.18;
      letter-spacing: 0;
    }
    h3 {
      margin: 28px 0 10px;
      font-size: 22px;
      line-height: 1.32;
    }
    h4 {
      margin: 22px 0 8px;
      font-size: 17px;
      line-height: 1.35;
    }
    .title {
      margin: 0;
      font-size: clamp(34px, 5vw, 64px);
      line-height: 1.08;
      letter-spacing: 0;
    }
    .subtitle {
      max-width: 880px;
      margin: 18px 0 0;
      color: var(--muted);
      font-size: 19px;
    }
    section {
      padding: 8px 0;
      border-bottom: 1px solid var(--line);
    }
    .lead {
      font-size: 19px;
      color: #354152;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 16px;
      margin: 20px 0;
    }
    .card {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 18px;
      box-shadow: var(--shadow);
    }
    .callout {
      margin: 18px 0;
      padding: 16px 18px;
      border-left: 4px solid var(--blue);
      background: #eef4ff;
      border-radius: 8px;
    }
    .callout.investor { border-left-color: var(--green); background: #ecf8f4; }
    .callout.warn { border-left-color: var(--amber); background: #fff6e8; }
    .diagram {
      margin: 20px 0;
      padding: 18px;
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow-x: auto;
      box-shadow: var(--shadow);
    }
    .diagram svg {
      display: block;
      min-width: 760px;
      max-width: 100%;
      height: auto;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin: 18px 0;
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
      display: table;
    }
    th, td {
      border-bottom: 1px solid var(--line);
      padding: 11px 12px;
      vertical-align: top;
      text-align: left;
    }
    th {
      background: #eaf0f8;
      font-size: 13px;
    }
    .refs li { margin: 8px 0; }
    .tag {
      display: inline-block;
      padding: 2px 7px;
      border-radius: 999px;
      background: #eaf0f8;
      color: #334155;
      font-size: 12px;
      font-weight: 680;
      white-space: nowrap;
    }
    @media (max-width: 920px) {
      .layout { display: block; }
      .toc {
        position: relative;
        height: auto;
        padding: 18px;
      }
      .toc nav {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 4px;
      }
      main { padding: 24px 18px 64px; }
      .grid { grid-template-columns: 1fr; }
      table {
        display: block;
        overflow-x: auto;
      }
    }
  </style>
</head>
<body>
  <div class="layout">
    <aside class="toc">
      <h1>AI机柜光通信产业链深度报告</h1>
      <nav aria-label="目录">
        <a href="#summary">执行摘要</a>
        <a href="#why-optics">为什么需要光通信</a>
        <a href="#bit-journey">一个bit的旅程</a>
        <a href="#module-teardown">光模块拆解</a>
        <a href="#optical-chips">光芯片原理</a>
        <a href="#dsp">DSP原理</a>
        <a href="#passives">MPO/FAU等无源器件</a>
        <a href="#switches">交换机与网络架构</a>
        <a href="#roadmap">技术路线</a>
        <a href="#chain">产业链地图</a>
        <a href="#cases">案例研究</a>
        <a href="#tracking">投资跟踪框架</a>
        <a href="#risks">风险与误区</a>
        <a href="#glossary">术语与参考资料</a>
      </nav>
    </aside>
    <main>
      <header class="report-header">
        <p class="eyebrow">Technology Education First · Investor Framework</p>
        <h1 class="title">AI机柜光通信产业链深度报告</h1>
        <p class="subtitle">从一个bit的旅程、光模块拆解、EML/CW/硅光、DSP、MPO/FAU到交换机网络架构，解释AI算力时代光通信产业链的技术逻辑与投资观察点。</p>
      </header>
      <section id="summary"><h2>执行摘要</h2></section>
      <section id="why-optics"><h2>一张图看懂AI机柜为什么需要光通信</h2></section>
      <section id="bit-journey"><h2>从一个bit的旅程看光通信</h2></section>
      <section id="module-teardown"><h2>光模块拆解</h2></section>
      <section id="optical-chips"><h2>光芯片原理：EML、CW Laser与硅光</h2></section>
      <section id="dsp"><h2>DSP原理：高速信号的电子大脑</h2></section>
      <section id="passives"><h2>MPO、FAU与其他无源器件</h2></section>
      <section id="switches"><h2>交换机与AI网络架构</h2></section>
      <section id="roadmap"><h2>技术路线演进</h2></section>
      <section id="chain"><h2>产业链地图</h2></section>
      <section id="cases"><h2>案例研究</h2></section>
      <section id="tracking"><h2>投资者怎么跟踪</h2></section>
      <section id="risks"><h2>风险与常见误区</h2></section>
      <section id="glossary"><h2>术语与参考资料</h2></section>
    </main>
  </div>
  <script>
    const links = [...document.querySelectorAll('.toc nav a')];
    const sections = links.map(link => document.querySelector(link.getAttribute('href'))).filter(Boolean);
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        links.forEach(link => link.classList.toggle('active', link.getAttribute('href') === '#' + entry.target.id));
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    sections.forEach(section => observer.observe(section));
  </script>
</body>
</html>
```

Expected: Opening the file in a browser shows a readable two-column report shell with all target sections.

- [ ] **Step 3: Verify the scaffold opens locally**

Run:

```powershell
Start-Process -FilePath (Resolve-Path 'reports\ai-cabinet-optical-communication\index.html')
```

Expected: The default browser opens the report shell without a dev server.

### Task 3: Write Core Narrative Sections

**Files:**
- Modify: `reports/ai-cabinet-optical-communication/index.html`

- [ ] **Step 1: Fill the executive summary**

Replace the empty `#summary` section with:

- A concise thesis paragraph.
- Five conclusion cards:
  - AI光互联不是可选项，而是GPU集群扩张后的带宽/距离/功耗结果。
  - 光模块是电-光-电转换系统，不是单一芯片。
  - DSP、光芯片、硅光、FAU/MPO、交换机ASIC共同决定产业价值。
  - 800G到1.6T是当前主线，3.2T、CPO/NPO、LPO是后续变量。
  - 投资判断应同时看需求、客户认证、供应瓶颈、价格和技术路线。

Expected: A reader can understand the entire report thesis in five minutes.

- [ ] **Step 2: Fill the AI optics demand section**

Replace the empty `#why-optics` section with:

- Explanation of east-west traffic in AI clusters.
- Scale-up versus scale-out using plain-language analogies.
- Copper versus optical comparison table.
- An inline SVG diagram showing GPU servers, top-of-rack switch, spine switch, optical modules, and fiber paths.

Expected: Non-technical readers understand why AI cabinets pull in high-speed optical links.

- [ ] **Step 3: Fill the one-bit journey section**

Replace the empty `#bit-journey` section with:

- Step-by-step signal path: GPU/NIC/switch ASIC, SerDes, PCB, module, DSP/CDR, driver, laser/modulator, fiber, PD/TIA, DSP/FEC.
- Inline SVG with separate electrical and optical domains.
- A plain-language callout explaining "电信号像城市道路上的车流，光信号像高速铁路上的列车".

Expected: Later component sections can refer back to this mental model.

### Task 4: Write Component Deep-Dive Sections

**Files:**
- Modify: `reports/ai-cabinet-optical-communication/index.html`

- [ ] **Step 1: Fill the optical module teardown section**

Add:

- Exploded module schematic with DSP, driver, TIA, laser/modulator/PIC, PD, FAU, MPO/LC, PCB, shell, heat path, MCU.
- Bill-of-materials table with columns: component, function, principle, barrier, representative suppliers/categories, investor watch point.
- Discussion of form factors such as OSFP and QSFP-DD using public MSA references.

Expected: The report contains a practical optical module teardown that can later become several PPT pages.

- [ ] **Step 2: Fill the optical chip section**

Add:

- Laser basics and modulation basics.
- EML explanation.
- DML background.
- CW laser explanation.
- Silicon photonics PIC explanation.
- Photodiode explanation.
- Comparison table: EML, DML, CW laser plus external modulator, silicon photonics PIC.
- Inline SVG showing EML versus CW plus silicon-photonics modulator.

Expected: Readers can distinguish "light source", "modulator", "silicon photonics platform", and "detector".

- [ ] **Step 3: Fill the DSP section**

Add:

- PAM4 explanation.
- Equalization, CDR, FEC, gearbox/lane mapping.
- Why DSP is valuable and why it consumes power.
- DSP versus LPO comparison.
- Inline SVG processing pipeline and simple PAM4 level diagram.

Expected: Readers understand why DSP is expensive and why removing it is not trivial.

- [ ] **Step 4: Fill the passive components section**

Add:

- MPO and LC connector explanation.
- FAU explanation and coupling tolerance.
- Insertion loss, return loss, alignment, thermal stability.
- AWG, lenses, isolators, splitters, filters.
- Inline SVG showing fiber array alignment into a PIC or optical engine.

Expected: The report explains why "small" passive parts can still have high process barriers.

### Task 5: Write System, Roadmap, Industry Chain, And Case Sections

**Files:**
- Modify: `reports/ai-cabinet-optical-communication/index.html`

- [ ] **Step 1: Fill the switches and network architecture section**

Add:

- Switch ASIC, SerDes, radix, buffering, packet forwarding basics.
- 51.2T/102.4T style capacity examples, marked as public roadmap/product examples.
- Leaf-spine and rail-optimized network intuition.
- Inline SVG leaf-spine diagram.

Expected: Readers can connect switch generations to optical module demand.

- [ ] **Step 2: Fill the technology roadmap section**

Add:

- 400G, 800G, 1.6T, 3.2T roadmap table.
- EML versus silicon photonics comparison.
- Pluggable versus CPO/NPO comparison.
- DSP versus LPO comparison.
- Short-reach versus longer-reach concept table.

Expected: The major route debates are organized in one section.

- [ ] **Step 3: Fill the industry chain map section**

Add:

- Upstream, midstream, downstream map.
- Table covering DSP/switch ASIC, lasers, modulators, silicon photonics, PD/TIA, FAU/MPO/passives, optical modules, switches, cloud customers.
- Columns: product, role, value driver, barrier, representative companies, tracking indicators, risks.

Expected: Investors can map product categories to value pools and company examples.

- [ ] **Step 4: Fill the case-study section**

Add concise case blocks:

- NVIDIA ecosystem and AI networking demand.
- Broadcom/Marvell as switch ASIC/DSP/SerDes examples.
- Coherent/Lumentum as lasers and optical component examples.
- Arista/Cisco as switch platform examples.
- Innolight/Eoptolink/TFC/Accelink/Huagong Tech style China-linked examples based on public materials.

Expected: Each case explains where the company sits in the chain and what investors should track.

- [ ] **Step 5: Fill tracking, risk, glossary, and references**

Add:

- Investor dashboard table.
- Myth versus reality table.
- Glossary for all acronyms listed in the spec.
- References list with source names and URLs gathered in Task 1.

Expected: The report is usable as a reference artifact after first reading.

### Task 6: Visual Polish, Responsiveness, And Verification

**Files:**
- Modify: `reports/ai-cabinet-optical-communication/index.html`

- [ ] **Step 1: Check for visual and mobile layout issues**

Run:

```powershell
Start-Process -FilePath (Resolve-Path 'reports\ai-cabinet-optical-communication\index.html')
```

Expected:

- Desktop: sticky left navigation, readable line length, no overlapping diagrams or tables.
- Mobile/narrow width: navigation stacks above content, tables and diagrams scroll horizontally where needed.

- [ ] **Step 2: Run a text quality scan**

Run:

```powershell
Select-String -Path 'reports\ai-cabinet-optical-communication\index.html' -Pattern 'TBD','TODO','待补','xxx','占位','lorem' -CaseSensitive:$false
```

Expected: No matches.

- [ ] **Step 3: Run a source-link sanity scan**

Run:

```powershell
Select-String -Path 'reports\ai-cabinet-optical-communication\index.html' -Pattern 'https?://'
```

Expected: The command prints multiple public source links in the references section.

- [ ] **Step 4: Run git status and review the diff**

Run:

```powershell
git status --short -- 'reports/ai-cabinet-optical-communication/index.html'
git diff -- 'reports/ai-cabinet-optical-communication/index.html'
```

Expected: Only the new HTML report file is shown for this deliverable.

- [ ] **Step 5: Commit the HTML report**

Run:

```powershell
git add -- 'reports/ai-cabinet-optical-communication/index.html'
git commit -m 'Add AI optical communication HTML report' -- 'reports/ai-cabinet-optical-communication/index.html'
```

Expected: Git creates a commit containing only the HTML report.

## Self-Review

Spec coverage:

- Executive summary: Task 3 Step 1.
- AI optics demand: Task 3 Step 2.
- One-bit journey: Task 3 Step 3.
- Optical module teardown: Task 4 Step 1.
- Optical chips EML/CW/silicon photonics: Task 4 Step 2.
- DSP: Task 4 Step 3.
- MPO/FAU/passives: Task 4 Step 4.
- Switches/network architecture: Task 5 Step 1.
- Technology roadmap: Task 5 Step 2.
- Industry-chain map: Task 5 Step 3.
- Company/product cases: Task 5 Step 4.
- Investor tracking, risk, glossary, references: Task 5 Step 5.
- HTML responsiveness and verification: Task 6.

Placeholder scan:

- The plan contains no unfinished content markers intended for the final report.
- The only future-oriented items are explicit task steps, not report placeholders.

Type and naming consistency:

- The deliverable path is consistently `reports/ai-cabinet-optical-communication/index.html`.
- Section anchors in the scaffold match the report navigation and task references.
