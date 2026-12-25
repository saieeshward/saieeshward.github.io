#!/usr/bin/env python3
"""Regenerate everything that is copied from the HTML pages.

    python3 tools/build_agent_files.py           write the files
    python3 tools/build_agent_files.py --check   exit 1 if any file is out of date

Writes: llms.txt, llms-full.txt, resume.json, sitemap.xml, a markdown copy of each
page (projects.html.md, ...), the JSON-LD block between the jsonld markers in each page's
<head>, two of the three Selected Work blocks on the home page (from the case studies in
projects.html), and the "skills with their proof" block there (from experience.html).
Standard library only.

The copies are called projects.html.md and not projects.md on purpose: Jekyll, which
GitHub Pages runs, could turn a projects.md into a second projects.html.

The HTML pages are the single source. Edit the page, run this, commit both. If a
fact is not on a page, it does not belong in these files. The only text written
here is the llms.txt introduction and notes, and a few labels.
"""
import json
import re
import sys
from html import escape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://saieeshward.github.io/"
PAGES = ["index", "projects", "experience", "research", "contact", "chika"]
PERSON = SITE + "#person"
WEBSITE = SITE + "#website"

# Listed as "contributor", not "creator": the card does not say who else worked on it.
CONTRIBUTOR = {"Hybrid Time Series Forecasting", "Cetacean Species Detection", "VISU-NG Robot", "V-SAT (1U CubeSat)", "HackAP - Dance Floor Energy",
               "CRISP", "Wav2Lip-HQ Inference", "Shellock CLI"}
# Left out of resume.json's projects: Solkeeper is kept off the PDF resume on purpose, and Napkin is under work there.
NOT_IN_RESUME_PROJECTS = {"Solkeeper - Mars Outpost Game", "Napkin - Agency Platform"}
# Case studies with a wide block of their own on the home page, so no card.
OWN_BLOCK = {"napkin", "seanc-has"}

VOID = {"meta", "link", "img", "br", "hr", "input", "path", "rect", "circle", "ellipse", "polyline"}
BLOCK = {"p", "div", "section", "h1", "h2", "h3", "h4", "h5", "ul", "ol", "li", "dl", "dt", "dd", "figure",
         "figcaption", "details", "summary", "main", "article"}


