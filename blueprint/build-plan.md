---
tags:
  - project
  - blueprint
status: draft
updated: 2026-12-16
---

> **Note 2026-11-17:** the linktree is now GHL-based. Hosting in section 5 (Vercel) is superseded; see `PROJECT-NOTES.md` for the current status.

# TSL Linktree — Blueprint

How the linktree works, what each tab is for, and what's left to build. Working document: update it as each piece is finished.

Build notes and history: TSL Linktree

**JC questionnaire + tap-through simulation:** `Projects/TSL/Linktree Blueprint for JC/TSL-Linktree-Blueprint.html` (37 questions; JC downloads answers as a .txt and sends it back). Keep sections 3–7 here in sync with it.

---

## 1. What the linktree is for

The one page every client goes to. One address for every bio, email signature and QR code. Each card has one job and sends the visitor to **one clear next step**: book, learn, read, request, enroll, serve or ask.

**Address:** `linktree.thescalableleader.net` (live since 2026-12-16; it replaced the planned `links.` address, and every older address forwards to it)

**Outcome:** a visitor becomes a booked call, an enrolled client, a reader or a lead, with no dead ends. Every page has a **Main Menu** link back to the linktree, and every link carries a source label so GHL shows which card sent each lead.

**Recommended path:** Linktree, Strategy Call, one recommended program, client portal. The Strategy Call is the front door for anyone unsure; the other cards serve people who already know what they want.

## 2. How it fits together

```mermaid
flowchart TD
    V([Visitor from bio / QR / email]) --> L[TSL Linktree<br/>linktree.thescalableleader.net]

    L --> T1[Book a Strategy Call]
    L --> T2[Business & Wealth Consulting]
    L --> T3[Books & Journals]
    L --> T4[Business Software]
    L --> T5[Courses & Programs]
    L --> T6[KFTK, Inc.]
    L --> T7[Contact Us]

    T1 --> SC[Strategy Call page] --> CAL[JC's GHL calendar<br/>paid at booking]
    T2 --> W1[thescalableleader.net] --> CAL
    CAL --> CALL[Call with JC] --> REC[One recommended program]
    T3 --> J[journals.thescalableleader.net] --> LULU[Lulu]
    T4 --> F[Request Access form] --> GHL1[GHL contact, tagged]
    T5 --> CP[resources.thescalableleader.net/courses]
    CP --> P1[RVPT] & P2[Copyrighted Leadership] & P3[Wealth Matrix]
    CP --> B1[Mini-Bundle] & B2[Complete Package]
    CP --> RE[Legacy Real Estate Coaching]
    P1 & P2 & P3 & B1 & B2 & RE --> EN[Enroll page] --> PORTAL[Client portal]
    REC --> CP
    T6 --> K[KFTK page, to build]
    T7 --> CT[Contact page]
```

## 3. The cards, in live order

| # | Card | Purpose | Goes to | Status | To finish |
|---|---|---|---|---|---|
| 1 | **Book a Strategy Call** (featured) | Private one-hour paid session ($350), so only serious prospects book | `/strategy-call` on the linktree address, then the GHL calendar **TSL Consulting Call** | 🔵 Page built, calendar works | JC approves copy; confirmation and reminders (day before and 2 hours before) |
| 2 | Business & Wealth Consulting | Learn how JC coaches, then book JC's calendar | `thescalableleader.net` | 🟢 Live | Proposed: "Book with JC" as the main button on the same calendar as the Strategy Call; application stays as a quiet second option |
| 3 | Books & Journals | Books and journals, bought on Lulu | `journals.thescalableleader.net` | 🟢 Live | JC's lanes: Regal book, journals, RVPT curriculum |
| 4 | Business Software | Introduce the software; collect access requests | `app.thescalableleader.net/intake` | 🟡 Form built | Requests go into The Scalable Leader GHL account; reply time |
| 5 | **Courses & Programs** | Compare the three programs, the bundles and the real estate course; enroll | `resources.thescalableleader.net/courses` | 🟢 Live (2026-12-16) | Full test enrollment; price decision; sign-up box; free vs paid Legacy question |
| 6 | KFTK, Inc. | Ministry: speaking, curriculum, the book Regal | Contact page for now | ⚪ Waiting on JC | A dedicated page, who builds it |
| 7 | Contact Us | General enquiries | `grow.thescalableleader.net/contactpage` | 🟢 Live | None |
| — | Social row | YouTube, Instagram, email | Banks Team channels, `support@` | 🟢 Live | Confirm the channels |

Wealth Matrix has its own page (`/wealth-matrix` on the resources address), reached from the Courses page rather than from its own card.

