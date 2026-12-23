# Projects

Source: https://saieeshward.github.io/projects.html

Things I've built, newest first. Most link to code, a report or a live demo.

## Recent projects

### Solkeeper - Mars Outpost Game

*Live*

A 3D browser game **built in two days**. Keep a Mars outpost alive for five sols on real Jezero crater terrain, and drive out to the machines NASA left behind. Built with yjay and ghostnet. **My part:** the NASA rovers and the scan you run on them.

The rovers are **3D meshes generated from NASA photos** and scaled to NASA's published dimensions. I also animated the airlock hatches, the astronaut at work, the weather and the dusk. The ground streams from a 1.8 GB NASA/USGS elevation map, of which the browser fetches about 6 MB. The Earth to Mars signal delay is computed from planet positions and matches NASA JPL Horizons. Every fact on screen names its NASA source.

year: 2026 · status: live · stack: three.js

three.js, WebGL, 3D Meshes, NASA Data, Geospatial, Game Design

[Play](https://randoms.games/mars/outpost/)

### seanc-has - Fixes Shuffled Transcripts

*Live*

Transcription tools often read straight across two-column pages and shuffle the lines. My MSc dissertation puts them back, with no training data and no GPU: **66x less reading-order error** than plain top-to-bottom reading, over 16 two-column test pages.

I built a layout engine that reads PAGE XML from tools like Transkribus, finds the columns with one of four strategies, and writes the corrected order back. The average line went from 22.49 places out of order to 0.34 (Average Relative Distance). The source files had the same mistake in their own line order, so I checked every test page by eye and built a new reference to score against.

**seanc-has** is the app around the engine, for desktop and browser. Five historians and archivists tested it: four finished both tasks fully, and three would consider using it in their own work. The test pages draw on the Virtual Record Treasury of Ireland. The dissertation is “Improvement of Image to Transcription Process for Documents”, Trinity College Dublin.

year: 2026 · status: shipped · stack: python

Python, Layout Analysis, OCR / HTR, PAGE XML, Human-in-the-Loop

[Live Tool](https://saieeshward.github.io/seanc-has/) · [PDF](https://saieeshward.github.io/assets/reports/image-to-transcription-dissertation.pdf) · [Code](https://github.com/saieeshward/Disseration)

### CLAN - Agent Handoff Format

An open file format that lets one AI agent **hand work to another** with the task, decisions and history intact. Backed by a **€10,000 Enterprise Ireland Innovation Voucher**. Built with Shreyansh Soni. **My part:** the original spec, Rust SDK, CLI and desktop viewer.

A **.clan** file is a ZIP that carries the task spec, the decision history and a record of who changed what, so a fresh agent can carry on without a briefing, on any model or framework.

Shreyansh added parallel work: fork, merge and conflict reports. Our tests ran 258 agents, with and without CLAN. When four agents wrote to the same fields, plain files kept only the last answer. CLAN **kept all four and flagged every conflict**.

year: 2026 · status: active · stack: rust

Rust, AI Agents, Multi-Agent, File Format, CLI

[Website](https://saieeshward.github.io/clan/) · [GitHub](https://github.com/saieeshward/clan)

### Chika - Smart Comic Reader

An Android comic reader that takes you through a page **panel by panel**, instead of pinching and zooming around it. **2,900+ APK downloads**. Built with Shreyansh Soni. **My part:** the iPhone version, coming soon, and moving the reading logic into a core both apps share.

A **YOLO model on the phone** finds the panels and speech balloons, so it works fully offline. The iPhone app is written in Swift on a shared Kotlin core and runs the same model, so both phones find and order the panels the same way. It is on its way to the App Store. Reads CBZ, CBR and RAR5.

year: 2026 · status: active · stack: kotlin

Kotlin, Android, On-Device ML, YOLO, Computer Vision

[Download](https://saieeshward.github.io/chika.html) · [Website](https://batunii.github.io/chika/) · [GitHub](https://github.com/batunii/chika)

### VITT - Very Interesting Transaction Tracking

*In Progress*

An expense tracker for people with money in **more than one currency**. No server and no bank logins: your data lives in a **Google Sheet you own**. Built with Shreyansh Soni.

Each currency keeps its own balance instead of being blended into one total. The app only ever adds to its log, so two phones, or one that spent a week offline, merge without losing anything. Open source, with Android and iOS from one Kotlin Multiplatform codebase and **881 automated tests**. The code is feature-complete for 1.0, and the app is not in the stores yet.

year: 2026 · status: active · stack: kotlin

Kotlin Multiplatform, Compose, Offline-First, Google Sheets API, Android, iOS

[Website](https://saieeshward.github.io/vitt/) · [GitHub](https://github.com/saieeshward/vitt)

### Shellock CLI

A command-line tool that sets up Python and Node projects from a plain-English description. It writes a plan file, **runs nothing until you approve it**, and can roll back. Team project at Trinity.

A language model can draft the plan, but it never runs anything: every command is checked against an allow-list and shown to you first. With no model and no internet, it falls back to templates. When a setup fails, it checks the system and a list of known errors before it asks a model.

year: 2026 · status: shipped

CLI, Developer Tooling, Automation

[GitHub](https://github.com/saieeshward/Shellock) · [Report](https://saieeshward.github.io/assets/reports/shellock-outline.pdf)

## Earlier projects

### Spotify Audio Feature Viz

An interactive dashboard for exploring a dataset of **114,000 Spotify tracks** by mood instead of genre. Select an area in one chart and the others follow.

The “mood map” plots how positive a track sounds against its energy. Drawing every track took over a second and buried the small genres, so I sampled 1,500 from each of ten. The charts now respond in **under a tenth of a second**, and every genre can be seen. One finding: the sad corner of the map mixes rock, country and pop.

year: 2025 · status: shipped · stack: python

Python, Altair, Data Visualization, Pandas

[Open the dashboard](https://saieeshward.github.io/assets/reports/spotify-viz-interactive.html) · [Report](https://saieeshward.github.io/assets/reports/spotify-viz-report.pdf)

### Transformers from Scratch

Small GPT-style transformers I trained from scratch in PyTorch to do arithmetic and Boolean logic. The 6.3M-parameter arithmetic model gets **about 75% of held-out problems exactly right**.

I generated 20,000 problems, 5,000 for each operation, trained three model sizes, and scored each operation on its own. That shows where it breaks: about 86% right on addition, but 54% on multiplication.

year: 2025 · status: shipped · stack: pytorch

PyTorch, NLP, Transformers, Deep Learning

[Report](https://saieeshward.github.io/assets/reports/transformers-report.pdf)

### Lucene Search Engine

A search engine in Java on Apache Lucene 9.9 that runs each search five ways and fuses the rankings. Mean average precision rose **38.6%** over a BM25 baseline. Built in a team of four.

The final system expands each version of the search with words from its own best results, then fuses the five rankings by weight. Mean average precision went from 0.2652 to 0.3676 (TREC evaluation). On average, 10.7 of the first 20 results are relevant.

year: 2025 · status: shipped · stack: java

Java, Lucene, Information Retrieval, TREC

[Report](https://saieeshward.github.io/assets/reports/lucene-ir-report.pdf)

### ShutterBoxd - Movie Knowledge Graph

A movie knowledge graph I built from IMDb and Letterboxd data. It can answer which films share a genre with Inception, or which genres beat the average rating.

I designed the model (10 classes), mapped the CSV files into it with RML, checked the result with SHACL rules, and wrote the SPARQL queries. It starts from IMDb's top 1,000 films. Made with Protégé and GraphDB.

year: 2025 · status: shipped · stack: sparql

Protégé, RML, SHACL, Knowledge Graphs, Semantic Web

[Report](https://saieeshward.github.io/assets/reports/shutterBoxd_25338829.pdf)

### Fencer-PRO Innovation Pitch

Research pitch for fencing performance tech: motion capture, real-time feedback and market sizing. Group of six. **My part:** the product idea, the evidence behind it and the value propositions, with two teammates.

year: 2025 · status: shipped

Research, Ideation, Product Discovery

[Report](https://saieeshward.github.io/assets/reports/fencer-pro-report.pdf) · [Pitch Deck](https://saieeshward.github.io/assets/reports/fencer-pro-presentation.pptx)

### Heart Murmur Detection

Classifiers I built with IIT Madras during my Virginia Tech India internship. They listen to a heart and tell if it is normal or has one of **four valve conditions**. The goal: low-cost screening with a digital stethoscope.

I trained three kinds of model (SVM, KNN and a deep neural network) on three sets of sound features: MFCC, wavelets, and both together. The data is 1,000 public recordings, 200 for each class.

year: 2025 · status: private · stack: python

Deep Learning, Audio Classification, Healthcare, Python

Private

### Is It Legal To

A legal guidance platform I co-founded. I built the AI backend: an ingestion pipeline over Indian statutes and judgments, plus retrieval and **LLM summaries that cite their sources**.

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

year: 2024 · status: shipped · stack: pytorch

Python, PyTorch, Deep Learning, Video Processing

[GitHub](https://github.com/saieeshward/Wav2Lip-HQ-inference)

### Cetacean Species Detection

*Published*

Tells whale, dolphin and porpoise species apart by their calls in underwater recordings, using CNNs, CRNNs and SoundNet. It led to a **first-author IEEE paper** and an Indian patent application.

year: 2023 · status: published

CNN, CRNN, SoundNet, Bioacoustics

[IEEE Paper](https://ieeexplore.ieee.org/abstract/document/10333321) · [Patent Filing](https://saieeshward.github.io/assets/reports/patent-specification.pdf)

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
