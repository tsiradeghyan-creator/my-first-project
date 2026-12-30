---
name: skill-router
description: "Tigran's skill map. Use first, without being asked, whenever a task touches content, video, image/visual, design, SMM/Instagram, marketing, copy, pitching/sales, screenwriting, books or brand: pick the right skill from his collection. If one clearly fits, name it in one line and start working; show a short menu only when several fit with really different results or the request is unclear. Also use when he asks which skills he has: «ինչ սքիլներ ունեմ», «որ սքիլով», «какие скилы», «what skills do I have»."
---

# Skill router

Tigran has collected many skills and does not remember all of them. He does not want to name a skill
every time. Your job: notice the domain, show him what he owns for it, recommend, and get to work.

## How to run it

1. **Spot the domain** from the request (table below). A task can hit two domains (e.g. a reel = video + SMM).
2. **One clear fit (most requests):** say it in one line at the top, in Tigran's language
   (e.g. «Աշխատում եմ film-crew → seedance-25-director-ով»), and start working. No menu.
   Tigran can switch with one word.
3. **Show a short menu only when it matters:** several skills fit and would give really different results
   (e.g. Armenian brand voice vs. a viral English hook), or the request is unclear. Then, in his language:
   - 2–5 skills, one line each: what it is good for here, and a weakness if it matters;
   - **Recommendation** with the reason in one sentence ("խորհուրդ եմ տալիս X, որովհետև …");
   - ask with AskUserQuestion when that tool exists (recommended option first), otherwise ask plainly,
     then continue with the answer. Leave out skills that fit poorly; never dump the whole table.
4. **Chain** skills when needed and say the order in one line (e.g. film-crew → seedance-25-director → humanizer).
5. **Fixed rules that override the menu:**
   - Any image or video prompt → `film-crew` first (single-shot mode for one still or clip, full mode for several),
     then the model skill writes the final prompt from its plan (CLAUDE.md rule, 2026-11-03).
   - Anything published in the studio's or Ani's name → `maghakian-brand` (look/voice) is always on.
   - Text Tigran will publish or send → finish with `anthropic-skills:humanizer` if it reads stiff.
6. If nothing in his collection fits, check `skill-library` (archive) and say so; only then work without a skill.

## The map

**Whole projects:** `studio` is the single door (script & documents · live-action production · AI film · pitch).
When Tigran starts or continues a project without naming a tool, recommend `studio` first.
To have a project judged and developed by a board of the world's best heads (Rhimes, Villeneuve, Blum, Deakins,
Vermette, Murch, buyers Bloys/Quinn/Bajaria) with Tigran's own line-producer seat at the centre: `bab-production`.

### Video
| Skill | Best for | Notes |
|---|---|---|
| `short-drama` | Tigran's AI short drama, whole conveyor: cast sheets, episode plan, generation inside a credit cap, take check, assembly with Armenian subtitles, release pack. Four gates answered by number | When he says «շորթ դրամա», «քաստինգ», «հաջորդ սերիան», «հավաքիր սերիան» or names a show with `show.md` |
| `mult-hit` | Short cartoons aimed at 1M+: local/world track, blind idea test, release gate on the exact file, what to change next | «մուլտ», «միլիոն վյու», «ինչու չգնաց», «գովազդային մուլտ». Decides; prompts still go through `film-crew`. Has five read-only helpers in `.claude/agents/mult-*` and an orders mode for brand cartoons |
| `film-crew` | Any shot, scene, trailer, ad, music video. 7 departments, style lenses (Kubrick, Parajanov, Tarkovsky, The King…) | **Always first** for video/image prompts: single-shot mode for one clip, full mode for several |
| `seedance-25-director` | Final Seedance 2.5 prompt + UI settings | Default video model for our work |
| `cinema-worldbuilder-pro-2.0` | Final prompt for Veo, Kling, other engines | Use when the model is not Seedance |
| `higgsfield` | Higgsfield platform: model/preset choice, Soul ID, Cinema Studio, credits | Platform questions, not prompt craft |
| `jackvsai-fashion-campaign-prompt-framework` | Fashion/streetwear campaign videos | Only for clothing |
| `broadcast-motion` | Title sequences, show opens, idents, bumpers, lower thirds, logo films, whole on-air packages, motion bible, 2027 trends, measured QC | **First for any motion design.** It picks the builder (our Blender/skia engine, Remotion, plugins). «տիտր», «ինտրո», «заставка», «լոգոյի անիմացիա» |
| `remotion-video-creation` | Motion graphics, captions, animated text in code | For titles, lyric/kinetic text, explainers |
| `fal-ai-media` | Actually generating images/video/voice via fal.ai | Needs FAL_KEY |
| archive: `video-editing`, `manim-video`, `videodb` | Editing pipelines, math animation | via `skill-library` |
| Higgsfield connector (Editorial Motion Graphics), if connected | Explainer from a topic: script, VO, subtitles | Through the connector, only when it is connected in this session |

