---
name: glance-explainer
description: Makes a one-page HTML explainer that a busy reader can take in at a glance and act on: the answer first, three facts to keep, a picture per chapter, checked before it ships. Use whenever the result should be a page someone reads, skims or approves rather than a chat reply or a long document: a spec or plan to approve, a decision with options, a status or progress update, an incident write-up, release notes, a pull request review, a comparison, research findings, a handover to the next session or person, a roadmap, a runbook, an onboarding or teaching walkthrough, a product tour, a field guide, or a page for customers. Also when asked for a "glance explainer", an "html explainer", a visual explainer, a page "in plain English with diagrams", or something for a reader with ADHD or a short working memory; and for Japanese requests such as 説明ページ, わかりやすいHTMLページ or ひと目でわかるページ. Not for marketing or landing pages, READMEs, or answers that belong in the chat.
license: MIT
argument-hint: "[topic or file to explain]"
---

# Glance explainer

A single-file HTML page that lets a reader with a short working memory understand one thing and, if needed, decide. Colour has meaning and nothing moves on its own.

Paths are relative to this file.

## What you produce

One `.html` file from `assets/template.html`, in this order:

1. **Answer bar**: the whole page in one sentence. It is the page's headline and the largest text.
2. **First action**, on a decision, compare, spec, playbook or runbook (any page with a clear first move): `p.first-action` straight after the answer, one link of two to five words and a note of at most 14 words.
3. **Keep box**: at most three facts to carry, shown as one band.
4. **At a glance**: the type's own picture, on the first screen, with its take line. A roadmap's glance is its lanes and a field guide's is its territory; a playbook has none, because its phase strip opens the page. No chapter repeats the glance.
5. **Chapter map**: 3 to 7 chapters, one line each.
6. **Chapters**: one idea each. Each opens by restating the fact it builds on, has a visual component, puts machinery in a fold, and closes with one remember line.
7. **Recap**: the remember lines.
8. **The ask**, only when a decision is needed: one question, 2 to 4 choices, the recommendation marked, and what happens if the reader does nothing (skipping means the ★ option).

## Page identity and conventions

- Start with `<html lang="en" data-type="explainer">`. `lang` is `en` or `ja`. `data-type` is `explainer` (default), `decision`, `status`, `spec`, `release`, `research`, `handover`, `portfolio`, `public`, `teach`, `incident`, `pr`, `runbook`, `compare`, `roadmap`, `tour`, `playbook` or `field-guide`, each defined in `references/types.md`, which opens with a "Choosing the type" table. A playbook may run to 10 chapters.
- Pages that collect answers (`gather`) or map a system (`atlas`) add rules. Also read `../explainer-gather/SKILL.md` or `../explainer-atlas/SKILL.md`.
- Chapter kicker: "Chapter 2 of 6, about 1 minute" (200 words a minute, rounded up). Japanese: "第2章 / 全6章、約1分" (500 characters a minute).
- Headings ask the question the chapter answers: "What changes for you?", not "Impact".
- The default state of any interactive element already makes the point: the first step and the first tab carry it. Readers skip clicks.

## Process

1. **Write the answer line first**, then the three keep facts. Then pick the glance picture from the type's entry in `references/types.md`, and last the chapter headings. If any will not come, reread the source.
2. **Pick each chapter's visual from the relationship it holds** (sequence, branch, before and after, time, choice, health, parts) using `references/diagrams.md`. Prefer CSS components; draw an SVG only for branches or nesting.
3. **Write the body, then assemble it.** Write what goes inside `<main>` (kicker, `h1`, meta, answer, keep box, glance, chapters, recap, ask or collect bar) in a body file, copying components from `assets/gallery.html` (`references/design-system.md` explains them), then run `node scripts/assemble.mjs body.html page.html --type <type> [--lang ja]`. It puts the body into `assets/template.html` and writes the rail, the chapter map when the body has none, and every reading time. After editing a finished page, `node scripts/assemble.mjs --refresh page.html` fixes the rail and the minutes. When the facts are invented, the meta line ends with "Example with made-up data".
4. **Write the prose last** under `references/writing.md`: paragraphs under forty words, one idea per sentence.
5. **Check:** `node scripts/check.mjs <page.html>`. Fix every FAIL.
6. **Look at it:** open the page in a browser at desktop width (1280 px) and check what the checker cannot see: the glance on the first screen, no flow or tile row with one card left alone, every grid column visible, chips and labels on one line, the ask and any decision answerable by tapping. A page sent to someone who may read it on a phone (a ballot, a questionnaire, a public page) also gets one look at 390 px.
7. **Deliver:** save as `docs/explainers/YYYY-MM-DD-<topic>.html` in a repo, reply with the answer line and the link.

