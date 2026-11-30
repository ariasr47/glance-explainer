# Changelog

Each release is a git tag and the `version` in `.claude-plugin/plugin.json`. Pages carry their own copy of the template, so a fix reaches a page only when the page is made again.

## 2.6.0 (2026-11-29)

Round two of the design canvas: wide screens, the type scale and the meta line. Each was drawn as a working prototype, today beside proposed, and approved there; the pictures and the prototype scripts are in `docs/dev/design/2026-11-29-round-two-canvas/`. Run `upgrade.mjs` on an older page to get the new look.

### Changed
- **Wide screens keep the three facts in view.** From a window 1500 px wide, on a page with a keep box, the facts sit in a quiet panel at the right of the reading column and stay there while you read. On the decision example at 1920 x 1000 the picture starts at 357 px (it was 482). Narrower windows, and pages with no keep box, are unchanged.
- **Seven font sizes, each with one job:** 35 px the answer; 28 px chapter headings and stat numbers; 22.5 px card headings; 20 px option names and small headings; 18 px body text and the title; 16 px take, remember, lists and commands; 14 px kicker, meta, labels and chips. The 2.5.0 pages used 22 sizes on a desktop, and a chapter heading (35 px) was larger than the answer (33 px). On a phone the answer is 22.5 px and a chapter heading 20 px, so the answer is the largest text at every width.
- **The meta line has its own row.** The kicker and the tool buttons share the first row; the meta items take one full-width line under it. On the decision example the meta is one line at 1280 px (it was three) and the answer starts at 139 px (145); on a phone the answer starts at 162 px (186).

### Guidance and checks
- `design-system.md` describes the seven sizes, the wide-screen panel and the two-row top line.
- `tools/check-repo.mjs` fails when the template, `atlas.css` or `merge.html` sets a font size that is not one of the seven tokens or a marked exception, so the scale cannot drift.

### Known
- Exceptions to the scale, each marked in the stylesheet: text inside an SVG figure (in SVG units), the digit in a pin on a small tour picture (10.8 px), a ruby reading in Japanese, and a stat number that shrinks to fit a narrow tile.
- The tour, the site's hero and the 21 thumbnails are remade for this release.

## 2.5.0 (2026-11-29)

A redesign of the first screen, the chapter and the small vocabulary of marks, chips and buttons, from the 29 November design assessment. All seven proposals were drawn on the designs canvas, today beside proposed, and approved there; their source is in `docs/dev/design/2026-11-29-first-screen-and-system-canvas/`. Run `upgrade.mjs` on an older page to get the new look. Old pages keep working as they are.

### The first screen
- **The answer is the largest text on the page.** The title is a small heading above it. On the decision example the answer starts at 145 px on a desktop (it was 221) and the picture at 482 px (it was 588); on a phone 186 px and 740 px (266 and 790).
- **A page-type mark** opens the top line: one drawn icon per family (decide, report, learn, do, tell), set from `data-type`. The kicker and the meta items follow it as one small line.
- **A first action.** `p.first-action`, written right after the answer, is the page's one primary button and one line that says how much is asked and what a skip does ("Rule on the first one. 3 rulings, about 2 minutes. Skip one and my pick ships."). Decision, compare, spec, playbook and runbook pages need one.
- **Reading tools in sight.** On a wide screen Skim and One chapter are buttons at the top right, beside the Reading tools and dark or light buttons. On a phone the two icon buttons sit in the top corner, no longer between the meta line and the answer.
- **One keep band.** The three keep facts sit in one yellow container, as tall as their text: columns on a wide screen, rows on a phone.
- **The rail** shows a title and its minutes per chapter, the summary only for the chapter you are in, and a drawn tick on a chapter you have marked done.

### The chapter
- **A chapter has no card.** It starts with a rule and space; only the glance, the recap, the ask and a decision draw a box.
- **Done is a labelled button at the end of the chapter**, beside a link to the next one. Read aloud has its words beside its icon.
- **Remember is a quiet line** with a yellow edge. The recap keeps its yellow box.
- **Decision options:** one outline around the decision; the recommended option is tinted and the others are plain; the cost line is bold, right under the option's name.

### One vocabulary
- **One state mark.** A drawn disc with its sign cut out (done, under way, watch, blocked, your call, planned) replaces every text glyph that marked state: status rows, grid cells, the timeline, flow steps, roadmap cards, the rulings table, option lists, stat tiles, folds, the ballot's pills. It looks the same on every computer.
- **Chips are grey unless they state a state.** A count or a label ("11 live items") is plain; a state chip carries its mark. Text on a tint is always the ink colour.
- **Two button shapes:** a quiet one for every control and one filled primary.
- **One table header:** sentence case, bold, small.
- **Colours:** purple (decide) moved away from blue (here), in light and dark. Dark yellow (keep) and dark amber (watch) moved apart. Dark cards stand one step further off the page. A roadmap card that waits on another is neutral, not amber.