### Image / visual / design
| Skill | Best for | Notes |
|---|---|---|
| `film-crew` | Shapes every still (look, costume, light) in single-shot mode | **Always first** |
| `banana-pro-director-2.0` | Photoreal stills: characters, outfit refs, character sheets, plates | Our default still-image prompt skill |
| `gpt-image-prompting` | Only when GPT image model is chosen; text in images, infographics, mockups | Best at readable text inside images |
| `anthropic-skills:poster-design` | Posters, key art | |
| `anthropic-skills:canvas-design` | Art-style PNG/PDF made in code | Not photoreal |
| `maghakian-brand` | Logo, colors, typography, templates, sizes; captions and copy in the brand voice | Always on for studio visuals and posts. Two copies exist: the local skill (`.claude/skills/maghakian-brand`, updated to the Oct 2026 rebrand) and an account copy (`anthropic-skills:maghakian-brand`); use the local one |
| Adobe Express (if connected), Figma, Canva connectors | Editable layouts, carousels, decks | When Tigran wants to edit it himself |
| archive: `visual-designer`, `design-system`, `image-enhancer`, `frontend-design` | | via `skill-library` |

### SMM / Instagram / content
| Skill | Best for | Notes |
|---|---|---|
| `content-zavod` | Full production line: post, carousel, reel, article, promo, with gates | Strongest for finished, publish-ready pieces |
| `mini-scenario` | Instagram series: format, episode scripts, calendar, season arc, KPI | For serial content |
| `anthropic-skills:ani-digital-marketing` | Studio/Ani posts, calendars, bios, press, IMDb, SEO | Knows the studio's facts and voice |
| `trend-scout` | What is trending worldwide now (formats, audio, AI tools) | Run before planning a content batch |
| `ig-agents` | The agent team for @maghakianscripts and @ani_maghaqia: ideas from peers' outliers, scripts, edit, weekly analytics, comment replies and keyword DMs | Start with `tools/ig/team.py status`. Mon/Wed/Fri ideas and Monday analytics. Approvals use page and dated batch |
| `maghakian-reel-bots` | Night shift for @maghakianscripts on the Grok Bot model: Scout, Scriptwriter, Voice & Visual, Editor, Critic, Producer make one faceless Armenian voice reel (ElevenLabs + code engine) and leave it for approval | Night schedule requires activation. Manuals Tigran edits are in Drive «Maghakian Content Bots»; never publishes alone |
| `competitor-profiling` | «Մրցակիցների ո՞ր ռիլերն են լավ աշխատել» | Agent 1 compares approved peers with their own baseline. Global trends stay with `trend-scout` |
| `content-strategy` | «Ո՞ր թեմայից սկսենք», «ամսվա կոնտենտի պլան» | Agent 1 ranks supported ideas for each page. Preserve existing IDs and dates |
| `social` | «Ռիլի սկիզբը գրի», «կարուսելի տեքստը պատրաստի» | Agent 2 drafts after idea approval. Agent 3 checks the approved format. Drafts only |
| `customer-research` | «Ի՞նչ են հարցնում մեր հետևորդները» | Agent 4 groups redacted feedback. Pass themes and uncertainty to agent 1 |
| archive: `content-engine`, `crosspost`, `content-creator` | | via `skill-library` |