## Quick reference

- Know the point: `p.answer`
- Say what to do first: `p.first-action` (a link to an id on the page, plus a short note), directly after `p.answer`
- Carry facts: `div.keep`, `p.from`, `p.remember`, `section.recap`
- Mark a state: one set, six words (Done, Under way, Watch, Blocked, Your call, Planned). A `span.chip` is grey for a count or a label and takes `go`, `here`, `wait`, `stop` or `decide` only when it states that state
- Open on the type's own picture: `section.glance` (after `div.keep`, not a chapter) with `div.glance-head`, the picture and a `p.take`
- Put two pictures or three lists side by side: `div.duo`, `div.cols` (columns `.go .wait .here .decide .stop`)
- Rank findings by trust: `ul.findings`, each `li` with `data-strength` of strong, moderate or weak
- Teach in layers, easiest first: `ol.layers` with one `li.here`
- Pictures the script draws from the page: an empty `div.runbook-overview`, `div.filmstrip`, `div.rulings` or `div.qprogress`. Each needs its source (`ol.runbook`, `ol.tour`, `.decision`, `.answer-field[data-q]`) or the checker fails
- See a sequence: `ol.flow`, or SVG in `figure.figure` for branches
- Compare two states: `div.split`
- Choose: `div.decision`, then `section.ask`, or a `fieldset.answer-field` after each card and one `.collect` bar
- Know where things stand: `ul.status`, `ol.timeline` with one `li.here`
- Act: `ol.steps`
- Verify or dig: `details.fold`
- See change over time in one picture: `figure.stepper`
- See several views of one thing: `div.views`
- See where this chapter sits in the whole: `figure.minimap`
- Compare options on the same criteria: `table.grid` in `div.grid-wrap`
- Plan now, next and later, with dependencies: `.lanes` with three `.lane`, each with a `p.lane-note`, and `p.asof` under the answer bar
- Follow a procedure with a check and a way out at each step: `ol.runbook` with `pre.cmd` and a `data-time` on each step
- Walk through a product on its real screens: `ol.tour` with `figure.shot` and `span.pin`
- Promise a customer something, with proof kept out of sight: `ul.promises` with `data-evidence`
- Look things up in a reference, after one orientation read: `.territory` of `.stage` with `a.family` tiles (the script derives counts and bars), `ol.start-here`, and `.index` of `details.family-index` with `.entry` rows. A field guide has three chapters and no ask
- Plan a risky change for one decision-maker: `ol.phase-strip` and `ol.phases` (each phase with a `p.impact`), `figure.frame` for what the audience sees, `div.roles` with `ul.rules`, `div.undo`, `div.risks` of `article.risk`

## Common mistakes

- **The answer at the end.** It belongs right after the title.
- **"As we saw above."** The reader scrolled. Restate it in `p.from`, in new words: a `p.from` that copies the previous remember line, or a `.take` that copies its own, says the same thing twice (the checker warns).
- **A type without its missing part.** Each type has a part readers look for (a decide-by date, a stop rule, a date on every follow-up). `references/types.md` lists it under "The page must also hold".
- **Colour as decoration.** Six meaning colours, one meaning each, never colour alone. A count chip takes no state class, and text on a tint is ink.
- **A diagram that repeats the paragraph.** Delete the paragraph, write the take-away caption.
- **A picture with no take line.** A status board or a split proves something too: say what in a `p.take` straight under it. The glance needs one too.
- **A chapter that repeats the glance.** The chapter that explains the glance picture builds on it. It adds the why, not the picture again.
- **Editing an old page as it is.** Before you change an existing page, read its `<meta name="generator">`. If it is older than this plugin or missing, offer to run `scripts/upgrade.mjs` on the page first (`--dry-run` shows what changes).
- **A diagram drawn only for a wide screen.** Keep the template's figure CSS so it scrolls on a phone, or add an `svg.narrow` twin. The checker fails labels under 9 px on a phone.