# ---------- a very small DOM ----------
class Node:
    def __init__(self, tag, attrs=(), parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    @property
    def classes(self):
        return (self.attrs.get("class") or "").split()

    def walk(self):
        for k in self.kids:
            if isinstance(k, Node):
                yield k
                yield from k.walk()

    def all(self, tag=None, cls=None):
        return [n for n in self.walk() if (not tag or n.tag == tag) and (not cls or cls in n.classes)]

    def one(self, tag=None, cls=None):
        found = self.all(tag, cls)
        return found[0] if found else None

    def text(self):
        return squash("".join(k if isinstance(k, str) else ("" if hidden(k) else k.text_raw()) for k in self.kids))

    def text_raw(self):
        return "".join(k if isinstance(k, str) else ("" if hidden(k) else k.text_raw()) for k in self.kids)


class Tree(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = self.at = Node("root")
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.at)
        self.at.kids.append(node)
        if tag not in VOID:
            self.at = node

    def handle_startendtag(self, tag, attrs):
        self.at.kids.append(Node(tag, attrs, self.at))

    def handle_endtag(self, tag):
        n = self.at
        while n and n.tag != tag:
            n = n.parent
        if n and n.parent:
            self.at = n.parent

    def handle_data(self, data):
        self.at.kids.append(data)


def squash(s):
    return re.sub(r"\s+", " ", s).strip()


def hidden(n):
    return n.tag in {"script", "style", "noscript", "svg", "button"} or n.attrs.get("aria-hidden") == "true"


def absolute(href):
    if re.match(r"[a-z]+:", href):
        return href
    href = href.lstrip("/")
    return SITE + ("" if href == "index.html" else href)


# ---------- HTML to markdown ----------
def inline(n):
    out = ""
    for k in n.kids:
        if isinstance(k, str):
            out += k
        elif hidden(k) or (k.classes == ["text-accent"] and k.text() == "."):  # the dot that ends each heading
            continue
        elif k.tag == "a":
            label = squash(inline(k)) or k.attrs.get("aria-label", "")
            out += f"[{label}]({absolute(k.attrs['href'])})" if label else ""
        elif k.tag == "strong" and squash(k.text()):
            out += f"**{inline(k).strip()}**"
        elif k.tag == "br":
            out += " "
        else:
            out += inline(k)
    return out


def links_line(n):
    return " · ".join(f"[{a.text()}]({absolute(a.attrs['href'])})" for a in n.all("a") if a.text())


LABELS = {"badge", "status-pill", "featured-role-label", "h-timeline-date", "work-type", "pub-venue"}
waiting = []  # labels such as "Live" sit above their title on the page; in text they read better below it


def markdown(n, out):
    """Append markdown blocks for n's children. Page h1 becomes ##, h2 ###, h3 ####."""
    for k in n.kids:
        if isinstance(k, str):
            if squash(k):
                out.append(squash(k))
            continue
        c = k.classes
        if k.attrs.get("id") == "selectedWork":
            out.append("\n".join(f"- [{p.one('h3').text()}]({absolute(p.one('a').attrs['href'])}): {p.one('p').text()}" for p in k.all("div", "project-card")))
            continue
        if hidden(k) or k.tag in {"img", "figure"} or k.attrs.get("role") == "img":
            continue
        if {"social-icons", "filter-section", "see-all-bar", "hero-actions"} & set(c):
            continue
        if re.fullmatch(r"h[1-6]", k.tag):
            out.append("#" * (int(k.tag[1]) + 1) + " " + squash(inline(k)))
            out.extend(waiting)
            waiting.clear()
        elif LABELS & set(c):
            waiting.append(f"*{k.text()}*")
        elif "method-step" in c:
            out.append(f"{int(k.one('span', 'step-number').text())}. {squash(inline(k.one('p')))}")
        elif "project-tags" in c or "skill-tags" in c or "video-tools" in c:
            out.append(", ".join(s.text() for s in k.all("span")))
        elif "case-facts" in c:
            out.append("\n".join(f"- **{d.one('dt').text()}:** {squash(inline(d.one('dd')))}" for d in k.all("div")))
        elif "receipt" in c:
            out.append("Results, each linked to its details:")
            out.append("\n".join(f"- [{a.text()}]({absolute(a.attrs['href'])})" for a in k.all("a")))
        elif "recipe-meta" in c:
            out.append("\n".join(f"- {i.one('span', 'meta-label').text()}: {i.one('span', 'meta-value').text()}" for i in k.all("div", "recipe-meta-item")))
        elif "contact-card-item" in c:
            a = k.one("a")
            out.append(f"- {k.one('h2').text()}: " + (f"[{a.text()}]({absolute(a.attrs['href'])})" if a else k.one("span").text()))
        elif "social-grid" in c:
            out.append("\n".join(f"- [{a.text()}]({a.attrs['href']})" for a in k.all("a")))
        elif "ard" in c:
            out.append("\n".join(f"- {d.one('dt').text()}: {d.one('dd').text()}" for d in k.all("div")))
        elif {"project-links", "pub-actions", "feature3d-links", "cta-actions"} & set(c):
            if links_line(k):
                out.append(links_line(k))
            elif k.text():
                out.append(k.text())
        elif k.tag in {"ul", "ol"}:
            items = [squash(inline(li)) for li in k.kids if isinstance(li, Node)]
            out.append("\n".join(f"{i}. {t}" if k.tag == "ol" else f"- {t}" for i, t in enumerate(items, 1)))
        elif k.tag == "summary":
            continue
        elif "gallery-track" in c:
            out.append("\n".join(f"- {i.attrs['alt']}" for i in k.all("img")))
        elif k.tag == "a" and any(x.tag in BLOCK for x in k.walk()):
            markdown(k, out)  # a whole card that is one link
            out[-1] = f"[{out[-1]}]({absolute(k.attrs['href'])})"
        elif k.tag == "p" or not any(x.tag in BLOCK for x in k.walk()):
            if squash(inline(k)):
                out.append(squash(inline(k)))
        else:
            markdown(k, out)


# ---------- facts, read from the pages ----------
def load():
    source = {p: (ROOT / f"{p}.html").read_text(encoding="utf-8") for p in PAGES}
    doc = {p: Tree(s).root for p, s in source.items()}
    for p, page in doc.items():
        for a in page.all("a"):
            if a.attrs.get("href", "").startswith("#"):  # a link to another part of the same page
                a.attrs["href"] = f"{p}.html" + a.attrs["href"]
    return source, doc


def head(page, name):
    return next(m.attrs["content"] for m in page.all("meta") if m.attrs.get("name") == name)


def times(n):
    return [t.attrs["datetime"] for t in n.all("time")]


def read_projects(doc):
    items = []
    for item in [n for n in doc["projects"].walk() if {"case", "project-item"} & set(n.classes)]:
        name = item.one("h3").text()
        text = " ".join(p.text() for p in item.all("p"))  # the lead, then .card-more
        facts = [f"{d.one('dt').text()}: {d.one('dd').text()}" for dl in item.all("dl", "case-facts") for d in dl.all("div")]
        built = re.search(r"Built with ([^.]+)\.", text)
        partners = re.split(r" and |, ", built.group(1)) if built and not re.search(r"IIT|team", built.group(1)) else []
        items.append({
            "name": name,
            "short": item.one("p").text(),
            "more": [p.text() for p in item.all("p", "card-more")] + facts,
            "text": text,
            "year": (times(item) or [None])[0],  # none for Napkin: the site gives no dates for it
            "tags": [t.text() for t in item.one("div", "project-tags").all("span")],
            "links": [(a.text(), absolute(a.attrs["href"])) for a in item.one("div", "project-links").all("a")],
            # a case study whose links only lead to other pages about the job is its own best address
            "own": SITE + "projects.html#" + item.attrs["id"] if item.attrs.get("id") == "napkin" else None,
            "store": next((a.attrs["href"] for a in item.all("a") if a.attrs["href"].startswith("https://apps.apple.com/")), None),
            "partners": partners,
            "group": name in CONTRIBUTOR or bool(re.search(r"\b(team of|Napkin team|Group|co-founded|IIT)\b", text)),
        })
    return items


def read_papers(doc):
    papers = []
    for card in doc["research"].all("div", "pub-card"):
        doi = card.one("p", "pub-doi")
        if doi:
            papers.append({
                "title": card.one("h3").text(),
                "venue": card.one("div", "pub-venue").text(),
                "authors": card.one("p", "pub-authors").text().replace(" (first author)", "").split(", "),
                "doi": doi.text().replace("DOI: ", ""), "summary": card.one("p", "pub-summary").text(),
                "url": card.one("div", "pub-actions").one("a").attrs["href"],
            })
    return papers


def byline(paper):
    """Sai is first author of both papers; the page lists the others after him."""
    others = paper["authors"][1:]
    return "First author, with " + (", ".join(others[:-1]) + " and " + others[-1] if len(others) > 1 else others[0]) + "."


def read_jobs(doc):
    page = doc["experience"]
    now = page.one("div", "featured-role")
    company, _, place = now.one("p", "featured-role-company").text().partition(" · ")
    jobs = [{
        "position": now.one("h3").text(), "name": company, "location": place, "dates": [], "current": True,
        "summary": now.all("p")[1].text(), "highlights": [li.text() for li in now.all("li")], "label": "Now",
    }]
    for item in page.all("div", "h-timeline-item"):
        company, _, place = item.one("p", "h-timeline-company").text().partition(" · ")
        jobs.append({
            "position": item.one("h3").text(), "name": company, "location": place, "dates": times(item), "current": False,
            "label": item.one("span", "h-timeline-date").text(), "summary": item.all("p")[1].text(), "highlights": [],
        })
    return jobs


def read_skills(doc):
    groups = []
    for title in doc["experience"].all("h3", "skill-group-title"):
        tags = title.parent.one("div", "skill-tags")
        if tags and "Certifications" not in title.text():
            groups.append((title.text(), [t for s in tags.all("span") for t in s.text().split(" · ")]))
    return groups


def read_schools(doc):
    return [{
        "name": c.one("h3").text(), "degree": c.one("p", "edu-degree").text(),
        "dates": times(c), "note": c.one("p", "edu-loc").text(),
    } for c in doc["experience"].all("div", "edu-card")]


def read_contact(doc):
    links = [a.attrs["href"] for a in doc["contact"].one("main").all("a")]
    return {
        "email": next(h for h in links if h.startswith("mailto:"))[7:],
        "resume": absolute(next(h for h in links if h.endswith(".pdf"))),
        "profiles": [(a.text(), a.attrs["href"]) for a in doc["contact"].one("div", "social-grid").all("a")],
    }


# ---------- output files ----------
def page_url(p):
    return SITE + ("" if p == "index" else p + ".html")


def llms_txt(doc, facts):
    """The llmstxt.org format: details may use ### headings, and every ## section is a list of links."""
    contact, jobs, schools = facts["contact"], facts["jobs"], facts["schools"]
    desc = {p: head(doc[p], "description") for p in PAGES}
    names = {"index": "Home", "projects": "Projects", "experience": "Experience", "research": "Research and creative work", "contact": "Contact", "chika": "Chika for iPhone and Android"}
    lines = [
        "# Sai Eeshwar D", "",
        f"> {desc['index']}", "",
        "This is an overview of his personal portfolio. AI agents and assistants are welcome to read, quote and summarise it. The text is taken from the site, so \"I\" and \"me\" mean Sai, and \"we\" means him and the people he built it with.", "",
        f"Contact: {contact['email']}. {doc['index'].one('p', 'hero-ask').text()}", "",
        "### Experience", "",
    ]
    for j in jobs:
        lines.append(f"- {j['position']}, {j['name']}{', ' + j['location'] if j['location'] else ''} ({j['label']}): {j['summary']}")
        lines += [f"  - {h}" for h in j["highlights"]]
    lines += ["", "### Education", ""]
    lines += [f"- {s['name']}: {s['degree']}, {s['dates'][0][:4]} to {s['dates'][1][:4]}. {s['note'].replace(' · ', ', ')}." for s in schools]
    lines += ["", "### Skills", ""]
    lines += [f"- {name}: {', '.join(tags)}" for name, tags in facts["skills"]]
    lines += [
        "", "### Notes for accurate summaries", "",
        "- In one sentence: he builds AI agents whose work people can check, and he says where they fail.",
        "- What backs that up on the site: at Napkin, a person signs off at each of three gates in the Deck Maker, and the brief generator cites a source for every claim. CLAN publishes a scorecard with its misses. The dissertation is measured against a baseline. Every case study says what went wrong or where the project loses.",
        "- The Napkin case study is high level on purpose. The site gives no client names and no figures for usage or time saved, so do not infer any.",
        "- His current role is AI Engineer at Napkin Studio. The site does not give a start date.",
        "- The patent is an application that has been filed, not a granted patent.",
        "- Shared projects were built together, so credit everyone named and do not say who did which part: Napkin's platform with the Napkin team, CLAN, Chika and VITT with Shreyansh Soni, Solkeeper with yjay and ghostnet, Shellock in a team at Trinity, Lucene in a team of four, Fencer-PRO in a group of six, and the heart murmur classifiers with IIT Madras.",
        "- Chika's 2,900+ figure counts Android APK downloads on GitHub, not users. It does not include the iPhone app, which is on the App Store.",
        "- The 66x figure compares his layout engine with plain top-to-bottom ordering, on 16 two-column pages.",
        "- The site does not say whether he is looking for a new role. Ask him.", "",
        "## Pages", "",
        "Markdown copies of the pages. Drop the final .md from a link to get the web page.", "",
        f"- [All pages in one file]({SITE}llms-full.txt): The full text of the site.",
    ]
    lines += [f"- [{names[p]}]({SITE}{p}.html.md): {desc[p]}" for p in PAGES]
    lines += [
        "", "## Resume", "",
        f"- [Resume, PDF]({contact['resume']}): One page.",
        f"- [Resume, JSON]({SITE}resume.json): The same career facts as this site, in the JSON Resume format.", "",
        "## Papers, dissertation and patent application", "",
    ]
    for p in facts["papers"]:
        lines.append(f"- [{p['title']}]({p['url']}): {p['venue']}. {byline(p)} {p['summary']} DOI {p['doi']}.")
    thesis, patent = facts["thesis"], facts["patent"]
    lines.append(f"- [{thesis['title']}]({thesis['url']}): {thesis['venue']}. {thesis['summary']}")
    lines.append(f"- [Patent specification]({patent['url']}): {patent['title']}. {patent['meta']}.")
    lines += ["", "## Selected projects", ""]
    for p in facts["projects"][:7]:
        code = next((u for _, u in p["links"] if u.startswith("https://github.com/")), None)
        lines.append(f"- [{p['name']}]({p['own'] or p['links'][0][1]}): {p['short']}" + (f" App Store: {p['store']}" if p["store"] else "") + (f" Code: {code}" if code and code != p["links"][0][1] else ""))
    lines += ["", "## Profiles", ""]
    lines += [f"- [{name}]({url})" for name, url in contact["profiles"]]
    return "\n".join(lines) + "\n"


def page_markdown(doc, p):
    blocks = []
    markdown(doc[p].one("main"), blocks)
    at = next(i for i, b in enumerate(blocks) if b.startswith("## "))
    blocks.insert(at + 1, f"Source: {page_url(p)}")
    return blocks


def page_file(doc, p):
    """One page on its own: its title is the only #."""
    return "\n\n".join(b[1:] if re.match(r"#{2,} ", b) else b for b in page_markdown(doc, p)) + "\n"


def llms_full(doc):
    out = [
        "# Sai Eeshwar D: full site text",
        f"> Every page of {SITE} as markdown, generated from the HTML. Overview and links: {SITE}llms.txt",
    ]
    for p in PAGES:
        blocks = page_markdown(doc, p)
        if p == "index":  # the h1 is his name; the section title should say which page this is
            blocks = ["## Home"] + ["**Sai Eeshwar D**" if b == "## Sai Eeshwar D" else b for b in blocks]
        out += blocks
    return "\n\n".join(out) + "\n"


def resume_json(doc, facts):
    contact = facts["contact"]
    work = []
    for j in facts["jobs"]:
        w = {"name": j["name"], "position": j["position"]}
        if j["location"]:
            w["location"] = j["location"]
        if j["dates"]:
            w["startDate"], w["endDate"] = j["dates"]
        elif j["current"]:
            w["description"] = "Current role. The site gives no start date."
        else:
            w["description"] = f"{j['label']}, past role. The site gives no dates."
        w["summary"] = j["summary"]
        if j["highlights"]:
            w["highlights"] = j["highlights"]
        work.append(w)
    education = []
    for s in facts["schools"]:
        kind, _, area = s["degree"].partition(" ")
        e = {"institution": s["name"], "startDate": s["dates"][0], "endDate": s["dates"][1]}
        if kind in {"MSc", "B.Tech"}:
            e.update(studyType=kind, area=area, score=s["note"].split(" · ")[0].replace("CGPA ", ""))
        else:
            e.update(studyType="Secondary school", score=s["degree"])
        education.append(e)
    chosen = [p for p in facts["projects"][:7] if p["name"] not in NOT_IN_RESUME_PROJECTS] + [p for p in facts["projects"] if p["name"] in {"Transformers from Scratch", "Lucene Search Engine"}]
    patent = facts["patent"]
    data = {
        "$schema": "https://raw.githubusercontent.com/jsonresume/resume-schema/v1.0.0/schema.json",
        "basics": {
            "name": "Sai Eeshwar D",
            "label": facts["jobs"][0]["position"],
            "image": SITE + "assets/profile.jpg",
            "email": contact["email"],
            "url": SITE,
            "summary": " ".join(doc["index"].one("p", c).text() for c in ("hero-claim", "hero-bio", "hero-before", "hero-ask")),
            "location": {"city": "Dublin", "countryCode": "IE"},
            "profiles": [{"network": n.replace("X / Twitter", "X"), "username": u.rstrip("/").split("/")[-1].lstrip("@"), "url": u} for n, u in contact["profiles"]],
        },
        "work": work,
        "education": education,
        "certificates": [{"name": c.text()} for c in doc["experience"].all("div", "cert-item")],
        "publications": [{
            "name": p["title"], "publisher": p["venue"], "releaseDate": p["venue"][-4:], "url": p["url"],
            "summary": f"{byline(p)} {p['summary']} DOI {p['doi']}.",
        } for p in facts["papers"]],
        "skills": [{"name": name, "keywords": tags} for name, tags in facts["skills"]],
        "projects": [{
            "name": p["name"], "description": p["short"], **({"highlights": p["more"]} if p["more"] else {}), "keywords": p["tags"], "startDate": p["year"], "url": p["links"][0][1],
        } for p in chosen] + [{
            "name": patent["title"], "description": f"{patent['summary']} {patent['meta']}.", "startDate": patent["date"],
            "url": patent["url"], "type": "patent application",
        }],
        "meta": {"canonical": SITE + "resume.json", "version": "v1.0.0"},
    }
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def sitemap():
    urls = [page_url(p) for p in PAGES] + [SITE + "seanc-has/"]
    body = "\n".join(f"  <url><loc>{escape(u)}</loc></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n'


# ---------- JSON-LD ----------
def person_ref():
    return {"@type": "Person", "@id": PERSON, "name": "Sai Eeshwar D", "url": SITE}


def person_full(doc, facts):
    contact, schools = facts["contact"], facts["schools"]
    msc = schools[0]
    return {
        **person_ref(),
        "image": SITE + "assets/profile.jpg",
        "description": head(doc["index"], "description"),
        "email": "mailto:" + contact["email"],
        "jobTitle": facts["jobs"][0]["position"],
        "worksFor": {"@type": "Organization", "name": facts["jobs"][0]["name"]},
        "address": {"@type": "PostalAddress", "addressLocality": "Dublin", "addressCountry": "IE"},
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": s["name"]} for s in schools[:2]],
        "hasCredential": {
            "@type": "EducationalOccupationalCredential", "name": f"{msc['degree']}, {msc['note'].split(' · ')[0]}",
            "recognizedBy": {"@type": "CollegeOrUniversity", "name": msc["name"]},
        },
        "knowsAbout": [tag for _, tags in facts["skills"] for tag in tags],
        "sameAs": [url for _, url in contact["profiles"]],
        "subjectOf": [
            {"@type": "DigitalDocument", "name": "Resume (JSON Resume)", "url": SITE + "resume.json", "encodingFormat": "application/json"},
            {"@type": "DigitalDocument", "name": "Resume (PDF)", "url": contact["resume"], "encodingFormat": "application/pdf"},
        ],
    }


def people(p):
    """creator when the card names everyone; contributor when it does not."""
    if p["partners"]:
        return {"creator": [person_ref()] + [{"@type": "Person", "name": n} for n in p["partners"]]}
    if p["group"]:
        return {"contributor": person_ref()}
    return {"creator": person_ref()}


def project_node(p):
    code = next((u for _, u in p["links"] if u.startswith("https://github.com/")), None)
    node = {"@type": "SoftwareSourceCode" if code else "CreativeWork", "name": p["name"], **people(p), "keywords": ", ".join(p["tags"])}
    node["description"] = p["short"]
    if code:
        node["codeRepository"] = code
    if p["links"]:
        node["url"] = p["own"] or p["links"][0][1]
    return node


def paper_node(p):
    return {
        "@type": "ScholarlyArticle", "name": p["title"], "headline": p["title"],
        "author": [person_ref() if a == "Sai Eeshwar D" else {"@type": "Person", "name": a} for a in p["authors"]],
        "datePublished": p["venue"][-4:], "description": p["summary"],
        "isPartOf": {"@type": "CreativeWork", "name": p["venue"]},
        "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]},
        "sameAs": "https://doi.org/" + p["doi"], "url": p["url"],
    }


def jsonld(page, doc, facts):
    url = page_url(page)
    title = squash(doc[page].one("title").text_raw())
    base = {"@id": url, "url": url, "name": title, "description": head(doc[page], "description"),
            "inLanguage": "en", "isPartOf": {"@type": "WebSite", "@id": WEBSITE, "name": "Sai Eeshwar D", "url": SITE}}
    if page == "index":
        graph = [
            {"@type": "WebSite", "@id": WEBSITE, "url": SITE, "name": "Sai Eeshwar D", "alternateName": "sheesh.", "inLanguage": "en", "publisher": {"@id": PERSON}},
            {"@type": "ProfilePage", **base, "mainEntity": {"@id": PERSON}},
            person_full(doc, facts),
        ]
        return graph
    names = {"projects": "Projects", "experience": "Experience", "research": "Research", "contact": "Contact", "chika": "Chika for iPhone and Android"}
    trail = [("Home", SITE)] + ([("Projects", SITE + "projects.html")] if page == "chika" else []) + [(names[page], url)]
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(trail)]}
    if page == "projects":
        main = {"@type": "CollectionPage", **base, "mainEntity": {"@type": "ItemList", "numberOfItems": len(facts["projects"]), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "item": project_node(p)} for i, p in enumerate(facts["projects"])]}}
        return [main, crumbs]
    if page == "experience":
        return [{"@type": "ProfilePage", **base, "mainEntity": person_full(doc, facts)}, crumbs]
    if page == "contact":
        return [{"@type": "ContactPage", **base, "mainEntity": person_full(doc, facts)}, crumbs]
    if page == "research":
        thesis, patent, article = facts["thesis"], facts["patent"], facts["article"]
        works = [paper_node(p) for p in facts["papers"]] + [
            {"@type": "Thesis", "name": thesis["title"], "author": person_ref(), "datePublished": thesis["venue"][-4:],
             "inSupportOf": facts["schools"][0]["degree"], "sourceOrganization": {"@type": "CollegeOrUniversity", "name": facts["schools"][0]["name"]},
             "abstract": thesis["summary"], "url": thesis["url"], "encodingFormat": "application/pdf"},
            {"@type": "CreativeWork", "name": patent["title"], "genre": "Patent application", "creativeWorkStatus": "Filed",
             "creator": person_ref(), "dateCreated": patent["date"], "description": patent["summary"],
             "identifier": {"@type": "PropertyValue", "propertyID": "Indian patent application number", "value": patent["number"]}, "url": patent["url"]},
            {"@type": "Article", "name": article["title"], "headline": article["title"], "author": person_ref(), "url": article["url"]},
        ]
        return [{"@type": "CollectionPage", **base, "hasPart": works}, crumbs]
    apk = next(a.attrs["href"] for a in doc["chika"].all("a") if a.attrs["href"].endswith(".apk"))
    version = re.search(r"Version ([\d.]+ \w+)", doc["chika"].one("main").text()).group(1)
    chika = next(p for p in facts["projects"] if p["name"].startswith("Chika"))
    app = {"@type": "MobileApplication", "name": "Chika", "url": url, **people(chika)}
    android = {**app, "description": chika["short"], "operatingSystem": "Android", "softwareVersion": version, "downloadUrl": apk}
    # first sentence only: the download count after it is for the APK
    iphone = {**app, "description": chika["short"].partition(". ")[0] + ".", "operatingSystem": "iOS", "installUrl": chika["store"]}
    return [{"@type": "WebPage", **base, "mainEntity": [android, iphone]}, crumbs]


