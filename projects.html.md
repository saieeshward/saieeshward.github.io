# Projects

Source: https://saieeshward.github.io/projects.html

Four I'd show you first, then [the other 17](https://saieeshward.github.io/projects.html#more). Most link to code, a report or a live demo.

## Selected work

### Napkin - Agency Platform

Napkin is an Irish AI creative studio. Its agency platform turns a client brief into research, a structured brief, a pitch deck and a production plan. Agents do the drafting, and **people approve every step**. Built with the Napkin team.

This is the high-level version. It leaves out client names, internal details and screenshots.

year: now · status: active

AI Agents, RAG, Evals, Prompt Caching, Human-in-the-Loop

[More Napkin results](https://saieeshward.github.io/experience.html)

- **The problem:** Client briefs arrive loose, and four pieces of work have to come out of each one. If agents draft them, people need a way to check them.
- **Key decision:** Nothing passes on trust. A pitch deck stops at three gates, and a person signs off at each. A brief cites a source for every claim. Client data reaches a model only if an allow-list says so.
- **What went wrong:** On one step, a cheaper model dropped about 75% of the facts. Side-by-side tests showed it, so the stronger model stayed.
- **Result:** The redesigned Deck Maker has shipped. The model price per token is down by about 60%, and 53 automated end-to-end tests cover the per-client workspaces. There is no figure here for usage or time saved, so I claim neither.

### seanc-has - Fixes Shuffled Transcripts

Transcription tools often read straight across two-column pages and shuffle the lines. My MSc dissertation puts them back, with no training data and no GPU: **66x less reading-order error** than plain top-to-bottom reading, over 16 two-column test pages.

year: 2026 · status: live

Python, Layout Analysis, OCR / HTR, PAGE XML, Human-in-the-Loop

[Try the tool](https://saieeshward.github.io/seanc-has/) · [Read the dissertation](https://saieeshward.github.io/assets/reports/image-to-transcription-dissertation.pdf) · [GitHub](https://github.com/saieeshward/Dissertation)

- **The problem:** Every line is there, in the wrong order. There were no labelled pages to train on, no GPU to count on, and the people using it would be historians and archivists, not engineers.
- **Key decision:** Keep a person in the loop, because a wrong fix that nobody notices becomes the record. The engine has four ways to find the columns, and you can switch between them on screen.
- **What went wrong:** My first scores. The source files had the same mistake in their own line order, so broken output came out near perfect. I checked every test page by eye and built a new reference.
- **Result:** The average line went from 22.49 places out of order to 0.34. Five historians and archivists tested the tool: four finished both tasks fully, and three would consider using it in their own work.

It reads PAGE XML from tools like Transkribus, on the desktop or in the browser. Error is measured as Average Relative Distance. The test pages draw on the Virtual Record Treasury of Ireland. Full title: “Improvement of Image to Transcription Process for Documents”, Trinity College Dublin.

### CLAN - Agent Handoff Format

An open file format that lets one AI agent **hand work to another** with the task, decisions and history intact. It comes with a spec, a Rust SDK, a CLI and a desktop viewer. Backed by a **€10,000 Enterprise Ireland Innovation Voucher**. Built with Shreyansh Soni.

year: 2026 · status: active

Rust, AI Agents, Multi-Agent, File Format, CLI

[Website](https://saieeshward.github.io/clan/) · [GitHub](https://github.com/saieeshward/clan)

- **The problem:** An agent's work lives in memory, or in a database tied to one framework. Hand it to another model, tool or team and you are starting over.
- **Key decision:** Fix the file, not the runtime. A **.clan** file is an ordinary ZIP with the task, the decisions so far and a page people can read. By default, the CLI rejects a change that does not say who made it and what they did.
- **Result:** Our tests ran 258 agents, with and without CLAN, and [the scorecard](https://saieeshward.github.io/clan/#benchmarks) lists the misses too. When four agents wrote to the same fields, plain files kept only the last answer. CLAN **kept all four and flagged every conflict**.
- **Where it loses:** On short chains, three handoffs or so, it is overhead with no payoff. And the history is only as honest as the agents writing it.

### Chika - Smart Comic Reader

A comic reader for iPhone and Android that takes you through a page **panel by panel**, instead of pinching and zooming around it. **2,900+ APK downloads**. On the [App Store](https://apps.apple.com/app/id6839192163) for iPhone. Built with Shreyansh Soni.

year: 2026 · status: active

Kotlin, Swift, Android, iOS, On-Device ML, YOLO, Computer Vision

[Download](https://saieeshward.github.io/chika.html) · [Website](https://batunii.github.io/chika/) · [GitHub](https://github.com/batunii/chika)

- **Key decision:** Everything runs on the phone. A YOLO model finds the panels and speech balloons there, so it works fully offline. If it finds nothing on a page, you get the whole page.
- **One core, two phones:** The iPhone app is written in Swift, on the same Kotlin core and with the same model as the Android app, so both find and order the panels the same way.
- **What went wrong:** An early iPhone build fed the model every page upside down. The count of panels was right, but every box came back mirrored, so the reader zoomed in on the wrong parts of the page.

## More Projects

### Solkeeper - Mars Outpost Game

*Live*

A 3D browser game **built in two days**. Keep a Mars outpost alive for five sols on real Jezero crater terrain, and drive out to scan the machines NASA left behind. Built with yjay and ghostnet.

The rovers are 3D meshes generated from NASA photos and scaled to NASA's published dimensions. The airlock hatches, the astronaut, the weather and the dusk are animated. The ground streams from a 1.8 GB NASA/USGS elevation map, of which the browser fetches about 6 MB.

The Earth to Mars signal delay is computed from planet positions and matches NASA JPL Horizons. Every fact on screen names its NASA source.

year: 2026 · status: live

three.js, WebGL, 3D Meshes, NASA Data, Geospatial, Game Design

[Play](https://randoms.games/mars/outpost/)

### VITT - Very Interesting Transaction Tracking

*In Progress*

An expense tracker for people with money in **more than one currency**. No server and no bank logins: your data lives in a **Google Sheet you own**. Feature-complete for 1.0, with **881 automated tests**, and not in the stores yet. Built with Shreyansh Soni.

Each currency keeps its own balance instead of being blended into one total. The app only ever adds to its log, so two phones, or one that spent a week offline, merge without losing anything. Open source, with Android and iOS from one Kotlin Multiplatform codebase.

year: 2026 · status: active

Kotlin Multiplatform, Compose, Offline-First, Google Sheets API, Android, iOS

[Website](https://saieeshward.github.io/vitt/) · [GitHub](https://github.com/saieeshward/vitt)

### Shellock CLI

A command-line tool that sets up Python and Node projects from a plain-English description. It writes a plan file, **runs nothing until you approve it**, and can roll back. Team project at Trinity.

A language model can draft the plan, but it never runs anything: every command is checked against an allow-list and shown to you first. With no model and no internet, it falls back to templates. When a setup fails, it checks the system and a list of known errors before it asks a model.

year: 2026 · status: shipped

Python, CLI, Developer Tooling, Automation

[GitHub](https://github.com/saieeshward/Shellock) · [Report](https://saieeshward.github.io/assets/reports/shellock-outline.pdf)

## Earlier projects

### Transformers from Scratch

Small GPT-style transformers I trained from scratch in PyTorch to do arithmetic and Boolean logic. The 6.3M-parameter arithmetic model gets **about 75% of held-out problems exactly right**.

I generated 20,000 problems, 5,000 for each operation, trained three model sizes, and scored each operation on its own. That shows where it breaks: about 86% right on addition, but 54% on multiplication.

year: 2025 · status: shipped

PyTorch, NLP, Transformers, Deep Learning

[Report](https://saieeshward.github.io/assets/reports/transformers-report.pdf)

### Spotify Audio Feature Viz

An interactive dashboard for exploring a dataset of **114,000 Spotify tracks** by mood instead of genre. Select an area in one chart and the others follow in **under a tenth of a second**.

The “mood map” plots how positive a track sounds against its energy. Drawing every track took over a second and buried the small genres, so I sampled 1,500 from each of ten. Now it is quick, and every genre can be seen. One finding: the sad corner of the map mixes rock, country and pop.

year: 2025 · status: shipped

Python, Altair, Data Visualization, Pandas

[Open the dashboard](https://saieeshward.github.io/assets/reports/spotify-viz-interactive.html) · [Report](https://saieeshward.github.io/assets/reports/spotify-viz-report.pdf)

### Lucene Search Engine

A search engine in Java on Apache Lucene 9.9 that runs each search five ways and fuses the rankings. Mean average precision rose **38.6%** over a BM25 baseline. Built in a team of four.

The final system expands each version of the search with words from its own best results, then fuses the five rankings by weight. Mean average precision went from 0.2652 to 0.3676 (TREC evaluation). On average, 10.7 of the first 20 results are relevant.

year: 2025 · status: shipped

Java, Lucene, Information Retrieval, TREC

[Report](https://saieeshward.github.io/assets/reports/lucene-ir-report.pdf)

### ShutterBoxd - Movie Knowledge Graph

A movie knowledge graph I built from IMDb and Letterboxd data. It can answer which films share a genre with Inception, or which genres beat the average rating.

I designed the model (10 classes), mapped the CSV files into it with RML, checked the result with SHACL rules, and wrote the SPARQL queries. It starts from IMDb's top 1,000 films. Made with Protégé and GraphDB.

year: 2025 · status: shipped

Protégé, SPARQL, RML, SHACL, Knowledge Graphs, Semantic Web

[Report](https://saieeshward.github.io/assets/reports/shutterBoxd_25338829.pdf)

### Fencer-PRO Innovation Pitch

Research pitch for fencing performance tech: motion capture, real-time feedback and market sizing. The report covers the product idea, the evidence behind it and the value propositions. Group of six.

year: 2025 · status: shipped

Research, Ideation, Product Discovery

[Report](https://saieeshward.github.io/assets/reports/fencer-pro-report.pdf) · [Pitch Deck](https://saieeshward.github.io/assets/reports/fencer-pro-presentation.pptx)

### Heart Murmur Detection

Classifiers built with IIT Madras during my Virginia Tech India internship. They listen to a heart and tell if it is normal or has one of **four valve conditions**. The goal: low-cost screening with a digital stethoscope.

Three kinds of model (SVM, KNN and a deep neural network) were each trained on three sets of sound features: MFCC, wavelets, and both together. The data is 1,000 public recordings, 200 for each class.

year: 2025 · status: private

Deep Learning, Audio Classification, Healthcare, Python

Private

### Is It Legal To

A legal guidance platform I co-founded. We built its AI backend: an ingestion pipeline over Indian statutes and judgments, plus retrieval and **LLM summaries that cite their sources**.

year: 2025 · status: archived

RAG, LLMs, LegalTech, Data Pipelines

[Website](https://syncwave.co.in)

### Hybrid Time Series Forecasting

*Published*

A forecasting model that blends ARIMA, Echo State Networks and LSTM, tested on Brent oil, gold and sunspot data. On gold prices, its average error was **27% below the best single model's**. First-author IEEE paper.

year: 2025 · status: published

ARIMA, LSTM, Echo State Networks, Time Series

[Read on IEEE](https://ieeexplore.ieee.org/abstract/document/11158940) · [View poster](https://saieeshward.github.io/assets/reports/hybrid-forecast-poster.pdf)

### Wav2Lip-HQ Inference

A lip-sync pipeline for dubbing video, built on **Wav2Lip-HQ**. Undergrad project.

year: 2024 · status: shipped

Python, PyTorch, Deep Learning, Video Processing

[GitHub](https://github.com/saieeshward/Wav2Lip-HQ-inference)

### Cetacean Species Detection

*Published*

Tells whale, dolphin and porpoise species apart by their calls in underwater recordings, using CNNs, CRNNs and SoundNet. It led to a **first-author IEEE paper** and an Indian patent application.

year: 2023 · status: published

CNN, CRNN, SoundNet, Bioacoustics

[Read on IEEE](https://ieeexplore.ieee.org/abstract/document/10333321) · [Patent Filing](https://saieeshward.github.io/assets/reports/patent-specification.pdf)

### CRISP

Real-time GPS tracking for public buses. Built so students could tell when their bus was actually coming.

year: 2023 · status: shipped

GPS, Real-Time Tracking, UX Design

[GitHub](https://github.com/saieeshward/CRISP)

### VISU-NG Robot

A robot that talks back. It listens with speech-to-text and answers with text-to-speech, so it can hold a conversation.

year: 2022 · status: archived

TTS, STT, Human-Robot Interaction

Private

### V-SAT (1U CubeSat)

Payload for a 1U CubeSat that analyses the electromagnetic spectrum, with redundant systems.

year: 2022 · status: archived

CubeSat, EM Analysis, CAD Design

Private

### HackAP - Dance Floor Energy

A dance floor that generates electricity, with air-tight syringes and piezoelectric sensors under the tiles.

year: 2021 · status: archived

Hydraulics, Piezoelectric, Sustainable Energy

Private

## Let's Talk

Ask me how any of these was built, what broke, or what I'd do differently.

[saieeshwar03@gmail.com](mailto:saieeshwar03@gmail.com) · [Read my resume](https://saieeshward.github.io/assets/reports/Resume_Sai_Eeshwar_D.pdf)