### Components
- **Stat tiles** are as tall as their content, and a tile's state is a chip.
- **The runbook checklist** has a drawn checkbox, a larger step number, the time per step (`data-time` on each step), a "Can't undo" chip where it applies, and the minutes of each group.
- **The ballot's picks bar** sits at the bottom edge of the window in one row, so it does not cover an option's name at 1280 x 800. An option leads with its name and its cost (`span.cost`). The three how-to steps are one line on a wide screen.
- **A playbook's thesis picture** sits beside the title and the answer.

### Accessibility
- **One-key shortcuts can be turned off** with a switch in the Reading tools panel (WCAG 2.1.4, level A; finding AX-3). The choice is remembered. With it off, the key hints leave the panel.

### Examples, guidance and checks
- Every example has the new markup: first actions, grey count chips, step times, option costs, and dates written in words in the meta line. The tour has new screenshots and wording.
- `design-system.md`, `types.md`, `writing.md` and the three `SKILL.md` files describe 2.5.0.
- `check.mjs`: a first action whose link points at no id on the page FAILS. For pages made by 2.5.0 or later it warns when a deciding or doing page has no first action, when its link or note is too long, when a runbook step has no `data-time`, and when a chip with a state class holds only a count. `tools/check-repo.mjs` fails a shipped example that trips them.
- `tools/site-images.py` remakes the pictures the site and the README show; they are remade for this release.

