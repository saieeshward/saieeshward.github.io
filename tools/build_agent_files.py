#!/usr/bin/env python3
"""Regenerate everything AI agents and crawlers read, from the HTML pages.

    python3 tools/build_agent_files.py           write the files
    python3 tools/build_agent_files.py --check   exit 1 if any file is out of date

Writes: llms.txt, llms-full.txt, resume.json, sitemap.xml, and the JSON-LD block
between the jsonld markers in each page's <head>. Standard library only.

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

# Projects with a fact the owner still has to confirm. The pages keep their wording;
# structured data leaves these parts out instead of repeating them as hard facts.
SKIP_STACK = {"Shellock CLI": {"node.js"}}
SKIP_DESCRIPTION = {"Cetacean Species Detection", "VISU-NG Robot", "V-SAT (1U CubeSat)", "CRISP", "Wav2Lip-HQ Inference"}

# The short text drops what the 66x figure is measured against, so use the full text.
USE_FULL_TEXT = {"Improvement of Image to Transcription Process for Documents"}
# Kept off the resume on purpose (see CLAUDE.md), so kept out of resume.json too.
NOT_ON_RESUME = {"Solkeeper - Mars Outpost Game"}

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
        elif hidden(k):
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


def markdown(n, out, project=None):
    """Append markdown blocks for n's children. Page h1 becomes ##, h2 ###, h3 ####."""
    for k in n.kids:
        if isinstance(k, str):
            if squash(k):
                out.append(squash(k))
            continue
        c = k.classes
        if k.attrs.get("id") == "latestWork":
            out.append("(The project cards shown here are in the Projects section below.)")
            continue
        if hidden(k) or k.tag == "img" or k.attrs.get("role") == "img":
            continue
        if {"social-icons", "filter-section", "scroll-hint", "strata", "comic", "creative-cta", "see-all-bar", "hero-actions"} & set(c):
            continue
        if re.fullmatch(r"h[1-6]", k.tag):
            out.append("#" * (int(k.tag[1]) + 1) + " " + squash(inline(k)))
            out.extend(waiting)
            waiting.clear()
        elif "project-card" in c:
            markdown(k, out, project=k.one("h3").text())
        elif LABELS & set(c):
            waiting.append(f"*{k.text()}*")
        elif "method-step" in c:
            out.append(f"{int(k.one('span', 'step-number').text())}. {squash(inline(k.one('p')))}")
        elif "project-tags" in c or "skill-tags" in c or "video-tools" in c:
            skip = SKIP_STACK.get(project, set())
            out.append(", ".join(s.text() for s in k.all("span") if s.text().lower() not in skip))
        elif "card-meta" in c:
            parts = [p for p in k.text().split(" · ") if not (p.startswith("stack: ") and p[7:] in SKIP_STACK.get(project, set()))]
            out.append(" · ".join(parts))
        elif "stat-chips" in c:
            out.append("\n".join(f"- {squash(inline(s))}" for s in k.all("span", "stat-chip")))
        elif "recipe-meta" in c:
            out.append("\n".join(f"- {i.one('span', 'meta-label').text()}: {i.one('span', 'meta-value').text()}" for i in k.all("div", "recipe-meta-item")))
        elif "contact-card-item" in c:
            a = k.one("a")
            out.append(f"- {k.one('h2').text()}: " + (f"[{a.text()}]({absolute(a.attrs['href'])})" if a else k.one("span").text()))
        elif "social-grid" in c:
            out.append("\n".join(f"- [{a.text()}]({a.attrs['href']})" for a in k.all("a")))
        elif "ard" in c:
            out.append("\n".join(f"- {d.one('dt').text()}: {d.one('dd').text()}" for d in k.all("div")))
        elif "gallery-strip" in c:
            out.append("\n".join(f"- {alt}" for alt in dict.fromkeys(i.attrs["alt"] for i in k.all("img"))))
        elif {"project-links", "pub-actions", "feature3d-links", "cta-actions"} & set(c):
            if links_line(k):
                out.append(links_line(k))
            elif k.text():
                out.append(k.text())
        elif k.tag in {"ul", "ol"}:
            mark = "1." if k.tag == "ol" else "-"
            out.append("\n".join(f"{mark} {squash(inline(li))}" for li in k.kids if isinstance(li, Node)))
        elif k.tag == "summary":
            continue
        elif k.tag == "a" and any(x.tag in BLOCK for x in k.walk()):
            markdown(k, out)  # a whole card that is one link
            out[-1] = f"[{out[-1]}]({absolute(k.attrs['href'])})"
        elif k.tag == "p" or not any(x.tag in BLOCK for x in k.walk()):
            if squash(inline(k)):
                out.append(squash(inline(k)))
        else:
            markdown(k, out, project)