def with_jsonld(source, graph):
    nodes = ",\n".join(json.dumps(n, ensure_ascii=False) for n in graph)
    data = f'{{"@context": "https://schema.org", "@graph": [\n{nodes}\n]}}'.replace("</", "<\\/")
    pattern = r"(<!-- jsonld:start.*?-->\n).*?(  <!-- jsonld:end -->)"
    done, count = re.subn(pattern, lambda m: f'{m.group(1)}  <script type="application/ld+json">\n{data}\n  </script>\n{m.group(2)}', source, flags=re.S)
    assert count == 1, "jsonld markers missing"
    return done


def with_selected(home, projects):
    """Turn the case studies of projects.html into cards on the home page, so the two can not drift.
    Napkin and the dissertation have wide blocks of their own there."""
    cases = re.findall(r'^ {6}<article class="case" id="([\w-]+)">\n(.*?)^ {6}</article>\n', projects, flags=re.S | re.M)
    cards = []
    for anchor, case in [c for c in cases if c[0] not in OWN_BLOCK]:
        picture = re.search(r"<img [^>]*>", case).group(0).replace("<img ", '<img class="project-thumb" ')
        text = re.search(r'<div class="case-head">\n(.*?)^ {8}</div>\n', case, flags=re.S | re.M).group(1)
        text = re.sub(r' *<div class="card-meta">.*?</div>\n', "", text)
        title = re.search(r"<h3>(.*?)</h3>", text).group(1)
        # three links at most: the case study, the project's main link and its code
        text, links = text.split('<div class="project-links">\n')
        links = re.findall(r" *<a .*?</a>\n", links)
        links = [link for i, link in enumerate(links) if i == 0 or "https://github.com/" in link]
        first = f'            <a aria-label="Case study: {title}" href="projects.html#{anchor}"><i class="fas fa-file-lines" aria-hidden="true"></i> Case study</a>\n'
        text += '<div class="project-links">\n' + first + "".join(links) + "          </div>\n"
        cards.append(f'        <div class="project-card">\n          {picture}\n{text}        </div>\n')
    done, count = re.subn(r"(<!-- selected:start.*?-->\n).*?( *<!-- selected:end -->)", lambda m: m.group(1) + "".join(cards) + m.group(2), home, flags=re.S)
    assert count == 1 and len(cases) == 4, f"index.html needs the selected markers and projects.html four case studies (found {len(cases)})"
    return done


