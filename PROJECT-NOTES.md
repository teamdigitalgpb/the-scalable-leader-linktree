# Project Notes: The Scalable Leader Linktree

Read this first on any device, in any editor. Update the **Log** at the end of every work session, then commit and push.

**Working rule:** `git pull` before you start. Commit and `git push` when you stop.

---

## What this is

JC's link-in-bio page for The Scalable Leader. Each tab sends visitors to one clear next step: book, buy, learn, or get in touch.

## Where it runs

| Piece | Where |
|---|---|
| Live page | GHL funnel **LINKTREE - TSL** (steps "LInktree" and "Strategy Call"), `linktree.thescalableleader.net` (moved from `grow.thescalableleader.net/linktree` on 2026-12-16; old addresses redirect) |
| Strategy Call page | Same funnel, step `/strategy-call` (live 2026-11-18) |
| Source of truth | This repo. Edit `index.html`, `strategy-call.html`, `css/style.css`, then rebuild the GHL files |
| GHL paste files | `ghl/`: how to paste them is in `ghl/SETUP.md`; rebuild with `python3 ghl/build_ghl.py . ghl` |
| Final address | `linktree.thescalableleader.net` (live 2026-12-16). The earlier `links.` name was never created; tell JC about the change |

**Decision 2026-11-17: the linktree is GHL-based.** The earlier plan to host it on JC's Vercel (`HOW-TO-USE.md`, `api/`, `request-access.html`) is no longer the plan. Those files stay for reference only.

GHL limitation: the Custom HTML element does not run `<script>` and strips `<style>`. CSS goes in the funnel's Head Tracking Code; the element holds body HTML only.

## Tabs (JC's order, approved 2026-11-06)

| # | Tab | Goes to | Status |
|---|---|---|---|
| 1 | Book a Strategy Call (featured) | `/strategy-call` → GHL calendar *TSL Consulting Call* ($350, 1 hr) | Built; reschedule up to 2 hrs before; focus question: leadership, organization or wealth development |
| 2 | Business & Wealth Consulting | www.thescalableleader.net | Live. Subtitle "Consulting and coaching" |
| 3 | Books & Journals | journals.thescalableleader.net | Live. Subtitle "Leadership journals & diaries". Journals only: RVPT stays off the linktree (JC, Sept 2026) |
| 4 | Business Software | app.thescalableleader.net/intake | Live |
| 5 | Courses & Programs (was Real Estate Agent Course) | resources.thescalableleader.net/courses | Later: our own Legacy page ($197 one-time, Tool Kit bonus, 14-day money-back) |
| 6 | KFTK Inc | link pending from JC | Held out of the GHL page until the link arrives |
| 7 | Contact Us | grow.thescalableleader.net/contactpage | Live |

## Task board

Two people work on this at different hours. Claim a task by putting your name in **Owner** and pushing, so the other person doesn't start the same thing. Rules are in `AGENTS.md`.