**Way back from every card.** Pages we build (Strategy Call, Courses, Wealth Matrix) have a "Back to Main Menu" button built in. Other sites get one floating button, `ghl/main-menu-button.html`: pure HTML with inline style, one edit (the site label). The main website, the journals site and the software app need JC's go-ahead; the contact page (also used by KFTK for now) is added in GHL.

## 4. Legacy Real Estate Coaching (a section of Courses & Programs)

**What we know**
- The course is **Legacy Course** in GHL, sub-account **The Banks Team Advisors LA**. It has 6 members and 5 modules, and starts with *Phase 1: Building Your System (Marketing & Operations)*.
- The same courses also exist in **The Banks Team Advisors TX**. These two sub-accounts only hold where the courses live today. All linktree work (forms, leads, tags, workflows) is in **The Scalable Leader** sub-account.
- Payments do **not** run through GHL. JC's own sites and software take payments and subscriptions, and GHL only delivers the course.
- Related courses in LA: **LEGACY TOOL KIT** (0 members) and **Agency Accelerator Course** (0 members).

**The journey to build**

```
Linktree tab → Legacy landing page → Enroll button → JC's payment site → access to the course in GHL
```

**Landing page: proposed sections**

1. Hero: who it's for and the outcome, with the TSL contrast headline
2. The problem agents face
3. What's inside: the 5 phases, from the GHL outline
4. Who JC is: credibility
5. What you get: lessons, quizzes, DISC assessment, live sessions
6. Testimonials, if any exist
7. FAQ
8. Enroll button → JC's payment page

**Home (updated 25 Dec):** Legacy Real Estate Coaching is a section of the Courses & Programs page at `resources.thescalableleader.net/courses`, with its own Join Legacy Coaching button. This section stays as the content checklist for that section.

**Needed before building**
- [ ] Address of JC's payment page for Legacy
- [ ] How a buyer gets into the GHL course after paying (automatic or manual)
- [ ] LA or TX? Which sub-account does a new buyer go into, and does it depend on their state?
- [ ] Full module list (screenshot of the outline, all 5 modules expanded)
- [ ] Price and what's included (or leave the price off the page)
- [ ] Testimonials and JC's bio or credentials
- [ ] Should the Tool Kit and Agency Accelerator be on the page, or kept for later?

## 4a. Strategy Call — GHL setup

| Piece | Status | Detail |
|---|---|---|
| Calendar **TSL Consulting Call** | ✅ Exists | 1 hr, $350 taken at booking. Check rescheduling is on and JC is host |
| Workflow **TSL Strategy Call – Booked** | To build | Trigger: appointment booked in that calendar → tag `strategy-call-booked` → confirmation email now → wait until 1 day before → SMS reminder |
| Texting | Check | Sub-account texting number must be A2P-registered; booking form must collect phone |

Build the workflow with GHL's AI workflow builder, using the prompt in the blueprint file (Strategy Call tab → "How it's set up in GHL"). Review every step before publishing.

## 4b. Legacy Course page — sub-blueprint

Lives inside the Courses & Programs page (see above), same look as the linktree.

| # | Section | Content source |
|---|---|---|
| 1 | Hero: headline, promise, Enroll | JC: who it's for, biggest result |
| 2 | The problem | JC: 3 biggest struggles of agents |
| 3 | What's inside: 5 phases | GHL course outline (LA) |
| 4 | Your teacher | JC's bio |
| 5 | Results | Testimonials |
| 6 | The offer | Price/plan, what's included, Tool Kit / Agency Accelerator decision |
| 7 | Guarantee + FAQ | JC |
| 8 | Final Enroll | — |

**Access setup (JC picks one):** All in GHL (recommended: checkout + automatic access) · his payment site connected to GHL · his payment site with access added by hand.

## 4c. Business Software page — sub-blueprint

| # | Section | JC answers |
|---|---|---|
| 1 | Hero | What best describes the software |
| 2 | Who it's for | High-end family businesses |
| 3 | The problem | What families deal with today |
| 4 | What makes it different | vs the market |
| 5 | The software | Each product + one line |
| 6 | Privacy and trust | How family data is protected |
| 7 | Request access | Form already built; access: invite-only / waitlist / open |

## 4d. KFTK, Inc. — JC builds it

Not built by glez. The blueprint file gives JC a 4-step kit and an AI page-builder prompt that fills in from his answers. When his page is live he sends the link and we point the tab to it.

## 5. Hosting and ownership

| Piece | Where | Owner |
|---|---|---|
| Code | This GitHub repo | glez builds |
| Hosting | The hub and the course pages are GHL funnels in The Scalable Leader sub-account. The repo's Vercel copy only holds the source and this blueprint | glez builds |
| Address | `linktree.thescalableleader.net` (live). Pages: `resources.thescalableleader.net`. DNS in GoDaddy | JC |
| Leads and forms | The Scalable Leader GHL sub-account | JC |
| Legacy courses | They live in the Banks Team Advisors TX and LA sub-accounts today | JC |