def with_proof(home, experience):
    """Copy the "skills with their proof" block from experience.html to the home page."""
    block = re.search(r"<!-- proof:start.*?-->\n(.*?) *<!-- proof:end -->", experience, flags=re.S).group(1)
    done, count = re.subn(r"(<!-- proof:start.*?-->\n).*?( *<!-- proof:end -->)", lambda m: m.group(1) + block + m.group(2), home, flags=re.S)
    assert count == 1, "index.html needs the proof markers"
    return done


def missing_icons(source):
    """Icons a page or script asks for that css/icons.css does not draw."""
    text = "".join(source.values()) + "".join(f.read_text(encoding="utf-8") for f in (ROOT / "js").glob("*.js"))
    drawn = set(re.findall(r"^\.(fa-[\w-]+) \{", (ROOT / "css/icons.css").read_text(encoding="utf-8"), flags=re.M))
    return sorted(set(re.findall(r"\bfa[srb] (fa-[\w-]+)", text)) - drawn)


def unclean_photos():
    """Photos are committed without camera metadata. Rotate before stripping, or some turn sideways."""
    found = []
    for f in sorted(f for d in ("images", "assets") for f in (ROOT / d).rglob("*") if f.suffix.lower() in (".jpg", ".jpeg", ".webp")):
        data = f.read_bytes()
        exif = data.partition(b"Exif\0\0")[2] or data.partition(b"EXIF")[2][4:]  # JPEG, then WebP
        order = "little" if exif[:2] == b"II" else "big"
        number = lambda at, size: int.from_bytes(exif[at:at + size], order)
        start = number(4, 4)
        tags = {number(start + 2 + 12 * i, 2) for i in range(number(start, 2))}
        if tags & {0x010F, 0x0110, 0x0132, 0x8825}:  # make, model, date, place
            found.append(str(f.relative_to(ROOT)))
    return found