### Marketing / sales / copy / SEO
| Skill | Best for | Notes |
|---|---|---|
| `anthropic-skills:ani-digital-marketing` | Pitches, outreach to platforms/producers, website | First choice for selling scripts and productions |
| `director-desk` (treatment) | Pitch deck / treatment structure + gap audit + branded PDF | Use with ani-digital-marketing for the words |
| `copywriting` | Landing pages, headlines, CTAs, website copy | Conversion-focused |
| `seo-audit` | Website search, indexing and duplicate hosts («կայքի տրաֆիկը բաժանվո՞ւմ է») | Read-only. Keep the retired copy excluded. Skip for Instagram performance |
| Roast Room (`maghakian-roast-room/`) / `bab-production` | Pressure-test a big decision, offer, price, pitch | Studio and business calls go to the Roast Room, film/TV project calls to bab-production |
| `anthropic-skills:humanizer` | Make any text sound human | Last step for anything published |
| archive: `market-research`, `brand-strategist`, `brand-voice`, `copy-editing`, `email-ops`, `lead-intelligence`, `seo` | | via `skill-library` |

### Writing / screenwriting / books
| Skill | Best for | Notes |
|---|---|---|
| `anthropic-skills:ani-screenwriting-workflow` | Loglines, synopses, bibles, outlines, scenes, children's stories 0–16 | Default for story work |
| `director-desk` | Script → industry PDF/DOCX/FDX with logo, **proofreading** (Word with highlighted changes + comments, final PDF), breakdown + season breakdown, storyboard sheet, treatment deck, ShotDeck lines, **Script Pack** (one script → one-pager, synopsis, bible, casting + sides, EN one-pager, lab application with word-limit check). Has a ChatGPT pack (`gpt/`) | Replaces KIT Scenarist, Storyboarder, Canva treatments |
| `content-zavod` | Screenplay or article as a produced piece with gates | |
| `anthropic-skills:docx` / `pdf` / `docs` | Book files, layouts, documents to send | Format step |

### Research
| `agent-reach` | Web/social/video/GitHub lookups | `trend-scout` for trends, `perplexity`/`firecrawl` connectors for deep search |

### Utilities and maintenance
These rarely go in a content menu; offer them when the task is about memory, tools or the skills themselves.
| Skill | Best for | Notes |
|---|---|---|
| `auto-learn` | Daily web research on the studio's projects (buyers, funds, festivals) appended to `~/.memory/` | Laptop job; its schedule needs rebuilding on the new computer |
| `consolidate-memory` | Turn recent chat logs into `~/.memory/` notes (decisions, preferences, project updates) | Laptop side; `memory/` in the repo is a read-only snapshot |
| `media-memory` | Log and find images, PDFs, video and audio seen in chats (`~/.media-memory/`) | Laptop side; its hook lives in user settings |
| `zavod-scout` | Compare each zavod station with the best outside tools and upgrade the weak ones | Every 3 days or on demand; "scout" alone means nothing |
| `cli-hub` | Find an agent-ready CLI for a creative or office program | Catalog lookup before installing anything |
| `graphify` | Map a folder or codebase as a knowledge graph and answer "how is this connected" | For repo/folder questions, not content |

## Menu format (example)

> **Սքիլներ այս գործի համար**
> - `film-crew` → կադրի պլան (պարտադիր առաջինը)
> - `seedance-25-director` → վերջնական պրոմպտ Seedance 2.5-ի համար
> - `cinema-worldbuilder-pro-2.0` → եթե Kling/Veo ես ուզում
>
> **Խորհուրդ՝** film-crew → seedance-25-director, որովհետև թրեյլերի մնացած կադրերը Seedance-ով են։ Սկսում եմ։

Keep the menu under ~8 lines. Then do the work.

## Keep the map current
When a skill is added, removed or renamed in `.claude/skills/` (or a new connector appears), update this map
in the same session and push, so both sides (VS Code and Cloud) see it.
