# Projects

Source: https://saieeshward.github.io/projects.html

Things I've built, newest first. Most link to code, a report or a live demo.

## Recent projects

### Solkeeper - Mars Outpost Game

*Live*

A 3D browser game **built in two days**. Keep a Mars outpost alive for five sols on real Jezero crater terrain, and drive out to the machines NASA left behind. Built with yjay and ghostnet.

The rovers are **3D meshes generated from NASA photos** and scaled to NASA's published dimensions. The ground streams from a 1.8 GB NASA/USGS elevation map, of which the browser fetches about 6 MB. The Earth to Mars signal delay is computed from planet positions and matches NASA JPL Horizons. Every fact on screen names its NASA source.

year: 2026 · status: live · stack: three.js

three.js, WebGL, 3D Meshes, NASA Data, Geospatial, Game Design

[Play](https://randoms.games/mars/outpost/)

### seanc-has - Fixes Shuffled Transcripts

*Live*

Transcription tools often read straight across two-column pages and shuffle the lines. My MSc dissertation puts them back: **66x less reading-order error** than plain top-to-bottom reading, over 16 two-column test pages.

The layout engine reads PAGE XML from tools like Transkribus, finds the columns with one of four strategies, and writes the corrected order back. The average line went from 22.49 places out of order to 0.34 (Average Relative Distance). **seanc-has** is the app around it: a desktop and browser tool for checking, correcting and exporting transcripts, tested with five historians and archivists. The test pages draw on the Virtual Record Treasury of Ireland. The dissertation is “Improvement of Image to Transcription Process for Documents”, Trinity College Dublin.

year: 2026 · status: shipped · stack: python

Python, Layout Analysis, OCR / HTR, PAGE XML, Human-in-the-Loop

[Live Tool](https://saieeshward.github.io/seanc-has/) · [PDF](https://saieeshward.github.io/assets/reports/image-to-transcription-dissertation.pdf) · [Code](https://github.com/saieeshward/Disseration)

### CLAN - Agent Handoff Format

An open file format that lets one AI agent **hand work to another** with the task, decisions and history intact. Backed by a **€10,000 Enterprise Ireland Innovation Voucher**. Built with Shreyansh Soni.

A **.clan** file is a ZIP that carries the task spec, the decision history and a record of who changed what, so a fresh agent can carry on without a briefing. It comes with a Rust CLI and SDK, and works with any model or framework.

year: 2026 · status: active · stack: rust

Rust, AI Agents, Multi-Agent, File Format, CLI

[Website](https://saieeshward.github.io/clan/) · [GitHub](https://github.com/saieeshward/clan)

### Chika - Smart Comic Reader

An Android comic reader that takes you through a page **panel by panel**, instead of pinching and zooming around it. **2,900+ APK downloads**. Built with Shreyansh Soni.

A **YOLO model on the phone** finds the panels and speech balloons, so it works fully offline. Reads CBZ, CBR and RAR5. An iOS version is coming soon to the App Store.

year: 2026 · status: active · stack: kotlin

Kotlin, Android, On-Device ML, YOLO, Computer Vision

[Download](https://saieeshward.github.io/chika.html) · [Website](https://batunii.github.io/chika/) · [GitHub](https://github.com/batunii/chika)

### VITT - Very Interesting Transaction Tracking

*In Progress*

An expense tracker for people with money in **more than one currency**. No server and no bank logins: your data lives in a **Google Sheet you own**.

Each currency keeps its own balance instead of being blended into one total. An append-only event log means offline edits merge cleanly. Open source, with Android and iOS from one Kotlin Multiplatform codebase.

year: 2026 · status: active · stack: kotlin

Kotlin Multiplatform, Compose, Offline-First, Google Sheets API, Android, iOS

[Website](https://saieeshward.github.io/vitt/) · [GitHub](https://github.com/saieeshward/vitt)

### Shellock CLI

A command-line tool that sets up development environments, including projects with several modules. It **writes a plan file before it acts**, and can roll back.

year: 2026 · status: shipped

CLI, Developer Tooling, Automation

[GitHub](https://github.com/saieeshward/Shellock) · [Report](https://saieeshward.github.io/assets/reports/shellock-outline.pdf)

## Earlier projects

### Spotify Audio Feature Viz

An interactive dashboard of **114,000+ Spotify tracks**. “Mood maps” plot how positive a track sounds against its energy. Select an area in one chart and the others follow.

year: 2025 · status: shipped · stack: python

Python, Altair, Data Visualization, Pandas

[Open the dashboard](https://saieeshward.github.io/assets/reports/spotify-viz-interactive.html) · [Report](https://saieeshward.github.io/assets/reports/spotify-viz-report.pdf)

### Transformers from Scratch

GPT-style transformers written from scratch in PyTorch, down to the embeddings and multi-head attention. The 6.3M-parameter arithmetic model gets **about 75% of held-out arithmetic problems exactly right**. A second model does Boolean logic.

year: 2025 · status: shipped · stack: pytorch

PyTorch, NLP, Transformers, Deep Learning

[Report](https://saieeshward.github.io/assets/reports/transformers-report.pdf)

### Lucene Search Engine

A search engine in Java on Apache Lucene 9.9. Running several rewrites of each query and fusing the rankings lifted mean average precision by **38.6%** over a BM25 baseline (0.2652 to 0.3676, TREC evaluation). Built in a team of four.

year: 2025 · status: shipped · stack: java

Java, Lucene, Information Retrieval, TREC

[Report](https://saieeshward.github.io/assets/reports/lucene-ir-report.pdf)

### ShutterBoxd - Movie Knowledge Graph

Movie knowledge graph built from IMDb and Letterboxd data. RML maps the raw data into the graph, SHACL checks it, and SPARQL queries it. Made with Protégé and GraphDB.

year: 2025 · status: shipped · stack: sparql

Protégé, RML, SHACL, Knowledge Graphs, Semantic Web

[Report](https://saieeshward.github.io/assets/reports/shutterBoxd_25338829.pdf)

### Fencer-PRO Innovation Pitch

Group research pitch for fencing performance tech, covering motion capture, real-time feedback and market sizing.

year: 2025 · status: shipped

Research, Ideation, Product Discovery

[Report](https://saieeshward.github.io/assets/reports/fencer-pro-report.pdf) · [Pitch Deck](https://saieeshward.github.io/assets/reports/fencer-pro-presentation.pptx)

### Heart Murmur Detection

Classifiers that sort heart sounds into five classes: normal, plus four valve conditions. Built with IIT Madras during my Virginia Tech India internship, for a **digital stethoscope** aimed at low-cost screening.

Trained on a public dataset of 1,000 recordings, using MFCC and wavelet features with SVM, KNN and DNN models.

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

A forecasting model that combines ARIMA, Echo State Networks and LSTM, tested on Brent oil, gold and sunspot data. First-author IEEE paper.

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

Tells whale, dolphin and porpoise species apart by their calls in underwater recordings, using CNNs, CRNNs and SoundNet. **First-author IEEE paper**, with an Indian patent application filed.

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