# ---------- facts, read from the pages ----------
def load():
    source = {p: (ROOT / f"{p}.html").read_text(encoding="utf-8") for p in PAGES}
    return source, {p: Tree(s).root for p, s in source.items()}


def head(page, name):
    return next(m.attrs["content"] for m in page.all("meta") if m.attrs.get("name") == name)


def times(n):
    return [t.attrs["datetime"] for t in n.all("time")]


def read_projects(doc):
    items = []
    for item in doc["projects"].all("div", "project-item"):
        name = item.one("h3").text()
        text = item.one("p").text()
        built = re.search(r"Built with ([^.]+)\.", text)
        partners = re.split(r" and |, ", built.group(1)) if built and "IIT" not in built.group(1) else []
        items.append({
            "name": name,
            "short": text if name in USE_FULL_TEXT else item.attrs.get("data-short") or text,
            "text": text,
            "year": times(item)[0],
            "tags": [t.text() for t in item.one("div", "project-tags").all("span") if t.text().lower() not in SKIP_STACK.get(name, set())],
            "links": [(a.text(), absolute(a.attrs["href"])) for a in item.one("div", "project-links").all("a")],
            "partners": partners,
            "group": bool(partners) or bool(re.search(r"\b(team of|Group|co-founded|IIT)\b", text)),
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
                "doi": doi.text().replace("DOI: ", ""),
                "url": card.one("a", "card-cta").attrs["href"],
            })
    return papers