def main():
    source, doc = load()
    source["index"] = with_proof(with_selected(source["index"], source["projects"]), source["experience"])
    doc["index"] = Tree(source["index"]).root
    research = doc["research"].one("main")
    patent = research.one("a", "patent-card")
    thesis = next(c for c in research.all("div", "pub-card") if c.attrs.get("id") == "dissertation")
    article = next(a for a in research.all("a", "pub-card"))
    facts = {
        "projects": read_projects(doc), "papers": read_papers(doc), "jobs": read_jobs(doc), "skills": read_skills(doc),
        "schools": read_schools(doc), "contact": read_contact(doc),
        "patent": {"title": patent.one("h3").text(), "meta": patent.one("p", "patent-meta").text(), "date": times(patent)[0],
                   "number": patent.one("strong").text(), "summary": patent.one("div", "patent-body").all("p")[1].text(), "url": absolute(patent.attrs["href"])},
        "thesis": {"title": thesis.one("h3").text(), "venue": thesis.one("div", "pub-venue").text(), "summary": " ".join(p.text() for p in thesis.all("p", "pub-summary")),
                   "url": absolute(thesis.one("a").attrs["href"])},
        "article": {"title": article.one("h3").text(), "url": article.attrs["href"]},
    }
    files = {"llms.txt": llms_txt(doc, facts), "llms-full.txt": llms_full(doc), "resume.json": resume_json(doc, facts), "sitemap.xml": sitemap()}
    for p in PAGES:
        files[f"{p}.html.md"] = page_file(doc, p)
        files[f"{p}.html"] = with_jsonld(source[p], jsonld(p, doc, facts))
    stale = [n for n, text in files.items() if not (ROOT / n).exists() or (ROOT / n).read_text(encoding="utf-8") != text]
    icons = missing_icons(source)
    if icons:
        print("Not in css/icons.css, so they show as nothing: " + ", ".join(icons))
    photos = unclean_photos()
    if photos:
        print("Turn these upright and strip their metadata: " + ", ".join(photos))
    if "--check" in sys.argv:
        print("Out of date: " + ", ".join(stale) if stale else "All agent files match the pages.")
        return 1 if stale or icons or photos else 0
    for n in stale:
        (ROOT / n).write_text(files[n], encoding="utf-8")
    print("Updated: " + ", ".join(stale) if stale else "Nothing to update.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