| # | Task | Owner | Status |
|---|---|---|---|
| 1 | Paste the GHL files into the LINKTREE - TSL funnel and publish | glez | Done 2026-11-18 (visual check on phone/desktop pending) |
| 2 | Social icons: keep The Banks Team YouTube and Instagram, or switch to TSL channels | glez | Resolved (keep Banks Team channels for now) |
| 3 | KFTK Inc link | JC | Waiting |
| 4 | GoDaddy Delegate Access: get it set up, stray Cloudflare nameserver entries removed (done 2026-11-18); next: add `links.thescalableleader.net` (GHL domain first, then the CNAME) | glez | In progress |
| 8 | Tab tracking: tag each lead with the tab they came from (`linktree:<tab>`). Design in progress, see Log | glez | In progress |
| 9 | Ask JC: (a) does the Business Software app already send its users to GHL with a tag? (b) where does the app's code live (which GitHub account)? Cloudflare Pages only hosts it | glez | To ask JC |
| 10 | Books & Journals capture page: new GHL step with a short form that invites people to leave their details, plus a small "Just browse" link to the bookshop; tag `linktree:books-journals` | glez | Approved, build after go-live |
| 11 | Add the RVPT Lulu listings to journals.thescalableleader.net (repo `theleadersjournal`) | glez | Later |
| 5 | GHL: Strategy Call booked workflow (confirmation email + SMS day before), 2-hour reschedule cutoff, focus-area question on the booking form, linktree lead tag | open | To do |
| 6 | Legacy Course page: research (course in GHL, email and SMS campaigns, JC's marketing docs) | open | To do |
| 7 | Books & Journals subdomain (Regal, journals, RVPT lanes): research | open | To do |

JC's full answers: `blueprint/JC-answers-2026-11-06.txt`. Open `blueprint/TSL-Linktree-Blueprint.html` in a browser to see them in the questionnaire.

## Log

- 2026-12-18 (glez): Blueprint for JC extended: RVPT book is for buyers only (RVPT course or a bundle with RVPT), with new questions on delivery (portal members page recommended), the public rvpt.pages.dev page and the book's name; new views "How your business works together" (ecosystem, the plan to refine) and "How the builds are going" (status overview as of 18 Dec). JC's 6 November answers untouched. rvpt.pages.dev is not linked from the linktree, Courses page or journals site; it is the RVPT book (four Lulu editions), separate from the RVPT Leadership Coaching program.
- 2026-12-16 (glez): Added `ghl/main-menu-button.html`, one floating "Main Menu" button (inline style, no script, one label edit) for the sites we do not build: main website, journals, software app, contact page. Added to the JC blueprint (The plan view: copyable snippet and one approve question per site). JC note drafted locally, not sent. Nothing changed on JC's sites.
- 2026-12-16 (glez): Every page we build now ends with a "Back to Main Menu" button to the linktree (Courses, Wealth Matrix), and the Strategy Call page's top link reads "Back to Main Menu" instead of "All links". Rebuilt the GHL files. Needs a re-paste in GHL: the resources head code, the Courses and Wealth Matrix elements, and the Strategy Call element, then Publish.
- 2026-12-16 (glez): Resources pages nav link renamed from All links to Main Menu (pushed). Hub card 5 is live as Courses & Programs. Courses and Wealth Matrix pages are live and styled (Wealth Matrix step path fixed from wealth-matrix-5680 to wealth-matrix). Blueprint (interactive HTML and build-plan.md) updated for JC: new Plan view with outcomes, expectations and recommendations; cards reordered to the live order and renamed; new questions added with new ids; JC's 6 November answers untouched.
- 2026-12-16 (glez): The hub moved to **linktree.thescalableleader.net** (funnel LINKTREE - TSL, domain switched in its Settings, default page = the hub step). The old addresses grow/linktree, /links-6822, /links-page and /strategy-call now 301 to it (GHL URL Redirects, Specific Path, query tags kept). Tested live. `grow` front page, pre-coaching, rvpt, resources and journals unchanged. The `links.` name noted below was never created. Rebuilt the resources pages so "All links" points to the new address (re-paste needed).
- 2026-12-15 (glez): Card 5 retitled "Courses & Programs" ("Leadership, wealth and real estate") and pointed at resources.thescalableleader.net/courses (`utm_campaign=courses`). Source and GHL paste files rebuilt. NOT pasted into the live GHL linktree yet: wait until the Courses page is published and styled. Real estate stays reachable from the bottom of the Courses page.
- 2026-12-15 (glez): Made the Legacy Coaching button on the Courses page bolder. Preview only; not pasted into GHL yet.
- 2026-12-15 (glez): Program buttons on the Courses page now carry full names, two lines each. Preview only; not pasted into GHL yet.
- 2026-12-15 (glez): Courses page redesigned so each program in a bundle sits under its own column, with even buttons. Preview only; not pasted into GHL yet.
- 2026-12-15 (glez): Courses page regrouped: the three programs, then the two bundles, then real estate on its own. Preview only; not pasted into GHL yet.
- 2026-12-15 (glez): Real estate card button on the Courses page now reads "Join Legacy Coaching". Not pasted into GHL yet.
- 2026-12-12 (glez): Clarified the JC handoff: do not create two public review pages. The broad Ecosystem Evaluation is the only published review; `TSL-Circle-and-Software-Proposal.html` is interactive but local-only. Consolidate its relevant Circle/Software details into the comprehensive review or a linked chapter and share one JC review link. Prepared the local Claude Code start file at `Project - TSL/TSL Ecosystem Plan for JC/CLAUDE-CODE-HANDOFF.md`. No live GHL or DNS change.
- 2026-11-17: GHL direction set. GHL files rebuilt from the approved version and pixel-checked (≤0.5/255 difference on Strategy Call). All 11 destinations returned 200. Repo history replaced on GitHub with the clean version, so every device starts from the same copy.
- 2026-11-17: Added `blueprint/` (JC's questionnaire with his answers baked in, a redacted answers file and the build plan), `AGENTS.md` (working rules for both devices) and the Task board.
- 2026-11-17: Revamped Linktree cards based on JC's answers: refined Books & Journals subtitle to include RVPT curriculum, journals & books; updated Real Estate Agent Course to "Scale your real estate practice into a business"; confirmed KFTK Inc casing ("Faith Based Opportunities"); verified social channels (retaining Banks Team YouTube/Instagram); updated GHL paste and preview files.
- 2026-11-17: Comprehensive review of all JC answers: applied `?utm_source=linktree` to Business & Wealth Consulting to enable GHL lead tagging as requested; connected KFTK, Inc. to enquiry/contact page to allow speaking/curriculum/Regal Package enquiries; synchronized GHL elements and previews via `build_ghl.js`. All 7 cards active in exact approved sequence with zero confidential information exposed.
- 2026-11-18 (glez): Every tab link now carries a label: `?utm_source=linktree&utm_campaign=<tab>` (consulting, books-journals, business-software, real-estate-course, kftk, contact-us; strategy-call on the booking button). This is the base for tagging leads by tab in GHL. All links tested 200. GHL files rebuilt. Funnel is named **LINKTREE - TSL** in GHL (not "LINKTREE Classic").
- 2026-11-18 (glez): Open for glez to confirm: KFTK now points to the Contact page (JC's answer was "TBD"), and the social icons were marked resolved. Both were decisions for glez/JC. Per `AGENTS.md`, ask before changing JC's answers.
- Note: `ghl/build_ghl.py` stays the main build script. `ghl/build_ghl.js` (added on the other device) gives the same result, with different line endings only.
- 2026-11-18 (glez): GoDaddy access is glez's task. A DNS check today found the two Cloudflare nameserver entries still in GoDaddy's DNS (unchanged since Aug 21), so that cleanup is still open and goes with the same access.
- 2026-11-18 (glez): The Linktree step answers at both `/linktree` and `/links-page` (same step ID), so one update covers both. The step editor has a separate **Publish** button.
- 2026-11-18 (glez): **Live GHL change:** created step **Strategy Call** (`/strategy-call`, also answers at `/strategy-call-page`) in LINKTREE - TSL, added a Code element with `ghl-paste-2-element-strategy-call.html`, and published. Verified live: content and labelled booking link present. Styling arrives with the Head-code swap.
- 2026-11-18 (glez): **Live GHL change: the new linktree is live.** Pasted the new element into the Linktree step and published. Funnel Settings: Head tracking code replaced with `ghl-paste-1-head.html`, Body tracking code cleared, saved. Verified live: `/linktree`, `/links-page` and `/strategy-call` all serve v2 with no August code; all labelled links present. August version kept in `ghl/archive-2026-08-original-clone/` for rollback.
- 2026-11-18 (glez): Fixed a white strip at the top of the live page (GHL section/row/column top padding). Added rules to both build scripts: page background navy, and no top/bottom padding on the wrappers around `#tsl-tree`. Head code rebuilt; needs re-pasting into Head tracking code.
- 2026-11-18 (glez): **Live GHL change:** re-pasted the Head tracking code with the white-strip fix. Verified live on `/linktree` and `/strategy-call`.
- 2026-11-18 (glez): GoDaddy DNS: removed the two stray Cloudflare NS records (35 → 33 records). Verified from outside: only GoDaddy's ns71/ns72 left; website, www, app, grow, journals, portal and email records all resolve; sites load.
- 2026-12-03 (glez): Books & Journals card now says "Leadership journals & diaries" and opens journals.thescalableleader.net (was the .vercel.app address). RVPT left off on purpose: JC wants the RVPT book reached only by course buyers and webinar attendees, through a private page. Email icon is now a plain mailto link (the old Gmail compose link sent non-Gmail visitors to a Google sign-in). GHL: only the Linktree step's element needs re-pasting; head code unchanged.
- 2026-12-13 (glez): Added `ghl/resources/` (build script and GHL paste files for the Courses and Wealth Matrix pages). Not pasted into GHL yet. Journals and the RVPT books keep their own sites.
- 2026-12-24: Blueprint: removed the 'which GHL account' question (decided: The Scalable Leader sub-account); intro reads 'Answers from 6 November 2026'. JC note draft updated for new views.
- 2026-12-24: Blueprint: removed the 'which GHL account for new buyers' (leg_state) question too; all GHL work is in The Scalable Leader sub-account. JC's earlier answer stays in the file, unused.
- 2026-12-25: build-plan: Banks Team TX/LA noted as where the Legacy courses live only; linktree work stays in The Scalable Leader sub-account; legacycoachingco.com no longer tied to JC's resources.
- 2026-12-25: build-plan and vault copy updated to the current plan; /linktree on the hub domain is the funnel step's own path, root serves the hub.
- 2026-12-26: Blueprint: per-answer dates and Updated tag; intro says answers are JC's from the last time he answered.
- 2027-01-01 (glez): Courses & Programs moved from resources. to courses.thescalableleader.net (CNAME added at GoDaddy, funnel relinked in GHL, root opens the Courses page). Linktree card 5 now opens courses. (live, source label arrives). resources. is empty and reserved for free coaching resources. The Courses funnel in GHL is renamed Courses and Programs. Blueprint: removed the two questions that the ecosystem review also asks (resources and the RVPT book now live in one place each). The new Courses, Wealth Matrix and Strategy Call elements (Main Menu wording) are still to be pasted.
- 2027-01-01 (glez): Fixed the unstyled 'Reserve your session' button on the Strategy Call page. The generator (ghl/build_ghl.py) was dropping the gold .submit-btn rules together with the unused access-form block; it now keeps them. New head code must be pasted into the LINKTREE - TSL funnel's Head tracking code.