### Known
- The atlas example is still a 1.8.1 snapshot of the repository, with one tracked-capitals label left in `atlas.css`.
- A saved "done" tick made before 2.4.0 is not carried over (2.4.0 already tied saved progress to a page's content).

## 2.4.1 (2026-11-29)

A polish round from a design assessment of the 2.4.0 pages: the changes that needed no design decision. The larger ones (the first screen, the keep cards, nested boxes, one way to mark state) go to a design canvas first. Run `upgrade.mjs` on an older page to get these.

### Changed
- **Shorter lines.** Body text runs about 57 to 72 characters a line, down from 76 to 82 (`--measure` is 54ch; the body face's 0 is wide). Figures, grids and tables keep the full width.
- **The take line is plain text.** "Take:" and "Take from this:" were the colour of a link and of "You are here", and are neither. They are now the ink colour, in bold.
- **The ask's choices sit in even rows:** four choices are two and two on a wide screen, never three and one, and each is full width on a phone.
- **A wide comparison says it scrolls.** When a `table.grid` is wider than its box (a phone), its right edge fades and one line reads "Scroll sideways for more columns". Both go away at the last column, and neither appears when the grid fits.
- **Long flows wrap cleanly.** Seven or eight `ol.flow` steps sit in rows of four and nine or more in rows of three; the step that ends a row no longer draws a connector to nothing.

### Fixed
- The roadmap page's eyebrow still said 29 October after the 15 November update; it and `ROADMAP.md` now both say 29 November.
- Task time is written the same way everywhere, starting with a capital like the other meta items: `About 20 min to do`.

## 2.4.0 (2026-11-15)

Step B of the 14 November deep review: say each fact once, and give each page type the part its readers look for. No new controls; those wait for a design round. The recap stays a copy of the remember lines until the 12 December reader test rules on it. Run `upgrade.mjs` on an older page to get the reader-tool changes.

### Changed in the page
- **Decision cards** work like a radio group from the keyboard: one Tab stop, and the arrow keys, Home and End move and pick (AX-5, FN-14).
- **Buttons say which chapter they belong to:** each Read aloud, Done and Copy button names its chapter or command to a screen reader, in English and Japanese. The visible text is unchanged (AX-9).
- **Skim mode** keeps a "This depends on ruling 1" callout (mark it `data-depends`) and the option names with the ★ (CG-8, PA-25).
- **Read aloud** on the first chapter starts with the answer, the keep facts and the glance; on the last chapter it ends with the recap (CG-9).
- **Search** in the field guide and the atlas treats full-width and half-width letters, and katakana and hiragana, as the same (FN-11).
- **Saved ticks and answers** belong to one version of a page: a page made again with a new answer, keep facts or chapter titles starts clean. Pages already open in a reader's browser lose their ticks once, at the upgrade (FN-5, CG-5).
- The atlas journey fits at desktop width (PC-11), and opening Reading tools no longer pushes the first chapter out of the rail (VS-12).

### Changed in the examples
- **Each fact is said once on every example:** keep facts add to the answer, "Before this" lines point forward instead of copying the last remember line, and take lines say what the picture proves (PA-10, PC-9, CG-1, PB-8, PC-6).
- **Each page type gains its missing part:**
  - decision: a decide-by date, the costs added up, and whether each option can be undone;
  - ballot: a cost on each option;
  - compare: how the criteria are weighed, and what would flip the pick in sight;
  - spec: non-goals, acceptance criteria, an open question and an approver;
  - playbook: the three answers it needs on the first screen, and a way back with a window and a cost;
  - runbook: a time and an undo mark on each step, and a stop rule;
  - pull request: the risk, a verdict and where to look first, up top;
  - status: each change marked better, worse or no change in words;
  - portfolio: its ranking rule;
  - release: a "nothing breaks" line, and required or optional on each step;
  - incident: an owner and a date on every follow-up, and one aimed at the biggest time cost;
  - handover: a contact route;
  - questionnaire: the send step in sight;
  - teach: what to know first, and a self-check;
  - research: method, limits and sources;
  - atlas: the files to read first;
  - roadmap: a real state on each Now card, with parked work listed once;
  - public page: the install commands and promises on the first screen.
- The explainer example is one idea in three chapters (PC-17). The tour has fresh, cropped screenshots of the current pages (PC-8).
- Runbook, playbook, teach and the public page say how long the doing takes as well as the reading (CG-4). Jargon is defined the first time it is used (CG-13).

### Guidance and checks
- `writing.md` adds "Say each thing once", the time to do it, and define-on-first-use. Each entry in `types.md` ends with "The page must also hold".
- `check.mjs` warns, in English and Japanese, when "Before this" copies the previous remember line or a take line copies its own; the keep-versus-answer warning now runs on Japanese pages too. For pages made by 2.4.0 or later, it also warns about a missing task time (runbook, playbook, teach), an undated incident follow-up, and a roadmap Now lane where every card says Planned.
- `tools/check-repo.mjs` fails when a shipped example repeats a line, so the showcase cannot drift (PC-30).

### Known
- Held for the design round: an off switch for the one-key shortcuts (AX-3, a WCAG level A gap), reading tools in sight on the first screen, a first action on the first screen, tap to enlarge screenshots, and the ballot tray covering option names at 1280×800.
- The Japanese pages wait on a native reader's answers (step D of the review).

## 2.3.0 (2026-11-14)

Fixes from a deep review of every shipped page by nine reviewers (205 findings). This release takes the ones that were plainly wrong and needed no design decision. Run `upgrade.mjs` on an older page to get the reader-tool fixes.

### Fixed
- **One chapter at a time** opens on the chapter you are reading (it always jumped to chapter 1), puts each chapter in the address bar so Back steps between chapters, makes links to another chapter work, and counts only real chapters ("Chapter 2 of 4"; the recap and the ask show no number).
- **Bottom bars** (the answers bar and the ballot tray) no longer hide the control you tab to: the page scrolls it clear, the bar sits in the page on short windows, and the ballot tray starts as one row until the first pick.
- **Windows High Contrast:** icons, the Read aloud and Done buttons, progress bars, focus rings and chosen states stay visible.
- **Printing:** closed folds print their text, and printing from dark mode gives dark text on white.
- **A warning chip** on an option no longer covers the option's title.
- **The ask** copies only its question and your pick, never the instruction sentence.
- **Reading time:** the page's time is now the sum of its chapter times, so the header and the chapter labels agree. Most pages read a minute or two longer than before; the old number undercounted.
- **Accessibility:** placeholders and text-box borders meet contrast, copy and download results are announced to screen readers, and the Keys dialog has a name. The rail marks the recap at the end of the page, and the Reading tools panel fits after the window grows.
- **Japanese:** the roadmap's "Unblocks N" chip read as "N prerequisites" and now reads 後続N件; `translate.mjs` no longer leaves a space after a full-width colon (73 removed from the shipped pages); the answer line lost negative letter-spacing meant for English; small cards have looser line height (1.65).

### Changed in the examples
- **Decision:** follows the ballot's rule. Skip a ruling and the ★ option ships, and the keep box and each "If you do nothing" line say so. Before, the keep box implied the ★ shipped while each ruling shipped the other option.
- **Status:** the answer, keep box and ask now agree that 2.4 ships on its date either way and the DNS records decide only invite emails; the page is dated "as of" with the next update.
- **Incident, research, teach, field guide, atlas:** facts that contradicted each other are repaired (a restart loop that could never finish its build, a plan that ignored its own evidence ratings, a change numbered 41 and 43, counts that did not add up, a table that showed two owners where the text said one).
- **Roadmap and field guide** open with their lanes and territory map in the At a glance section, as the guide has asked since 2.2.0.
- **Questionnaire (Japanese):** the hint names the real button.

### Guidance and checks
- **Choosing the type:** a table at the top of the page-type guide, with "use instead when" notes for types that are easy to confuse (decision, compare, ballot, playbook, spec; status, portfolio, handover, release, incident; explainer, teach, tour, field guide, atlas).
- **One skip rule** on every page that asks: if the reader skips a choice, the ★ option happens, and the "If you do nothing" line names it.
- **The checker warns** when a keep fact restates the answer line (10 of the shipped examples still do; rewriting them is the next release's work) and when the page's reading time differs from its chapter minutes.
- **The repository check fails** when an example of a type that needs an At a glance picture has none, so examples cannot drift behind the guide again.
- **Japanese writing rules:** no space after a full-width colon, one progress format, one counter per object, one word per state.
- **The evidence section** of the design system now says how strong each claim is, and corrects three claims.

### Known
- On the ballot's first screen at 1280 × 800 the option pictures show and can be tapped, but their names still sit under the tray.

## 2.2.1 (2026-10-29)

The skills now load for the requests people actually make. Pages look the same as in 2.2.0.

### Changed
- **Sharper skill descriptions.** The core skill now names every kind of page it makes, including handovers, roadmaps, runbooks, release notes and onboarding walkthroughs, and says what it is not for: landing pages, READMEs, and answers that belong in the chat. Gather and atlas name their jobs the same way. All three list Japanese request words.
- **Measured with a trigger suite**, `evals/trigger/`: 24 requests, each run 3 times with `claude plugin eval`.
  - **Should load the right skill** (19 requests, 57 runs): 47 before, 57 after. The misses before were handover, roadmap and release-notes requests, which never loaded the skill, and runbook requests, which loaded it 2 times in 3.
  - **Should load none of the plugin's skills** (5 requests, 15 runs): 15 before and after.
- **Limit:** each run is a clean session with only this plugin installed. In a real session with many other skills, loading can still be lower; the suite does not measure that.

## 2.2.0 (2026-10-28)

Fixes from an audit: agents built 23 fresh pages with 2.1.0 (one of every type, plus two in Japanese) and three reviewers checked every screenshot. All 23 passed the checker, and the reviewers still found problems the checker cannot see. This release fixes the ones a desktop reader meets, and keeps phones from breaking.

### Changed
- **The ask works.** Its choices looked like buttons and did nothing. A tap now marks the choice and copies "question + choice" to paste into the chat, and says so under the choices.
- **A decision is asked once.** A `.decision` card followed by its tap field used to show the same question and options twice. The card's options are now the radios: tap the option card itself. The field keeps only its reason box.
- **One colour for ★ recommended:** purple, the colour of "you choose", on decision cards, the ask, answer fields, grid headers and ballot options. Before, some were green.
- **Reading tools stays in view** on a laptop screen shorter than about 900 px: opening it scrolls the rail so the panel shows.
- **Flows of five or six steps** sit in rows of three, so no step is left alone at the end of a row with a connector pointing at nothing.
- **Tiles** take `data-word="On track"` to replace the fixed state word and keep the glyph, and a lone tile no longer stretches across the column.
- **The recap is yellow**, as the design system says: the colour of what the page asks you to hold.
- **The rail heading** is in sentence case, and "You are here" drops its middle dot.
- **Tour screenshots** sit on a mat, so a picture of a page never passes for the page.
- **On a phone:** a ★ answer label puts its chip on its own line instead of squeezing the text to one word per line; every timeline runs down the page as one line; the answer bar no longer covers the recap.
- **Field guide:** relevance labels keep their capitals ("before Christmas"), and `data-noun="practice|practices"` names the entries instead of the fixed word "fields".
- **Japanese:** progress strings lose their stray spaces (「5章中0章を読了」), and the copied answers read 「タイトル：名前の回答」.

### Added
- **`scripts/assemble.mjs`.** Write a page's body, and it builds the page from the template: the rail, the chapter map when the body has none, and every reading time. `--refresh` fixes the rail and the minutes after an edit. Every audit agent had written its own version.
- **A glance stub in the template,** and a meta-line note for pages with made-up data.
- **The checker** counts the parked shelf, the backlog, the cut line and rank, buckets and scale fields as a chapter's picture. It also warns when a kicker's minutes are wrong.

### Guidance
- The skill's step 6 is a desktop look at the page with a short list of what the checker cannot see, plus one phone look for pages sent to other people.
- A chapter never repeats the glance; a roadmap's glance is its lanes and a field guide's is its territory.
- Status puts its blocker first; spec risks use `div.risks`; compare cells that state a fact take no state.
- The explainer glance may be a flow.
- Teach chapters need a term box only where a new word appears.
- The answer limit is now stated as the checker applies it, and headings are questions.

## 2.1.0 (2026-10-24)

A polish round on the dark or light switch, and Japanese that reads as if it were written in Japanese.

### Changed
- **The dark or light switch says what it does.** It shows a moon on a light page and a sun on a dark one, sits centred in its circle, and is named "Switch to dark" or "Switch to light" for screen readers. Before, a half-filled circle sat slightly off centre.
- **A ballot keeps the switch in its top corner,** beside the kicker, instead of on a line of its own under the title.
- **Natural Japanese labels.** A native reader found the Japanese labels translated-sounding. 「覚えておくこと（これだけ）」 is now 「押さえておくのはこれだけ」, 「覚える：」 is 「この章のポイント：」, 「前提：」 before a restated fact is 「おさらい：」, and the reading time reads 「約5分で読めます」. Roadmap lanes and buckets read 今すぐ / 次に / あとで / 今はやらない, and status words such as ブロック中 and 判断待ち replace stiffer ones that addressed the reader as あなた.
- **Japanese typography:** phrase-aware line breaks, closed-up punctuation (「」、。), a hair space between Japanese and Latin letters where the browser supports it (digits stay tight), proportional kana in headings, and a fuller font stack (BIZ UDPGothic, then Hiragino, Noto Sans JP, Yu Gothic Medium).

### Added
- **A Japanese version of every example,** beside each English one as `<name>.ja.html`, and linked from the examples page.
- **Japanese writing rules** in `writing.md`: the standard labels, how to sound native, punctuation, numbers, dates, names and a term list.
- **The checker warns** when a Japanese page uses one of the labels that read as translated.

### Fixed
- `translate.mjs` now translates a ballot card's short name (`data-short`), which the tray and the copied picks show, and drops the English spaces around inline tags when both sides are Japanese.

## 2.0.0 (2026-10-20)

The plugin is now **glance-explainer**: explainer pages for readers with ADHD or a short working memory. Two other projects already used the name html-explainer, one of them an older Claude skill that also makes HTML explainers. Pages look the same as in 1.9.1.

### Changed
- **New name everywhere.** The plugin, its marketplace, the GitHub repository (`ariasr47/glance-explainer`) and the core skill are all called glance-explainer. Slash commands are now `/glance-explainer:glance-explainer`, `/glance-explainer:explainer-gather` and `/glance-explainer:explainer-atlas`.
- **New site address:** [ariasr47.github.io/glance-explainer](https://ariasr47.github.io/glance-explainer/). GitHub forwards links to the old repository, but not to the old site.
- **New pages carry `glance-explainer 2.0.0`** in their generator mark. The checker, the upgrader and the hook read the old `html-explainer` mark too, so pages you already made still count.

### If you installed html-explainer
This release is 2.0.0 because the install name changed. Swap it once; the four commands are in [docs/install.md](docs/install.md#moving-from-html-explainer). Saying "html explainer" in a request still starts the skill.

## 1.9.1 (2026-10-20)

### Fixed
- **Dark or light is one tap again.** Since 1.8.0 the switch sat inside the Reading tools menu, so pages looked light-only to anyone who did not open it. It is now a round icon button beside Reading tools, in the rail on a wide screen and on the meta line on a phone. The D key still works.
- **Ballots can switch too.** A ballot page had no Dark / light button at all. Any page without one now gets the switch beside its meta line or title.
- Old pages get both fixes through `upgrade.mjs`.

## 1.9.0 (2026-10-16)

A working public example of every kind of page. Before, a prospective user could open six: the playbook, field guide, ballot, roadmap, the site's home page and the gallery. The other examples were private, because they used real project content.

### Added
- **Sixteen new examples**, written fresh, each passing the checker with no warnings.
  - **About a made-up notes app,** labelled as made-up data: decision, spec, compare, research, status, incident, handover, portfolio, teach and a questionnaire.
  - **About this plugin, with real facts from this repository:** a release note for 1.8.0 and 1.8.1, the pull request page for #9, the release runbook, an explainer of why every page opens with the answer, a tour on real screenshots of the examples, and an atlas of this repository with 69 file anchors.
- **An examples page on the site** (`examples.html`) with a card for each of the 21 kinds of page, grouped by the job you have. Each card shows the type's own picture.
- **A thumbnail grid in the README** that links each example to its live page.

### Changed
- **The repo check covers every example.** `tools/check-repo.mjs` now finds every page under `skills/*/examples/`. It runs the checker on each one and requires the template's current blocks, so a published example cannot fall behind the design.
- **The site build publishes every example,** the atlas folder included.

### Fixed
- **Captions in a glance.** The glance's take-line style no longer strips the padding from a caption inside a figure or frame in the glance.
- **Drafts are not checked.** The stop check skips an HTML file with no `<style>` block, such as a page body a build script will wrap. Before, such drafts failed at every turn.
- **Atlas tables keep whole words.** Matrix cells no longer split words mid-word on a phone.

## 1.8.1 (2026-10-15)

A polish round on the 1.8.0 redesign, after a close look at the gallery, the examples and real pages at both widths and in both themes.

### Changed
- **Labels in sentence case.** The keep label, a chapter's kicker, small headings in a glance and the runbook overview's chapter names were in spaced capitals. They are authored text and can be long ("Chapter 1 of 5, about 1 minute"), and capitals slow reading. Short labels the page writes itself, such as "In this page", stay in capitals.
- **The rail's lines fit.** Each chapter's line in the rail shows its minutes first and stops at two lines.
- **Calmer callouts.** A tip, a warning or a stop is a white card with a hairline in its colour, and a glyph before its title. It used to be a full tint with a thick left bar.
- **Roomier flow steps.** A step's number sits beside its title, and the line under it uses the card's full width, so narrow steps no longer squeeze their text.
- **Quieter "Before this".** The gap after the bold lead is now a normal space.

### Fixed
- **The mini-map on a phone.** It scrolls sideways instead of shrinking its labels to 7 px.
- **Atlas snapshot line.** The quiet snapshot line also applies when the chapter map sits between the keep box and the warning. An atlas page built before 1.8.0 carries its own atlas styles, so it shows the quiet line once it is built again.

## 1.8.0 (2026-10-15)

Every page type redesigned around its own picture. A review of 21 real pages found that 19 types opened with the same first phone screen, so a status report looked like a release note until the third screen. Every type was redrawn on a canvas, today beside redesigned, and Rodrigo approved them before the build.

### Changed
- **The opening.**
  - The answer is the page's headline, with no box.
  - The three keep facts sit side by side as cards.
  - On a computer, the side rail is the chapter map: each chapter's one line and its minutes, a number per chapter and an "N of M read" bar.
  - On a phone, the chapter map is a compact list and the two rows of tool chips are gone.
- **One Reading tools button** holds skim mode, one chapter at a time, the reading ruler, text size (A−, A, A+), dark or light, and the keys. It replaces six buttons.
- **A calmer chapter.**
  - Read aloud and Done are small icon buttons.
  - "Before this" is a quiet line. The take line is a caption, and folds are quiet rows.
  - Remember is the only tinted strip.
  - Four look-alike bars per chapter became two.
- **Calmer colour.**
  - The before pane of a split is white, and the after pane has a thin green rule.
  - The recommended option is marked in purple with ★ inside its card.
  - Tile numbers are ink.
  - A runbook's check and failure lines are quiet glyph lines, not red and green boxes.
  - Customer pages drop the Done control and the progress line.
- **Old pages get the new look** through `upgrade.mjs`. On 21 real pages brought from 1.7.0, phone height fell by a median of 9%, up to 15% for a runbook, with no markup changed.
- **The atlas:**
  - layer filter chips beside the search
  - a detail line for the part you pick
  - a key for current, dormant and target
  - a journey strip with file anchors
  - the snapshot warning as one quiet line

### Added
- **At a glance**, a section after the keep box that puts the type's own picture on the first screen. `types.md` names the picture for each type; roadmap, playbook, field-guide and ballot pages already open with theirs.
- **New parts for the glance:**
  - `div.duo`, two columns.
  - `div.cols`, two or three state columns.
  - `ul.findings`, each finding with its strength in words and bars.
  - `ol.layers`, a system as layers with "You are here".
- **Four pictures the page draws for itself,** from parts already on the page, so nothing is typed twice:
  - `div.runbook-overview`: every step as a checklist that shares the steps' done state.
  - `div.filmstrip`: a tour's screens as thumbnails.
  - `div.rulings`: a decision page's rulings, with the recommendation and the state.
  - `div.qprogress`: a questionnaire's questions as dots that fill as you answer.
- **Checker rules.**
  - A page from 1.8.0 on without a glance gets a warning, and a glance without a take line gets one too. Older pages are never warned.
  - Each new part fails when its data is wrong, or when it is missing what it draws from.

### Fixed
- **No rail, no error.** A page with no side rail, such as a ballot, no longer stops the reader script.

## 1.7.0 (2026-10-14)

### Added
- **The `field-guide` page type**, a reference you read once to get oriented and then come back to look things up in. Rodrigo asked for it after a real field guide fought the explainer contract: 33 phone screens, 85 open cards and six chapters over the word limit. It was designed on a canvas and approved before the build.
  - **A short reading path:** the answer, three facts and three chapters (where everything fits, which ones cannot wait, look something up). The index does not count toward the word limits.
  - **One territory map by stage,** with "You are here", and a bar and counts per family. The script counts these from the entries, so they cannot drift.
  - **A start-here list** of at most five items that cannot wait, each with why.
  - **A searchable index.**
    - Families fold away, and entries are one-line rows that open to show where you meet them, see-also links and a copy-link button.
    - The relevance filter starts on Now and always says how many are shown.
    - A link to an entry opens it, even through a filter.
  - **Checker rules** for its required parts, entries, relevance values and links.
  - **A public example:** `examples/field-guide.html`, about web product work for a small notes app.
  - **Measured on a real 85-entry guide remade with it:** 6,186 px on a phone instead of 28,224, 78% shorter.

### Fixed
- **Newer pages are left alone.** The automatic check now skips a page made by a newer release than the installed plugin, because an older checker may not know its type. Before, a 1.7.0 page in a repository failed the 1.6.0 check of another session at every turn.

### Changed
- **The type freeze has a recorded exception.** `docs/install.md` names two limits of the automatic check: pages from newer releases, and pages another program writes into the same repository during a turn.

## 1.6.0 (2026-10-14)

Roadmaps that say what they mean, and prioritising that adds up. Designed on a canvas and approved before the build; the research behind it compared roadmap and backlog practice with what short-memory readers can hold.

### Added
- **Roadmap lanes state their meaning.** A `p.lane-note` under each lane gives the horizon, the confidence and whether the lane is ordered. Each card's status word ("Under way", "Waits on another", "Needs your ruling", "Blocked", "Done", "Planned") comes from its class, so one mark means one thing on every page.
- **Exceptions only.** `data-conf="exploring"` with a `small.conf` reason gives a dashed card. A `small.when` line marks a real fixed date. `small.outside` names a blocker outside the roadmap.
- **Derived dependencies.** The page counts "Unblocks N" from the After links. A jump to an item shows "You jumped here" with a link back.
- **Folds for history.** Shipped and parked work folds below the lanes. A `p.asof` line says the roadmap is a plan, not a promise.
- **A backlog view** for a roadmap chapter: the top five ranked, a cut line, themes folded with their count and top item, and a parked shelf with why and what brings each item back.
- **Buckets for prioritising.** A `data-kind="buckets"` field sorts each item into Now, Next, Later or Not now, with the recommendation preset, then orders only the first bucket.
- **A combined ranking in `merge.html`.** With three or more readers: the average place, a spread bar, a Contested flag and how much readers agree, in words. Exports carry the combined columns. CI checks the arithmetic on a fixed sample.

### Fixed
- **Rank answers.** An untouched rank is now an answer, through "This order is right". Items carry ids, the reason is copied, moves are announced, and "Move to top" saves taps.
- **Badges in lane cards.** `.who` and `.chip` inside a lane card were invisible. They render now.
- **Nested folds.** The checker no longer reports a false FAIL for a fold inside a fold.

### Changed
- **Roadmap warnings.** New checker warnings for roadmap pages:
  - a lane without a note
  - a waiting card without an After or Outside line
  - more than five live cards in a lane
  - shipped work left in Now
  - a missing as-of line
  - backlog limits
  - a rank item without an id
- **Buckets checks.** A malformed buckets field fails, since buckets are new.
- **Docs.** `modes.md` no longer marks the combined ranking parked. A ballot is documented as fitting 5 to 15 decisions.
- **Site and examples.** The site's pages and both examples carry the 1.6.0 design. The public roadmap page uses the new lanes.

## 1.5.0 (2026-10-13)

### Added
- **The checker runs by itself** (Claude Code only). Three plugin hooks note each explainer page a turn writes, then run the checker before the agent finishes. Any FAIL goes back to the agent with the failing lines, at most three times per turn. Pages written by a script are covered when they sit in the session's git repository. The hooks never change a file, never use the network, and step aside on any internal error.
- **`upgrade.mjs`** brings a page made with an older release to the current design. It swaps the page's template style and script for the current ones, keeps the content byte for byte, saves a `.bak`, and puts the original back if the result fails the checker. It recognises every release from 1.0.0 and skips pages with hand-edited styles unless you pass `--force`.
- **A version mark.** Pages carry `<meta name="generator" content="html-explainer 1.5.0">`, so the upgrader and the skill know which release made them.
- **Decision pages can end in tap-to-answer fields** and one copy bar, instead of a typed reply.
- **Ballots:** options without pictures (a label and one detail line), a Pick all ★ button, warning chips such as "Can't undo" (`data-warn`), a review list with an optional note, a one-line paste when every pick is ★, and an optional line naming the plan the ballot rules on.

### Fixed
- A link whose target is just `#`, such as the ask's choices, no longer blanks the page inside an embedded viewer.

### Changed
- The checker's decision rule accepts an `.ask` or answer fields with one `.collect` bar. A ballot option passes with a picture or a detail line. Empty or long `data-warn` chips get a warning.
- The site pages, the gallery and both examples carry the 1.5.0 design; the site and the playbook example were brought there with `upgrade.mjs`.

## 1.4.0 (2026-10-13)

### Fixed
- **Chapter links work in embedded viewers.** Links to a place in the page (the chapter list, the chapter map, the phase strip, "after" links on a roadmap) now scroll by script. Before, a viewer that shows the page inside a frame, such as a preview pane, treated the click as leaving the page and showed a blank frame.

### Changed
- **Each skill folder is self-contained**, in the [Agent Skills](https://agentskills.io) layout: `SKILL.md`, then `references/`, `assets/`, `scripts/` and `examples/`. Installers that copy one skill folder at a time (`gh skill install`, `npx skills add`) now get working skills. The gather and atlas skills use the core skill's template and checker through `../html-explainer/`, so install the three together.
- **The root `SKILL.md` shim is retired.** It made `npx skills add` install the whole repository as one skill. It is parked in `docs/dev/parked/` with the reason and how to restore it. If you cloned this repository into `~/.claude/skills/html-explainer`, delete that folder and install the plugin instead (see `docs/install.md`).
- Planning history (plans, proposals, research, scenarios, old screenshots) moved to `docs/dev/`.
- Each `SKILL.md` declares `license: MIT`. `plugin.json` gains `homepage` and `keywords`.

| Before | Now |
|---|---|
| `assets/template.html`, `assets/gallery.html`, `assets/i18n/` | `skills/html-explainer/assets/` |
| `assets/design-system.md`, `diagrams.md`, `writing.md`, `skills/html-explainer/types.md` | `skills/html-explainer/references/` |
| `scripts/check.mjs`, `scripts/translate.mjs` | `skills/html-explainer/scripts/` |
| `docs/examples/playbook.html` | `skills/html-explainer/examples/` |
| `assets/merge.html` | `skills/explainer-gather/assets/` |
| `skills/explainer-gather/modes.md` | `skills/explainer-gather/references/` |
| `docs/examples/ballot.html` | `skills/explainer-gather/examples/` |
| `assets/atlas.css`, `assets/atlas.js` | `skills/explainer-atlas/assets/` |
| `scripts/anchors.mjs` | `skills/explainer-atlas/scripts/` |

### Added
- A public site, [ariasr47.github.io/html-explainer-skill](https://ariasr47.github.io/html-explainer-skill/), with live examples, the gallery and a roadmap page, all made with the plugin.
- `docs/install.md` (every install route), `ROADMAP.md`, `CONTRIBUTING.md`, this changelog, and issue forms for feedback and bugs.
- `tools/check-repo.mjs`, run by CI on every push and pull request: every shipped page passes the checker, the gallery matches the template, every path a skill names exists, and the manifests agree.

## 1.3.0 (2026-10-13)

### Added
- **Playbook page type**, for one risky change and one decision-maker: a phase strip, phases with a line on who notices, frames of what the audience sees, roles and rules, an undo box and risk cards. Up to ten chapters. Example: moving a team wiki to a new host.

### Fixed
- The ballot's Copy picks button stays on screen with many cards.
- Tables, flows and timelines keep words whole; a crowded table scrolls inside its own box.
- A timeline that wraps keeps its line on the second row.
- Long commands wrap instead of hiding their end; Copy still copies the exact text.
- Runbook numbering continues across chapters with `start`.
- Inline code no longer breaks remember lines and carry-forward lines.
- On phones and tablets, jump links land below the sticky chapter bar.

## 1.2.0 (2026-10-13)

### Added
- **Nine page types:** portfolio, public, teach, incident, pr, runbook, compare, roadmap and tour, with their components: comparison grids, now-next-later lanes, runbooks with copyable commands, product tours on real screens, and customer promises with hidden evidence.
- **Ballot mode** for explainer-gather: one card per decision, a picture on every option, and a pinned bar that copies the picks back to the agent.
- Japanese interface strings for the new components.

## 1.1.1 (2026-10-10)

### Fixed
- Smooth scrolling removed; chapter links stalled in embedded browser panes.

## 1.1.0 (2026-10-08)

### Fixed
- Diagrams stay readable on phones: wide drawings scroll, or a narrow version replaces them. The checker fails labels under 9 px on a phone and warns when a picture has no take line.
- Big numbers in tiles no longer break; skim mode is shorter; the opening fits a phone.
- The checker ignores code shown inside pages.
- Atlas search also finds rail labels and body text.

## 1.0.0 (2026-10-07)

First plugin release.

- Three skills: `html-explainer`; `explainer-gather` with ten modes and a merge tool for collected answers; `explainer-atlas` with a system map, source inspector, traces, matrix, search and an anchor checker.
- Six page types: decision, status, spec, release, research and handover.
- The checker computes contrast from the colour tokens in each theme and enforces glyphs beside colour, per-type rules and Japanese character limits.
- Reader tools on every page: skim mode, one chapter at a time, read aloud, reading ruler, text size, dark or light, keyboard shortcuts and resume.
- Japanese pages, interface strings, a glossary and a translation sidecar.

## Before 1.0.0

The standalone skill, first committed on 2026-09-16: the single-file explainer design system and one-chapter-at-a-time focus mode.