**Old addresses (done):** `grow.thescalableleader.net/linktree`, `/links-page`, `/links-6822` and `/strategy-call` forward to the new address.

## 6. Build order

| Phase | Work | Blocked on |
|---|---|---|
| **1. Fix what's live** | Strategy Call calendar link; re-point the Real Estate tab | TSL calendar link; decision on the temporary link for tab 3 |
| **2. Hand over to JC** | Hub moved to `linktree.thescalableleader.net` in GHL ✅ done 16 Dec | Nothing |
| **3. Legacy landing page** | Design and build `/legacy` | Items in section 4 |
| **4. Business Software live** | Webhook into The Scalable Leader sub-account, workflow, test lead | What the software is |
| **5. KFTK, Inc.** | Its own page or link | JC's answer on how it should work |
| **6. Retire old addresses** | Old `grow` addresses forward to the new one ✅ done 16 Dec | Nothing |

## 7. Open questions

1. How should **KFTK, Inc.** work: its own page, or a link to its site? (JC's answer pending.)
2. What is the **Business Software**? (Its leads land in The Scalable Leader sub-account.)
3. Until the Legacy page exists, should tab 3 be hidden, or temporarily point to JC's payment page?
4. Do the social links (Banks Team channels) belong on the TSL linktree, or should TSL have its own?

## 8. Parking lot

- LEGACY TOOL KIT as an upsell on the Legacy page
- Agency Accelerator Course as its own tab later
- Separate pages for TX and LA, if pricing or licensing differs by state

---

## JC's answers — 2026-11-07

Source: `Projects/TSL/Linktree Blueprint for JC/TSL-Linktree-answers-from-JC.txt`. These override sections 3–7 where they differ.

**Tab order (JC):** Book a Strategy Call (featured, top) · Business & Wealth · Books & Journals · Business Software · Courses & Programs · KFTK Inc · Contact Us. ✅ Applied 

| Area | Decision | Status |
|---|---|---|
| Strategy Call | $350/1 hr, TSL Consulting Call calendar, JC hosts, confirmation email + SMS day before: all approved | Workflow still to build in GHL |
| Strategy Call | Reschedule allowed up to **2 hours before**; say so on the page | ✅ Page copy. GHL calendar cutoff setting still to set |
| Strategy Call | Booking question: focus area — leadership, organization or wealth development | ✅ Page copy. Field still to add to the GHL booking form |
| Consulting | Subtitle → "Consulting and coaching"; tag linktree leads in GHL | ✅ Subtitle. Tag still to set up |
| Headline | "Build wealth. Grow your business. Create lasting impact." approved | ✅ Searched 2026-11-07: no exact match online |
| Courses & Programs (Legacy real estate) | Buyers go to JC's GHL funnel `sites.leadconnectorhq.com/preview/zDHvksHY8ljitDR7mtf5`; the courses live in the Banks Team Advisors TX and LA sub-accounts | ✅ Tab points there for now. Final: the new Legacy funnel we build |
| Legacy page | $197 one-time · Tool Kit as a bonus · money-back guarantee (14 days in small print) · 5 phases from GHL | Content R&D: course in GHL, TBTA-TX email + SMS campaigns, JC's 2 Google Docs, testimonial on his funnel |
| Books & Journals | New **subdomain** with lanes: Regal book · journals (org, leaders, wealth — coming soon) · RVPT curriculum | R&D. Top-of-page and RVPT buying: not answered |
| Business Software | Visitors start at `app.thescalableleader.net/intake` (the app's own Request Access page); demo at `/demo`, audit at `/audit`. Glez follows up. AI assistants = v2, separate tier | ✅ Tab points to /intake. Our `request-access.html` is now unused |
| Business Software page | JC gave full copy: differentiator, family-business angle, problem, privacy (RLS audited, no bank connections, QuickBooks only, private accounts) | Page not built. Exclusivity: not answered |
| KFTK Inc | Formerly TK Incorporated. Kings For The Kingdom, ministry. Enquiry: speaking, curriculum, Regal book package. Subtitle "Faith-based opportunities" | ✅ Title + subtitle. Link TBD → placeholder still in the card |
| Contact Us | Email, phone, contact form; support@thescalableleader.net confirmed | ✅ Subtitle. Existing contact page already has email + phone |
| Address | JC approved a subdomain; we use `linktree.thescalableleader.net` (live) | Done |
| GitHub | JC: use the account glez already has access to | Done: this repo |
| Social icons | Banks Team YouTube + Instagram: JC left it to Glez | Our decision |
