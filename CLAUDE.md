# Portfolio Site - Reference / Lookup File

> Lookup catalog of the whole site. Update this whenever content or structure changes.

## Deploy
- **Live URL:** https://saieeshward.github.io
- **Repo:** https://github.com/saieeshward/saieeshward.github.io (branch `main`)
- **Hosting:** GitHub Pages (user site, served directly from `main`, static, no build step)
- Push to `main` = deploy.
- **After editing any page, run `python3 tools/build_agent_files.py`** and commit what it changes (see "Reachable by agents"). `--check` exits 1 if something is out of date, if a page uses an icon that `css/icons.css` does not have, or if a photo still carries camera metadata.
- **After editing css or js, bump `?v=`** on every page and in 404.html (all the same value).
- `_config.yml` keeps this file, `tools/` and `research-notes/` off the public site (they are still public in the repo) and stops GitHub Pages turning the `.html.md` copies into pages. Do not delete it.

## Owner / identity
- **Name:** Sai Eeshwar D - brand alias **"sheesh."** (note the accent dot)
- **Role:** AI Engineer at Napkin Studio, Dublin (exact title "AI Engineer"; no dates shown on site). Builds Napkin's agency platform with the team, the resume's own wording (startup, everyone works together; do not say "leads product"): a client brief goes in; research, a structured brief, a pitch deck and a production plan come out. Agents do the drafting, people approve every step. Do NOT describe it as an "operating system for ad agencies". Also ML Researcher. 2 IEEE publications, 1 Indian patent application (filed, not issued). (No "live product" claim: Is It Legal To is a website only.)
- **The one sentence:** "I build AI agents whose work people can check." It is what the site says he is good at, and the rest of the site is there to back it up. Used in the same words in the hero (`.hero-claim`), Home's description and share preview, the description of contact.html, the share previews of contact.html and experience.html, the notes in llms.txt and the console card. Change them together. Its second half, said through the work and not in the hero: he says where they fail ("What went wrong", "Where it loses", CLAN's scorecard).
- **Education:** MSc Computer Science (Intelligent Systems), Trinity College Dublin (Sep 2025 to Sep 2026), graduated with Distinction. Dissertation 72%, taught modules 62 to 83%.
- **Based:** Dublin, Ireland.
- **Email:** saieeshwar03@gmail.com
- **Socials:** GitHub `github.com/saieeshward` (all profile/social links: hero, contact, footer),  LinkedIn `linkedin.com/in/eeshward/`, X `x.com/d_eeshwar`, Medium `medium.com/@saieeshwar03`
- **GitHub accounts:** every GitHub link on the site uses `saieeshward`, except Chika (`batunii/chika`, Shreyansh Soni's). Older repos under `EESH-843` are not public, so nothing links to them.

## Research folder
- **The folder is `research-notes/`, not `research/`.** An entry in `_config.yml`'s exclude list also hides every file whose name starts with it, so excluding `research` returned 404 for research.html (24 Dec 2026). Never add an entry that is the start of a page's name.
- `research-notes/` holds public editions of research only: patterns, sources and the changes for this site. Anyone can read it on GitHub, so nothing goes in it that the site itself could not say: no criticism of named people's sites, no open questions about Napkin, nothing about job searching, no amounts of money. The full notes stay outside this repository.

## Tech stack
- Plain static HTML + Bootstrap (vendored in `vendor/bootstrap/`), jQuery.
- Fonts (Google Fonts): Poppins 500 to 800, Inter 400 to 600, JetBrains Mono 400/500/700; Playfair Display on the home page only (The Recipe). Use `var(--font-head)`, `var(--font-body)`, `var(--font-mono)`. The "Stand-in" faces at the top of style.css give system fonts the same proportions, so text does not jump when the web fonts arrive.
- Icons: `css/icons.css`, only the ones in use, drawn with CSS masks from Font Awesome Free 6.5.1 shapes. Markup is still `<i class="fas fa-check" aria-hidden="true"></i>`. To add one, follow the note at the top of that file. No icon font, no CDN.
- No framework, no bundler. Edit HTML/CSS/JS directly.

## File structure
```
index.html         Home (hero with receipts, the Napkin job, selected work, earlier jobs, research, skills, "The Recipe", contact block)
projects.html      Four case studies, then More Projects (filter tags, cards, Earlier work)
experience.html    Featured current role + work timeline, education, skills, certifications
research.html      Dissertation, publications, patent application, articles, dish turntable, video portfolio
contact.html       Contact card + social grid
chika.html         Chika download page (App Store for iPhone, APK for Android)
404.html           Not-found page (a kitchen docket: the missing address is "86'd"; root-relative paths; loads style.css + components.js for the theme)
robots.txt         Allows every crawler; names the AI ones (written by hand)
llms.txt, llms-full.txt, resume.json, sitemap.xml, *.html.md   GENERATED from the pages, do not edit by hand
tools/build_agent_files.py   Generates those, the JSON-LD in each page's head, and two blocks of the home page (the Selected Work cards, the skills with their proof)
_config.yml        What GitHub Pages leaves out (see Deploy)
research-notes/    Findings behind the site's wording (owner asked for them here, Dec 2026). Public in the repo, kept off the site by _config.yml
css/icons.css      The icons in use
css/style.css      All styling (single file)
js/components.js   Shared navbar + footer (getNavbar / getFooter), edit once, applies everywhere
js/main.js         Page scripts (navbar, project filter, dialogs, copy buttons)
js/neural-bg.js    Faint node-mesh canvas behind the home hero (index.html only; one still frame on phones)
js/scroll3d.js     Scroll progress (--p, 0 to 1) for the 3D scenes on index.html, chika.html and research.html
images/            Dish photos: IMG_*.JPG for the photo viewer, dishes/*.jpg (420 px squares) for the turntable; projects/*.webp thumbnails (800x450). New photos: turn upright, then strip all metadata
assets/            profile.jpg (og/twitter image, must stay a JPEG), profile.webp (home hero), contact.jpg and setup.jpg (not used on any page), favicon.svg, reports/ (PDFs, decks, interactive html)
vendor/            bootstrap, jquery
```

## Shared components (js/components.js)
- **Navbar:** `getNavbar('<activePage>')` where activePage ∈ home|projects|experience|research|contact. Pages array drives nav links. Brand = "sheesh.". Includes the Resume link to `assets/reports/Resume_Sai_Eeshwar_D.pdf`, a "Skip to content" link (every `<main id="main">` has `tabindex="-1"` for it) and `aria-current="page"`.
- **Footer:** `getFooter()`, auto year via `new Date().getFullYear()`, the email address, social icons (GitHub `saieeshward`, LinkedIn, X). Footer line: "Static HTML, no build step. AI agent? Start here." (links to /llms.txt).
- Every page calls these via `document.write(...)`.
- components.js also prints a "model card" easter egg to the devtools console on every page (includes `deployment: napkin studio`; intended use: the one sentence; training data: whale songs, heartbeats, handwriting, brunch orders; known limitations: listed in the case studies).

## Conventions
- **No em dashes or en dashes in text.** Use a spaced hyphen ` - ` for title/label separators (e.g. `Projects - Sai Eeshwar D`), commas/periods in prose. (Date ranges in timelines still use the `&ndash;` HTML entity, e.g. "Dec 2023 &ndash; May 2024"; that is intentional range typography.)
- **Accent dot:** headings end with `<span class="text-accent">.</span>` (the green dot). Keep this pattern.
- **Animations:** no entrance animations; motion is kept for the scroll scenes. A global `prefers-reduced-motion` block at the end of style.css freezes all animations/transitions; JS effects (neural-bg) must also check the media query and provide a static fallback. Nothing loops forever except the hero's node mesh.
- **Mono font:** `var(--font-mono)` (JetBrains Mono) is for small labels/metadata under ~0.9rem only (badges, tags, dates, `.card-meta`, `.skill-group-title`), never headings, nav, buttons, or body text.
- **`.card-meta` rows** on project cards use the keys `year / status` (values lowercase; the stack is in the tags); status vocabulary: `active | shipped | published | archived | private | live`. Must be a `<div>`, not a `<p>`: the generator reads every `<p>` in a card as its description.
- **Open Graph:** `og:image` and `twitter:image` must be absolute on every page: `https://saieeshward.github.io/assets/profile.jpg`.
- **Featured role card:** Napkin Studio is shown once, as `<div class="featured-role">` (label "Now", h3 "AI Engineer", `.featured-role-company` "Napkin Studio &middot; Dublin", descriptor, `ul.role-points` with results). On experience.html it sits directly above `.h-timeline-wrapper`, with six results, and is NOT repeated inside the timeline. On the home page it has a section of its own, "What I Do at Napkin", straight after the hero and before any project, with three results, a shorter descriptor (the hero has just said the rest), the kitchen line (`.pass-line`) and the `.pass` scene. Both cards link to the case study, `projects.html#napkin`. Keep it there: the current job comes before the side projects. Styles live in css/style.css.
- **Separators in prose:** no pipes `|`; use periods or `&middot;`.
- **External links:** always `target="_blank" rel="noopener noreferrer"`. Only the two download buttons on chika.html open in the same tab. A link inside a card's text is underlined.
- Separators in meta lines use `&middot;` (·).
- **Labels in sentence case.** Only the navbar is in capitals. Capitals turned "MSc" into "MSC" and "iOS" into "IOS".
- **Sizes:** no text under 12px (the drawings inside the 3D scenes are the exception), and everything you can tap is at least 44px high on phones and touch screens (the TOUCH block at the end of style.css; add new kinds of link or button there).
- **Links and buttons:** no arrows. Say what opens ("Read on IEEE", "Try the tool"), and use the same words for the same thing on every page. Hover styles only on things that open.
- **Contact block:** every page except contact.html ends with the same `.contact-cta-section`: one line for that page, the address as a mailto button, "Copy email", and one more link.
- **Pictures:** WebP at quality 80 for thumbnails (about 40% lighter than the JPEGs they replaced), with `width`, `height` and `loading="lazy"`.

## Projects page (projects.html)
Filter categories (data-category / data-filter): `ai`, `systems`, `creative`, `hardware` (+ `all`).
Badges: `badge-current` (In Progress), `badge-live` (Live), `badge-published` (Published). Subtitle: "Four I'd show you first, then the other 17. Most link to code, a report or a live demo." (change the number when you add a project, here and in the page's description).
**Two tiers.** The strongest four are case studies (`<article class="case" id="...">`): Napkin, seanc-has, CLAN, Chika, strongest first. Picture, lead, meta row, tags and links, then `<dl class="case-facts">` with three or four short facts, such as The problem, Key decision, What went wrong, Result. Nothing in them is hidden behind a button. Everything else is a `.project-item` card under "More Projects" (`id="more"`): the three from 2026 open, the rest in Earlier work, newest first. Keep it at three: six made the page a quarter longer on a phone. The filter covers these only.
**A case study says what was hard and what went wrong,** not only what worked. Every fact comes from a report, a README or the git history. Ask Sai before adding one.
**The Napkin case study is high level on purpose,** and says so in its second paragraph. Every fact in it must already be on experience.html or index.html; use no other source. No client names, internal details, screenshots, names of tools or models, amounts of money, dates, or who did which part. It has no figure for usage or time saved because there is none on the site, and it says that too: do not fill the gap without a real one from Sai. Its picture is a drawing (`.case-ticket`: what agents draft, what people check), so it is not a `.case-pic` and opens nothing.
Add-a-project template is in an HTML comment under the three open cards.
**Card text:** the first `<p>` is one or two sentences anyone can follow. More goes in one or two short `<p class="card-more">` after it: they show in the Details view (main.js adds the button and makes the card clickable) and in place when JavaScript is off. The first link is the main one; the picture opens it.
**Shared projects:** the first `<p>` ends with the plain partner credit, `Built with Shreyansh Soni.` (the generator reads the names after "Built with", so keep that a sentence of its own). Nothing about who did which part. See "Shared credit".
**Home:** Napkin has its own section, and the dissertation its own block in Selected Work (with the `.folio` scene). The other two case studies, CLAN and Chika, are copied under that as cards by the generator (picture, lead, tags, three links). Do not edit them in index.html.

Current projects (the table is newest first; the page order is under "Two tiers"):
| Project | Category | Status | Link |
|---|---|---|---|
| Napkin - Agency Platform (his current job; a case study only; the site gives no dates for it, so its year says `now`) | - | active | `experience.html` |
| Solkeeper - Mars Outpost Game (built in two days; do NOT mention the hackathon/Space Apps on the site (owner); browser three.js game; local source `~/Projects/DevTools/Developer/Hackathlone/junior-astronaut-mission-trainer`, private repo yjay18/junior-astronaut-mission-trainer) | creative | Live | https://randoms.games/mars/outpost/ |
| seanc-has - Fixes Shuffled Transcripts (the MSc dissertation and its app, 2026; official title "Improvement of Image to Transcription Process for Documents"; reading-order layout engine for multi-column PAGE XML, ARD 22.49 to 0.34) | ai | Live | live tool `seanc-has/`, `assets/reports/image-to-transcription-dissertation.pdf`, github.com/saieeshward/Dissertation |
| CLAN - Agent Handoff Format (Context and Live Agent Notation; Rust, MPL-2.0) | systems | - | github.com/saieeshward/clan |
| Chika - Smart Comic Reader (Android in Kotlin, iPhone in Swift, one shared Kotlin core, on-device YOLO; on the App Store since 2026-11-28) | ai | - | chika.html, https://apps.apple.com/app/id6839192163, github.com/batunii/chika |
| VITT - Very Interesting Transaction Tracking (multi-currency expense tracker; Kotlin Multiplatform, Apache-2.0; feature-complete for 1.0, not in the stores yet) | systems | In Progress | saieeshward.github.io/vitt/ + github.com/saieeshward/vitt |
| Shellock CLI (Python; team project for an MSc module) | systems | shipped | github.com/saieeshward/Shellock |
| Spotify Audio Feature Viz | creative | - | report on the site (repo not public) |
| Transformers from Scratch | ai | - | report on the site (repo not public) |
| Lucene Search Engine | systems | - | report on the site (repo not public) |
| ShutterBoxd - Movie Knowledge Graph | systems | - | report on the site (repo not public) |
| Fencer-PRO Innovation Pitch | creative | - | report on the site (repo not public) |
| Heart Murmur Detection | ai | - | private |
| Is It Legal To | ai | archived (website only; the tool is not live, so no Live badge or user claims) | syncwave.co.in |
| Hybrid Time Series Forecasting | ai | Published | IEEE 11158940 |
| Wav2Lip-HQ Inference (undergrad project, not GoWarm) | ai | - | github.com/saieeshward/Wav2Lip-HQ-inference |
| Cetacean Species Detection | ai | Published | IEEE 10333321 + patent |
| CRISP | systems | shipped (no Published badge) | github.com/saieeshward/CRISP |
| VISU-NG Robot | ai | - | private |
| V-SAT (1U CubeSat) | hardware | - | private |
| HackAP - Dance Floor Energy | hardware | - | private |

## Research / publications (research.html)
- **Patent application (filed, NOT issued/granted; never write "Issued"):** Application No. 202341063223, "A System and a Method for Classification of Marine Animal Species Using Deep Learning Techniques" (Indian Patent Office, filed Oct 6, 2023). Shown as "Application No. 202341063223 &middot; Filed Oct 6, 2023 &middot; Indian Patent Office".
- **IEEE CSITSS 2023:** Cetacean Family Species Detection (CRNN architecture, not RCNN). DOI 10.1109/CSITSS60515.2023.10333321
- **IEEE ICCTDC 2025:** Hybrid Time Series Forecasting with ARIMA, ESN, LSTM. DOI 10.1109/ICCTDC64446.2025.11158940
- **MSc Dissertation (TCD 2026, supervisor Declan O'Sullivan):** "Improvement of Image to Transcription Process for Documents". PDF at `assets/reports/image-to-transcription-dissertation.pdf`. Shown on research.html under its own "MSc Dissertation (Distinction)" label, not as a publication. First section on the page (newest first); the generator finds it by `id="dissertation"`. Card CTAs: "Read the dissertation (PDF)" and "Try the tool". NOT an LLM-vs-CNN study: it is a geometric reading-order engine (4 column-detection strategies) + seanc-has review app.
- **Article:** "Tithe" on Medium.
- Each paper has a one-line plain summary (`.pub-summary`), and the dissertation has three short ones. They also feed the agent files.
- Dish turntable (see 3D scenes), video portfolio (Google Drive embeds, DaVinci Resolve).

## Experience (experience.html / index.html)
Featured card, shown apart from the timeline (see "Featured role card"):
- **Napkin Studio** - AI Engineer, Dublin (current; no dates shown). Descriptor: "Napkin is an Irish AI creative studio. I build its agency platform with the team. A client brief goes in; research, a structured brief, a pitch deck and a production plan come out. Agents do the drafting, and people approve every step."
- Results on experience.html (all from the resume or supplied by the owner): Deck Maker (sourced market data, a person signs off at each of three gates), RAG brief generator, ~60% lower model price per token, quality over price (the 75% test), allow-list for confidential client data, per-client workspaces with 53 end-to-end tests.
- **Never publish an amount of money for Napkin** (owner, Dec 2026): no costs, spend, prices or budgets, in any currency, exact or rounded. That covers the pages, the agent files, meta tags, pictures, both resume PDFs, this file, commit messages and pull requests. Say what the work does and who checks it instead.

Timeline, newest first:
- Koffee & Kale - Sous Chef, Dublin (past tense, no dates shown; cooked there through the MSc)
- Virginia Tech India - ML Research Intern (Mar&ndash;May 2025), Chennai (heart murmur and valvular disease detection; no accuracy figures, the validation set was leaky)
- Syncwave Automation - Co-founder / Data Scientist (Jan&ndash;Sep 2025), "Is It Legal To"
- Freelance Video Editor - Early 2025 (DaVinci Resolve, short film for bob_2.3); no "(one-time)" or "Open to freelance work."
- GoWarm - Generative AI Intern (Oct 2024&ndash;Jan 2025), Hyderabad (CrewAI multi-agent lead qualification only. Wav2Lip-HQ was an UNDERGRAD project, not GoWarm work)
- OSCOWL & Co - AI Research Intern (Dec 2023&ndash;May 2024), Hyderabad. StreamLingo only (Whisper + Bark speech-to-speech translation; say it APPROXIMATES the speaker's voice, stock Bark has no true cloning), matching the internship letter. No image classification, no "95% voice fidelity".

## Education
- Trinity College Dublin - MSc CS (Intelligent Systems), Sep 2025 to Sep 2026, Distinction
- Vellore Institute of Technology - B.Tech CS (AI & ML), 2021 to 2025, CGPA 8.72
- National Public School, Bangalore - CBSE XII 92.4% / X 91.4%, 2015 to 2020

## Skills (added/changed)
Rust, TypeScript, React, Kotlin, Evals (alongside RAG), Agent Systems, On-Device ML, Product are listed in sensible groups. "Node.js CLI" is now "Node.js". The lists stay as they are (owner, Nov 23): add to them, do not cut them. Claude API, Vector Search, AWS and Docker came over from the public resume in Dec 2026.

**Four skills with their proof** (`dl.skill-proof`: evals, RAG, information retrieval, on-device ML) stand above the lists on Home and on experience.html. Each line names the work that shows the skill and links to it, in about 20 words at most. Written on experience.html, between `<!-- proof:start` and `<!-- proof:end -->`; the generator copies it to Home. A skill goes there only if the site already shows the work. One links to a card inside Earlier work (`projects.html#lucene`, an `id` on the card); `openForHash()` in main.js opens the section for such a link.

## Certifications
Kept: HACCP Food Safety, Postman API Fundamentals Student Expert. Removed: Joy of Computing using Python, Programming For Everybody (Python), Python Data Structures, the unnamed IBM Certification.

## Copy notes
- Hero: name, "AI Engineer at Napkin Studio, Dublin", the one sentence (`.hero-claim`, the largest text after his name), what it means at Napkin (`.hero-bio`, "our agents", so the team keeps its credit), "Before Napkin: ..." (`.hero-before`), "Write to me about ..." (`.hero-ask`, hidden on phones, where the contact block says it). The markup is in phone order; `.hero-grid` rearranges it on wide screens. The line that typed itself out ("> I build ...") is gone: the sentence says it once, and Fig. 1 shows the rest.
- **First screen, check after changing any of it:** on a 375 x 667 phone it must show the name, the role, the sentence, all three buttons and the first two receipts. In a 1440 x 790 window it must show everything, receipts included; a smaller hero for windows up to 840px high does that (`max-height: 840px` in style.css). Up to 700px high the "Write to me" line goes, as on phones.
- **Receipts** (home, under the hero): four results: three human checks, 66x, 2,900+, EUR 10,000. The Napkin one is the three checks ("checks", to echo the sentence above it), never a cost, and links to `projects.html#napkin`. The 66x keeps its baseline ("than plain top-to-bottom reading") in the receipt itself. Two lines of text each, or the first screen no longer fits. Each links to the exact place that shows its figure (`projects.html#seanc-has`, `projects.html#clan`, ...), so change both together. The papers and the patent application are in the "Before Napkin" line instead.
- Running gag, kept light: the figures are numbered Fig. 1 to 5 across the site, in page order. Facts first, joke second.
- **The kitchen** is said in words once per page at most. On Home it makes the argument, in the Napkin card: "In a kitchen, someone checks every plate before it goes out. I build AI agents the same way." What else is left of it there is a picture (the order slip in Fig. 1, the sample page in Fig. 3), the link to the food photos, and The Recipe, which is a format. Do not add another line about it to Home.
- Recipe: serves "Teams who ship"; currently "AI Engineer @ Napkin Studio"; closing "Plate it up: code on GitHub, papers on IEEE Xplore. Have someone check it before it goes out. Serve warm.", which picks up the argument again
- Contact page: "Currently" uses `fa-briefcase`; title "Get in Touch", subtitle "AI agents, how to test them, research on documents and archives, or just coffee in Dublin. Pick a channel.", and a Resume row. The hero's "Write to me about ..." and Let's Talk on Home name the same subjects, so change the three together.

## Nov 2026 rounds (history; the sections above and below win where they differ)
- **Latest Work (home)** was the first four cards of projects.html. Replaced by Selected Work in the portfolio pass, see "Projects page".
- **Syncwave / Is It Legal To** is deliberately de-emphasised: not on the home page, not in the bio, one short line on experience.html, card kept lower on projects.html. Do not add "live legal product" claims to the bio or meta tags.
- **Virtual Record Treasury of Ireland:** say only that the dissertation's test pages draw on it (that is the dissertation's wording). Do not call it a partner.
- **chika.html** is the download page for both phones: the App Store link for iPhone, and a pinned APK link for Android, `https://github.com/batunii/chika/releases/download/v0.2.2-beta/app-release.apk` (GitHub `releases/latest` points at an iOS tag, so it is pinned; bump the tag when a newer Android build ships). The markup is in phone order with the short card first, so neither download is far down on a phone; floats put them side by side on wide screens. Chika upstream is `batunii/chika` (another GitHub user, Shreyansh Soni); `saieeshward/chika` is only a fork. Website: https://batunii.github.io/chika/. GitHub reports 3,134 total release downloads (checked Nov 2026).
- **CLAN:** website https://saieeshward.github.io/clan/; backed by a EUR 10,000 Enterprise Ireland Innovation Voucher (stated by owner, unverified).
- **VITT:** public repo saieeshward/vitt, website https://saieeshward.github.io/vitt/.
- **Dissertation code:** github.com/saieeshward/Dissertation (renamed in Dec 2026; the old address, with a letter missing, redirects). Live tool is the `seanc-has/` folder of this site. No separate Pages site.
- **Home timeline** ("Before Napkin") shows only OSCOWL, GoWarm and Virginia Tech India; Koffee & Kale and Syncwave live on experience.html only. The freelance video entry moved to a "Side work" line under Creative skills. HACCP cert is Level 2.
- **Napkin card** includes the Deck Maker outcome line (supplied by owner; "client-by-client home" is worded as built, not shipped, because the source notes said it awaited approval).
- **Resume:** navbar links `assets/reports/Resume_Sai_Eeshwar_D.pdf`, a public version built from the Master (no phone number, no immigration status, no job-search line; Napkin entry has no dates). Do NOT publish `assets/reports/resumes/` (tailored private versions with phone number and work-authorisation/visa details; untracked on purpose). `assets/reports/resume.pdf` is an unlinked copy of it, for old links; update both together. On 24 and 25 Dec 2026 six passages were re-set in the two PDFs themselves, with the page's own fonts, because the source is not in this repo. Put the same wording in `resumes/src/general.py` before the next export, or the old wording comes back (bold as marked; the links stay as they are):
  - Profile: "I build AI agents whose work people can check. At **Napkin Studio** I build the agency platform with the team, where agents draft research, briefs and pitch decks and people approve every step. Before that, **two first-author IEEE papers**, a patent application, and an MSc with Distinction from **Trinity College Dublin**."
  - Pitch deck: "Shipped an AI pitch-deck generator that drafts a deck, with sourced market data and human review."
  - Client data: "Redesigned how confidential client data reaches AI models, replacing redaction with an explicit allow-list."
  - Dissertation, after the title: "(Python). Layout engine that cuts reading-order error **66x** against top-to-bottom reading (Average Relative Distance 22.49 to 0.34), on 16 two-column pages that draw on the Virtual Record Treasury of Ireland. Plus seanc-has, a review tool tested by five historians and archivists."
  - Chika, after the title: "(Kotlin, Swift, on-device YOLO). Offline reader for iPhone and Android that steps through comics panel by panel. Co-built with Shreyansh Soni; on the App Store, and **2,900+ Android APK downloads**."
  - Also built: "Shellock, a dev-environment setup CLI (Python)".
- **Dissertation PDF** replaced with the owner-supplied final version (125 pages, Aug 2026, supervisor Declan O'Sullivan), same path `assets/reports/image-to-transcription-dissertation.pdf`.
- **Co-author:** the credit "Built with Shreyansh Soni" appears on CLAN, Chika and VITT and on chika.html. Keep it when editing those. See "Shared credit".
- **Chika download stat:** site says "2,900+ APK downloads" (GitHub API, Nov 2026: APK 2,984, .aab 58, IPA 92, total 3,134). These are raw download counts, not users (1,998 are the v0.1.0 APK; all releases dated 2026-07-08). Dec 23 2026: APK 3,363. The site and the resume both say 2,900+; change them together. Do not imply user counts. **The figure is for the Android APK only:** keep the word APK next to it, and never word it so that it covers the iPhone app.
- **Round 3:** projects.html had the first 6 cards in the main grid and the rest inside a collapsed `<details class="earlier-work">`. Now four case studies, three open cards and 14 in Earlier work. Filter buttons open the Earlier work section when a category is chosen.
- **Chika on the App Store:** released 2026-11-28, https://apps.apple.com/app/id6839192163 (use this form, with no country in it). It is free, and listed as "Chika – Chitra Katha" (the site writes the name with a hyphen). About the iPhone app, say only what the site already says or what the listing's own description states: panel by panel, CBZ and CBR including RAR5, panels found on the device, nothing uploaded, works offline, free and open source. No ratings, download counts or iOS version. The unsigned IPA download and sideload steps were removed from chika.html.
- **Napkin cost figures** (60% per-call cost cut via Sonnet 5.5 + prompt caching, ~93% cache hits in testing, cheaper model dropped ~75% of facts so stronger model kept, 82% saving traded for quality) were supplied by the owner and confirmed OK to publish by Napkin. They are ratios: an amount of money is never published (see Experience). Since Round 5, don't name Sonnet 5.5 or say the default model was switched (owner's call); the 82% figure is dropped.
- **Lucene figures** keep four decimals on the site (0.2652 to 0.3676): the rounded ones give 38.9%, not the 38.6% in the report.
- **Average Relative Distance** is explained wherever it appears: how many places the average line sits from where it belongs.
- **Shellock:** shipped, but no one uses it yet; do not add usage or adoption claims.
- **Round 4 (recruiter review fixes):** removed 5 dead `EESH-843/...` GitHub buttons (spotify-viz, math-boolean-gpt, assignment-two-group-10, knowledge-graph, fencer-pro; repos not public). Shellock, CRISP and Wav2Lip now link to `saieeshward`. Poster file renamed `hybrid-forecast-poster.pdf` and labelled "View Poster". Typed strings no longer include "a Video Editor". Pages wrap content in `<main id="main">`; nav toggler, footer icons, filter buttons and the Drive iframe have accessible names. Koffee & Kale card shows "Part-time" in the date slot (not a date). Gallery photos resized to ~700px JPEGs. Footer says "Static HTML, no build step" (site still ships Bootstrap 4 beta + jQuery).
- **Virginia Tech India internship** was in collaboration with IIT Madras; stated on the resume, experience.html, the home timeline and the Heart Murmur card.

- **Round 5 (Nov 23 2026, resume alignment):** site copy now matches the one-page resume (`assets/reports/resumes/Sai_Eeshwar_D_Resume.pdf`, built by `resumes/src/general.py`). Napkin cost line no longer names Sonnet 5.5 or "moving the default"; it says prompt caching + per-step model selection, checked by manual side-by-side testing (Napkin infra is on AWS, Claude API, model-agnostic). "client-by-client home" is now "per-client workspaces", "checks" now "tests". Removed all undefined 87% / 95% metrics. Is It Legal To lost its Live badge and "real users" line. ARD is spelled out as Average Relative Distance. Protege is Protégé.
- **Round 6 (Nov 23 2026, owner-confirmed facts):** Napkin cost is a ~60% lower PER-TOKEN model price (not a measured per-call bill), ~93% cache figure is "in testing". Napkin role worded as building the studio OS with the team, not "lead product". Wav2Lip-HQ moved off GoWarm (undergrad project). OSCOWL title "AI Research Intern", StreamLingo only. Heart murmur: 5 classes (normal + 4 valve conditions) on the PUBLIC Yaseen et al. 2018 1,000-recording dataset (not collected by Sai), no accuracy. Syncwave title stays "Co-founder and Data Scientist". The Napkin award-library figures stay off the site and resume. Public resume `assets/reports/Resume_Sai_Eeshwar_D.pdf` is now built by `PUBLIC=1 python3 resumes/src/general.py` (A4, 10.2pt) then soffice (no phone, no job-search line, Napkin date "Present"); delete the intermediate .docx so it is not published.
- **Solkeeper (Nov 23 2026):** described as "built in two days", no hackathon or Space Apps mention (owner). Added as the newest card (top of projects.html, Live badge, link https://randoms.games/mars/outpost/, page title "Solkeeper"). Spotify Viz moved into Earlier work (now 14) to keep 6 cards in the main grid. Team credit: "Built with yjay and ghostnet" (owner-confirmed handles; keep it in the card's first paragraph). Any Space Apps result is unconfirmed; don't add one. It was a case study until 25 Dec 2026, when Napkin took a place; it is now the first card under More Projects, with every fact kept and the same address (`projects.html#solkeeper`). Portfolio only: Solkeeper is deliberately NOT on the resume.
- **Review (Nov 23 2026):** owner keeps the portfolio skills lists as they are (Go, Java, Distributed Systems, Evals stay; the resume differs on purpose). Wav2Lip card no longer claims "Productionised" or 30 FPS / 4K (unverified). Experience order (Virginia Tech above Syncwave) is fine as is. Contact social grid is 2x2; gallery photos have descriptive alt text.

## Shared credit (Dec 2026)
**Owner's rule: shared projects were built together, and the site does not divide the credit between people.** Name the partners in one plain line and stop there. No "My part", no "X added ...", and no "I built", "I wrote" or "my" for a part of a shared project. Keep the facts about the project and word them without a person ("The iPhone app is written in Swift ...") or with "we". This covers the cards, the case studies, the Details text, the home page, chika.html, experience.html and the notes in `tools/build_agent_files.py`. The resume says "Co-built with" in the same way.

Shared projects, and with whom:
| Project | Credit on the site |
|---|---|
| CLAN, Chika, VITT | "Built with Shreyansh Soni" (GitHub `batunii`) |
| Solkeeper | "Built with yjay and ghostnet" |
| Shellock | "Team project at Trinity" |
| Lucene Search Engine | "Built in a team of four" |
| Fencer-PRO | "Group of six" |
| Heart Murmur Detection | "with IIT Madras", during the Virginia Tech India internship |
| Is It Legal To (Syncwave) | "I co-founded", then "we" |
| Napkin's platform and its workspaces | "with the team", "our agents" in the hero, and "Built with the Napkin team" in the case study |

First person is right for Sai's own work: the dissertation and seanc-has, Transformers, Spotify, ShutterBoxd, and his results at Napkin and in the internships. The papers keep "first author" next to the full author list. Ask Sai before adding a partner credit to CRISP, Wav2Lip-HQ, VISU-NG, V-SAT or HackAP.

## Facts behind the project texts (Dec 2026)
Every role and project says what was built and what came of it. Never guess: ask Sai before adding a result for GoWarm or OSCOWL, or any new comparison or percentage.
- **CLAN:** a spec, a Rust SDK, a CLI and a desktop viewer (all in its repository). Test facts: 258 agents, with and without CLAN; four agents writing the same four fields. Use only those, no percentages. The case study links "the scorecard" (https://saieeshward.github.io/clan/#benchmarks), which shows the misses too. That page does not show the number 258 (CLAN's README does), so do not make the number the link.
- **Chika:** both phones share one Kotlin core for finding and ordering panels, and the iPhone app is written in Swift. The YOLO model is a ready-made one, so do not say it was trained for the app. The upside-down pages were in an early iPhone build, fixed on 2026-07-07, well before the App Store release, so keep the word "early".
- **VITT:** 881 `@Test` functions, run in CI (counted Dec 2026).
- **Shellock:** written in Python (Typer), and so is its tag; Node is one of the things it sets up. What it does was checked in its code: approval prompt, allow-list, rollback, templates, known errors.
- **Solkeeper:** rovers as 3D meshes made from NASA photos, a scan you run on them, and animated hatches, astronaut, weather and dusk.
- **Dissertation:** chapters 1, 5, 6 and 7. From the user study, use only: five historians and archivists, four finished both tasks fully, three would consider using it at work.
- **From the reports in `assets/reports/`:** Lucene, the final system's P@20 of 0.5360 (10.7 of the first 20); Transformers, 20,000 problems and 0.855 / 0.542 on addition / multiplication; Spotify, 1,500 tracks from each of 10 genres; ShutterBoxd, 10 classes; Fencer-PRO, the product idea, the evidence and the value propositions are its main sections; Forecasting, gold MAE 162.72 against 224.14 for the best single model (27% lower).
- **Heart sounds:** the experiment (three models, three feature sets, 200 recordings a class) is on the diagram on its card.

## Dec 2026: wording, 3D scroll scenes, personality
- **Wording pass** for recruiters: same facts, plainer sentences. "First author" is stated on both IEEE papers (author order, and the resume says so). "Patent" is now "patent application" everywhere. Lucene says "Built in a team of four" and Fencer-PRO says "Group of six" (both from their reports).
- **3D scenes** (`[data-scroll3d]`): `js/scroll3d.js` only sets `--p` from 0 to 1; all motion is CSS `calc()` on transform and opacity, under "SCROLL 3D SCENES" in style.css. Each scene's default `--p` in CSS is its best still picture, shown with no JS and under reduced motion. `data-from` / `data-to` = where the element's centre sits in the window (fraction of height) at the start and end. `data-intro` = start at 1 and ease open on load.
  1. `.strata` (home hero, Fig. 1): the portrait with four layers behind it, oldest at the back: whale songs 2023, heartbeats 2025, brunch orders (no date, on purpose), handwriting 2026. Opens on load, folds up as you scroll away. Its still picture is `--p: 0` (open).
  2. `.pass` (home, Napkin card, Fig. 2): order tickets swing down onto a kitchen pass, one per step of the platform, and each gets stamped "approved".
  3. `.folio` (home, Selected Work, Fig. 3): a made-up two-column page. Read across it is nonsense; it stands up, the line numbers flip and it reads down. The plain-language "about 22 places" / "a third of one" comes from the dissertation's own reading of ARD (section 6.3).
  4. `.comic` (chika.html, Fig. 4): a five-panel strip, drawn as inline SVG. Each panel is boxed, numbered and lifted in reading order.
  5. `.gallery-strip` (research.html, Fig. 5): twelve dishes on a turntable. Exactly 12 photos, 30 degrees each. Tabbing to a photo turns it to the front. main.js loads all twelve together as the board comes near, because Safari would otherwise leave gaps on it. Without JS or motion it is a row that scrolls sideways.
- **Testing 3D:** Playwright's WebKit screenshots flatten 3D on Linux; record video instead. Firefox does not split planes that cross, so keep layers that cross in separate elements (see the turntable's board). It also ignores a `calc()` without a unit in SVG properties such as `stroke-dashoffset`: multiply by `1px`.
- **Dialogs** (details, PDF viewer, photo viewer): `holdPage()` in main.js makes the rest of the page inert while one is open.
- **Footer theme button:** "Served in mint today. Send it back, try another colour" steps through SITE_THEMES. The local-only picker is unchanged.
- **No JavaScript:** each page has a `<noscript>` nav (the navbar and footer are written by JS), and the hero role is in the markup.
- `--text-muted` was lightened to #858585 so small text passes contrast on the dark cards.
- Keep the hero buttons: projects, resume, contact. No "Hello, I'm" line above the name.
- Buttons that need JavaScript (copy, cite, filters) are hidden without it: `:root:not(.js)`.

## Reachable by agents (Dec 2026)
- **Regenerate:** `python3 tools/build_agent_files.py` (standard library only). It reads the HTML and writes llms.txt, llms-full.txt, resume.json, sitemap.xml, a markdown copy of each page (`projects.html.md`, ...), the block between `<!-- jsonld:start -->` and `<!-- jsonld:end -->` in every page except 404.html, and, on the home page, the cards between `<!-- selected:start` and `<!-- selected:end -->` (from projects.html) and the lines between `<!-- proof:start` and `<!-- proof:end -->` (from experience.html). The pages are the source: a fact that is not on a page does not go in these files. The llms.txt introduction and "Notes for accurate summaries" are the only prose kept in the script; check them when facts change.
- **Left out on purpose** (constants at the top of the script): "creator" for projects whose card does not say who else worked on it (`CONTRIBUTOR`). Solkeeper stays out of resume.json because it is not on the resume, and Napkin is under `work` there, not under `projects` (`NOT_IN_RESUME_PROJECTS`). The 66x figure always comes with what it was measured against.
- **Markdown copies** must keep the `.html.md` ending: a `projects.md` could be rendered over `projects.html` by GitHub Pages.
- **Never put in these files:** phone number, home address, visa status, start dates for Napkin or Koffee & Kale, or a link to this file.
- **Page rules:** one h1, no skipped heading levels (project, paper and job titles are h3 under an h2; contact and chika cards are h2), dates in `<time datetime>`, links inside cards carry an `aria-label` such as "GitHub: CLAN - Agent Handoff Format" that starts with the visible text. Card CSS matches `:is(h2, h3, h4)`, so the level can change without changing the look.
- **Project cards** are not `role="button"`: that hid their text and links from screen readers and browser agents.
- **Head:** canonical, `rel="describedby"` to /llms.txt, `rel="alternate" type="text/markdown"` to the page's own copy, full Open Graph and Twitter tags.
- llms.txt is a community convention (llmstxt.org), and few crawlers fetch it. Google says Search does not use it. What counts most is that every page is complete, plain HTML without JavaScript; keep it that way.
