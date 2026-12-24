# How AI engineers' sites are read, and what this site takes from it

24 December 2026. Findings from reading other people's sites and what people who hire engineers have written. This is the public edition: it keeps the patterns, the sources and the changes for this site. Fuller working notes are kept privately.

## How this was done

- 62 personal sites of AI, LLM and ML engineers were opened; 25 were written up. They were read at 1440x900 and on a phone-sized screen.
- 28 pages from 19 sources on the hiring side were opened; 12 sources were written up.
- **Read** means the page was opened on 24 December 2026 and the words were there. **View** means a conclusion drawn from that, which could be wrong.
- No one signed in anywhere, and nothing was sent to any site.

## The short answer

**View.** This site has the proof, but no line says what the proof adds up to. The thread is already in the work: agents whose work people can check, and plain words about where they fail. Three sign-offs on a pitch deck. A source for every claim. A cheaper model turned down because it lost facts. A test of his own that turned out to be wrong.

## What the 25 sites have in common

Counted from the first screen, except where the row says otherwise.

| What a visitor sees | Read: how many of 25 | Read: this site on 24 December |
|---|---|---|
| A role, in words | 24 | Yes |
| The current employer or team, by name | 13 | Yes |
| A claim about the quality of the work, such as measured, reliable or in production | 12 | Half: it describes the platform, not the person |
| Own failures or limits, on any page opened | 7 | Yes, clearly |
| What to write to them about, on any page opened | 9 | Yes |

**View: what the strong ones do.**

1. The first sentence gives a reason to care, as well as a job title.
2. A number sits next to its limits.
3. A case study opens with a few hard facts, then says what didn't work.
4. An unusual past becomes an argument for the present job.
5. Private work is still told, at a high level.

Words like "reliable" and "evals" are common now, so they don't set anyone apart. Work that people can check is a narrower claim.

## Five to learn from

| Site | What to copy (view) |
|---|---|
| Marcos Saade, https://marcossaade.github.io/ | One promise, then figures, then what didn't work. Read: "And I back every claim with a measurement." |
| Harrison Jansma, https://harrisonjansma.com/summarization | How to tell an employer's work without breaking confidence. Read: the page says up front what it leaves out. |
| Alex Strick van Linschoten, https://alexstrick.com/about.html | How an unusual past becomes the reason to trust the work. Read: "Reading an agent's trace is source criticism". |
| Stanisław Wasilewski, https://stanislaw-wasilewski.pages.dev/ | Job first, then projects, then a plain list for the rest. |
| Martin Nolan, https://martinnolan-dev.netlify.app/ | A calm tone, and a result that admits its own limits. Read: "One run, so a signal rather than a benchmark." |