def read_jobs(doc):
    page = doc["experience"]
    now = page.one("div", "featured-role")
    company, _, place = now.one("p", "featured-role-company").text().partition(" · ")
    jobs = [{
        "position": now.one("h3").text(), "name": company, "location": place, "dates": [], "current": True,
        "summary": now.all("p")[1].text(), "highlights": [li.text() for li in now.all("li")],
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
            groups.append((title.text(), [s.text() for s in tags.all("span")]))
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
def llms_txt(doc, facts):
    bio = doc["index"].one("p", "hero-bio").text()
    contact = facts["contact"]
    desc = {p: head(doc[p], "description") for p in PAGES}
    lines = [
        "# Sai Eeshwar D", "",
        f"> AI Engineer at Napkin Studio in Dublin, Ireland. In his words: \"{bio}\"", "",
        f"This is his personal portfolio. AI agents and assistants are welcome to read, quote and summarise it. Contact: {contact['email']}.", "",
        "To read the whole site in one request, use [llms-full.txt](" + SITE + "llms-full.txt). For structured data, use [resume.json](" + SITE + "resume.json) (JSON Resume format) or the JSON-LD in each page.", "",
        "Notes for accurate summaries:", "",
        "- His current role is AI Engineer at Napkin Studio. The site does not give a start date.",
        "- The patent is an application that has been filed, not a granted patent.",
        "- CLAN and Chika are built with Shreyansh Soni. Solkeeper is built with yjay and ghostnet.",
        "- Chika's 2,900+ figure counts APK downloads on GitHub, not users.",
        "- The site does not say whether he is looking for a new role. Ask him.", "",
        "## Pages", "",
        f"- [Home]({SITE}): {desc['index']}",
        f"- [Projects]({SITE}projects.html): {desc['projects']}",
        f"- [Experience]({SITE}experience.html): {desc['experience']}",
        f"- [Research and creative work]({SITE}research.html): {desc['research']}",
        f"- [Contact]({SITE}contact.html): {desc['contact']}",
        f"- [Chika for Android]({SITE}chika.html): {desc['chika']}", "",
        "## Resume", "",
        f"- [Resume, PDF]({contact['resume']}): One page.",
        f"- [Resume, JSON]({SITE}resume.json): The same career facts as this site, in the JSON Resume format.", "",
        "## Papers and dissertation", "",
    ]
    for p in facts["papers"]:
        lines.append(f"- [{p['title']}]({p['url']}): {p['venue']}, first author. DOI {p['doi']}.")
    thesis = facts["thesis"]
    lines.append(f"- [{thesis['title']}]({thesis['url']}): {thesis['venue']}. PDF.")
    lines.append(f"- [Patent specification]({facts['patent']['url']}): {facts['patent']['title']}. {facts['patent']['meta']}.")
    lines += ["", "## Selected projects", ""]
    for p in facts["projects"][:6]:
        lines.append(f"- [{p['name']}]({p['links'][0][1]}): {p['short']}")
    lines += ["", "## Code", ""]
    for p in facts["projects"]:
        for label, url in p["links"] if p["name"] not in SKIP_DESCRIPTION else []:
            if url.startswith("https://github.com/"):
                lines.append(f"- [{p['name']}]({url}): On GitHub.")
    lines += ["", "## Profiles", ""]
    lines += [f"- [{name}]({url})" for name, url in contact["profiles"]]
    return "\n".join(lines) + "\n"


def llms_full(doc):
    out = [
        "# Sai Eeshwar D: full site text",
        f"> Every page of {SITE} as markdown, generated from the HTML. Overview and links: {SITE}llms.txt",
    ]
    for p in PAGES:
        blocks = []
        markdown(doc[p].one("main"), blocks)
        if p == "index":  # the h1 is his name; the section title should say which page this is
            blocks = ["## Home"] + ["**Sai Eeshwar D**" if b == "## Sai Eeshwar D" else b for b in blocks]
        at = next(i for i, b in enumerate(blocks) if b.startswith("## "))
        blocks.insert(at + 1, f"Source: {SITE}{'' if p == 'index' else p + '.html'}")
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
    chosen = [p for p in facts["projects"][:6] if p["name"] not in NOT_ON_RESUME] + [p for p in facts["projects"] if p["name"] in {"Transformers from Scratch", "Lucene Search Engine"}]
    patent = facts["patent"]
    data = {
        "$schema": "https://raw.githubusercontent.com/jsonresume/resume-schema/v1.0.0/schema.json",
        "basics": {
            "name": "Sai Eeshwar D",
            "label": facts["jobs"][0]["position"],
            "image": SITE + "assets/profile.jpg",
            "email": contact["email"],
            "url": SITE,
            "summary": doc["index"].one("p", "hero-bio").text(),
            "location": {"city": "Dublin", "countryCode": "IE"},
            "profiles": [{"network": n.replace("X / Twitter", "X"), "username": u.rstrip("/").split("/")[-1].lstrip("@"), "url": u} for n, u in contact["profiles"]],
        },
        "work": work,
        "education": education,
        "certificates": [{"name": c.text()} for c in doc["experience"].all("div", "cert-item")],
        "publications": [{
            "name": p["title"], "publisher": p["venue"], "releaseDate": p["venue"][-4:], "url": p["url"],
            "summary": f"First author. DOI {p['doi']}.",
        } for p in facts["papers"]],
        "skills": [{"name": name, "keywords": tags} for name, tags in facts["skills"]],
        "projects": [{
            "name": p["name"], "description": p["short"], "keywords": p["tags"], "startDate": p["year"], "url": p["links"][0][1],
        } for p in chosen] + [{
            "name": patent["title"], "description": f"{patent['summary']} {patent['meta']}.", "startDate": patent["date"],
            "url": patent["url"], "type": "patent application",
        }],
        "meta": {"canonical": SITE + "resume.json", "version": "v1.0.0"},
    }
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def sitemap():
    urls = [SITE + ("" if p == "index" else p + ".html") for p in PAGES] + [SITE + "seanc-has/"]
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
    """creator when the card names everyone; contributor when it only says it was a team, or credit is still open."""
    if p["partners"]:
        return {"creator": [person_ref()] + [{"@type": "Person", "name": n} for n in p["partners"]]}
    if p["group"] or p["name"] in SKIP_DESCRIPTION or p["name"] in SKIP_STACK:
        return {"contributor": person_ref()}
    return {"creator": person_ref()}


def project_node(p):
    code = next((u for _, u in p["links"] if u.startswith("https://github.com/")), None)
    node = {"@type": "SoftwareSourceCode" if code else "CreativeWork", "name": p["name"], **people(p), "keywords": ", ".join(p["tags"])}
    if p["name"] not in SKIP_DESCRIPTION:
        node["description"] = p["short"]
    if code:
        node["codeRepository"] = code
    if p["links"]:
        node["url"] = p["links"][0][1]
    return node


def paper_node(p):
    return {
        "@type": "ScholarlyArticle", "name": p["title"], "headline": p["title"],
        "author": [person_ref() if a == "Sai Eeshwar D" else {"@type": "Person", "name": a} for a in p["authors"]],
        "datePublished": p["venue"][-4:],
        "isPartOf": {"@type": "CreativeWork", "name": p["venue"]},
        "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]},
        "sameAs": "https://doi.org/" + p["doi"], "url": p["url"],
    }


def jsonld(page, doc, facts):
    url = SITE + ("" if page == "index" else page + ".html")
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
    names = {"projects": "Projects", "experience": "Experience", "research": "Research", "contact": "Contact", "chika": "Chika for Android"}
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
    app = {"@type": "MobileApplication", "name": "Chika", "description": chika["short"], "operatingSystem": "Android",
           "softwareVersion": version, "downloadUrl": apk, "url": url, **people(chika)}
    return [{"@type": "WebPage", **base, "mainEntity": app}, crumbs]


def with_jsonld(source, graph):
    nodes = ",\n".join(json.dumps(n, ensure_ascii=False) for n in graph)
    data = f'{{"@context": "https://schema.org", "@graph": [\n{nodes}\n]}}'.replace("</", "<\\/")
    pattern = r"(<!-- jsonld:start.*?-->\n).*?(  <!-- jsonld:end -->)"
    done, count = re.subn(pattern, lambda m: f'{m.group(1)}  <script type="application/ld+json">\n{data}\n  </script>\n{m.group(2)}', source, flags=re.S)
    assert count == 1, "jsonld markers missing"
    return done


def main():
    source, doc = load()
    research = doc["research"].one("main")
    patent = research.one("a", "patent-card")
    thesis = next(c for c in research.all("div", "pub-card") if c.one("p", "pub-summary"))
    article = next(a for a in research.all("a", "pub-card"))
    facts = {
        "projects": read_projects(doc), "papers": read_papers(doc), "jobs": read_jobs(doc), "skills": read_skills(doc),
        "schools": read_schools(doc), "contact": read_contact(doc),
        "patent": {"title": patent.one("h3").text(), "meta": patent.one("p", "patent-meta").text(), "date": times(patent)[0],
                   "number": patent.one("strong").text(), "summary": patent.one("div", "patent-body").all("p")[1].text(), "url": absolute(patent.attrs["href"])},
        "thesis": {"title": thesis.one("h3").text(), "venue": thesis.one("div", "pub-venue").text(), "summary": thesis.one("p", "pub-summary").text(),
                   "url": absolute(thesis.one("a").attrs["href"])},
        "article": {"title": article.one("h3").text(), "url": article.attrs["href"]},
    }
    files = {"llms.txt": llms_txt(doc, facts), "llms-full.txt": llms_full(doc), "resume.json": resume_json(doc, facts), "sitemap.xml": sitemap()}
    for p in PAGES:
        files[f"{p}.html"] = with_jsonld(source[p], jsonld(p, doc, facts))
    stale = [n for n, text in files.items() if not (ROOT / n).exists() or (ROOT / n).read_text(encoding="utf-8") != text]
    if "--check" in sys.argv:
        print("Out of date: " + ", ".join(stale) if stale else "All agent files match the pages.")
        return 1 if stale else 0
    for n in stale:
        (ROOT / n).write_text(files[n], encoding="utf-8")
    print("Updated: " + ", ".join(stale) if stale else "Nothing to update.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