Also useful: Eugene Yan (https://eugeneyan.com/about) repeats nearly the same sentence about himself across his site. Chip Huyen (https://huyenchip.com/) says what she does in seven words and uses one personal detail, once. Daniel van Strien (https://danielvanstrien.xyz/) puts the finding in the title of each post.

## What people who hire say

| Question | Answer (view, from the sources below) |
|---|---|
| How long do they spend? | Between 30 seconds and two minutes on a resume. No measured time was found for a personal site. |
| What do they look at first? | Current job title, employers and schools. |
| What makes them write to someone? | One piece of writing with real insight, something people actually use, and being easy to find online. |
| What puts them off? | Keywords with nothing behind them, text that reads as written by AI, dead links, numbers with no baseline. |

**Read, the sources.**

- Louis-François Bouchard, 2026: "One polished project with evaluation, deployment, monitoring, and an honest README is stronger than several generic demos." Red flags: "No baseline", "Incorrect technical claims", "Dead repositories". https://www.louisbouchard.ai/what-i-look-for-when-hiring-ai-engineers/
- Nathan Lambert, 2026: "One excellent blog post can signify real, rare understanding." https://www.interconnects.ai/p/thoughts-on-the-hiring-market-in
- Anthropic careers page: "If you've done interesting independent research, written a thoughtful blog post, or contributed to open source, put that at the top of your resume." https://www.anthropic.com/careers
- Gergely Orosz, The Pragmatic Engineer, 2026 (free part): a head of engineering finds resumes mention "RAG, evals, inference… but when digging deeper there is little substance." https://newsletter.pragmaticengineer.com/p/tech-jobs-market-in-2026-part-3-hiring
- PostHog's hiring handbook: they want people who "have built things agents actually use", and "Side projects count." https://posthog.com/handbook/people/hiring-process/engineering-hiring
- James Brady, Elicit, 2024: "evidence of creative and original prototypes is a huge plus". https://elicit.com/blog/how-to-hire-ai-engineers
- Eugene Yan and Jason Liu, 2024: "a basic understanding of evals is key for anyone building ML-powered products". https://eugeneyan.com/writing/how-to-interview
- CodePath survey reported by Fortune, 2025, more than 200 engineering leaders: side projects or portfolios were named by 38%, public code by 34%. https://fortune.com/2025/12/18/tech-hiring-slow-but-not-fully-stalled-exclusive-codepath-data-new-secret-to-land-tech-role/
- Aline Lerner, interviewing.io: 76 recruiters spent "an average of 30 seconds" per resume, mostly "skimming for recognizable companies and schools". https://interviewing.io/blog/why-resume-writing-is-snake-oil
- Alishah Novin, 2022: "List it all so I can see it, consume it, and move on." and "Pin your projects". https://hackernoon.com/faqs-for-a-software-engineering-hiring-manager-part-3-of-5-portfolios-and-githubs
- People who hire, on Hacker News: "I want to see good case studies of previous work". https://news.ycombinator.com/item?id=40860643

**Read, the other side.** Aline Lerner also writes: "In general, side projects are useless for getting in the door." A commenter on Hacker News: "No manager spends their time looking at that."

**View.** A personal site rarely wins the first look. It does its work once someone already has the name, from a message, an introduction or a resume. So it should make that second look quick and convincing.

## What this site takes from it

Each suggested sentence uses only facts already on the site.

1. **One sentence about the work, used everywhere.** "I build AI agents whose work people can check." Home, the share preview, the resume and the GitHub profile describe the same person in five different ways today.
2. **The current job straight after the first screen.** It starts on the third screen on a desktop and about the sixth on a phone.
3. **A case study of the current job, at a high level.** No client names, no internal details, no amounts of money. Jansma's page is the model.
4. **A GitHub profile that matches the site.** Current city, the same sentence, the main projects pinned.
5. **Testing made easy to find.** The CLAN case study mentions its test run without linking to the scorecard it publishes. The dissertation's story of a score that was wrong deserves its own short article.
6. **The best measured result on the first screen.** 66x less reading-order error on two-column pages, with its baseline one click away.
7. **A clearer line about what to write to him about.**
8. **The resume, the site and GitHub saying the same thing.** Bouchard lists "Incorrect technical claims" as a red flag, and one mismatch is enough.
9. **Skills tied to proof.** A skill followed by the piece of work that shows it.
10. **The kitchen used once, as the argument.** In a kitchen someone checks every plate before it goes out. Strick van Linschoten does the same with fifteen years as a historian.

## What the site already does better than most

1. It says what went wrong. Only 7 of the 25 admit a limit on the pages opened.
2. Its numbers come with a baseline.
3. There are things to try in the browser, with no sign-in.
4. Partners get plain credit.
5. It explains hard things simply.
6. Role, employer and city are on the second line. Only 13 of the 25 name a current employer or team on the first screen.
7. It is light: about 305 KB for Home, against a middle value of 507 KB for the 25.
8. AI assistants can read it, through `llms.txt`.
9. Contact is easy from every page.
10. Links work: 47 addresses were tested.

## What could not be checked

- LinkedIn and Medium, which block automated reading.
- How long anyone spends on a personal site. The timings found are for resumes.
- The readings of this site are one reader's, not those of people who hire.
- No first-hand account from an Irish hiring manager was found.
