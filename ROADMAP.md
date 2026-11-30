# Roadmap

What comes next and why, as of 29 November 2026. The plugin is free and MIT licensed, and it will stay that way. To ask for something, [open an issue](https://github.com/ariasr47/glance-explainer/issues/new/choose). A request from someone who has used a page moves an item up faster than anything else.

**Focus.** Decision pages for readers who can't hold a long document, checked before they ship. Work that makes pages more trustworthy, easier to install or easier to read comes before new page types.

A rendered version of this roadmap, made with the plugin, is at [ariasr47.github.io/glance-explainer/roadmap.html](https://ariasr47.github.io/glance-explainer/roadmap.html).

## Now: through 12 December 2026

Trigger work shipped in 2.2.1 on 29 October (sharper descriptions took the trigger suite, `evals/trigger/`, from 47 to 57 of 57 right loads; long sessions with many other skills are still open). November went to a nine-reviewer deep review and its fixes (2.3.0 and 2.4.0). The 12 December review date stands.

| # | Item | Why |
|---|---|---|
| 1 | **Test with outside readers.** Waits on readers to take part. Five to ten readers, some with ADHD, read the same content three ways: a plugin page, a default Claude page and plain Markdown. We measure time to a correct decision and what they remember a day later. | Every page so far was judged by its author. This test decides what comes next, including whether the recap stays a copy of the remember lines. |
| 2 | **List it.** Ready on 29 October: the repository meets Anthropic's directory rules, and the submission goes in from the author's claude.ai account ([steps](docs/dev/listing/2026-10-29-directory-submission.md)). Community registries such as claude-plugins.dev index public plugins on their own. | The name was settled on 20 October: glance-explainer, in 2.0.0. |

## Next: December 2026

- **Optional browser check.** `check.mjs --render` opens the page in a local Chrome at phone and desktop widths and reports sideways scroll, words split across lines and clipped commands. It runs only when Playwright is installed. *Why:* the 1.3.0 layout defects were invisible to the static checker. *Evidence (28 October):* an audit built 23 fresh pages; all passed the checker, and reviewers still found 30-odd problems only a browser shows. Its render script is the prototype.
- **Tested installs in other agents.** Codex, Gemini CLI, Cursor and Copilot, each with a recorded install and one finished page. Add a Codex plugin manifest and a Gemini extension if those routes keep the folders intact.
- **claude.ai upload.** A zip per skill attached to each GitHub release, with skill descriptions short enough for the upload form.
- **Publish where Claude publishes.** When the agent can publish a page as a Claude artifact, it offers that link next to the file.
- **A one-minute demo** recorded from the gallery: skim mode, one chapter at a time, read aloud and the ballot round trip.

## Later: 2027, if outside readers confirm the gain

- **Pull request pages in CI.** A GitHub Action writes a `pr` page for each pull request and links it in a comment.
- **Brand themes.** Swap the colour and type tokens for your own, with the contrast and meaning rules still checked.
- **More languages** after Japanese, on request, using the same translate and merge workflow.
- **Commercial support** for teams that adopt it, if a team asks.

## Not planned

| Item | Why it is parked | What would restore it |
|---|---|---|
| New page types | Seventeen types plus gather and atlas cover every request seen so far. The field guide was added on 14 October 2026 because a real page fought the explainer contract. More types would spread the checker thin before outsiders have tried the current ones. | An outside user brings content that no current type can hold. |
| Motion companion (animated walkthroughs) | Parked on 9 October 2026. It needs a Claude Code hook or API to drive it. | A supported hook or API that can render motion from a page. |
| A hosted service or paid tier | Pages work offline as single files, and everything that makes them useful is in public files. | Teams asking for something that cannot be a file. |
| A phone-first layout (first-screen budget, stacked grids, compact header) | Parked on 28 October 2026. Pages are mostly opened as files on a desktop; phones only have to not break, and ballots and questionnaires keep their phone checks. | Evidence that readers open pages on phones, for example pages shared as links becoming the main way they travel. |

## Review

On 12 December 2026 this roadmap is reviewed against outside feedback and the reader test. If plugin pages do not help outside readers more than a default page does, the roadmap shrinks to maintenance and the plugin stays maintained for the people who use it.

## Recently shipped

- **2.6.0:** on a wide screen the three keep facts stay in view beside the text; seven font sizes with one job each, the answer the largest; the meta line on its own row.
- **2.5.0:** a redesign: the answer is the largest text, a first action sits under it, the three keep facts share one band, chapters lose their cards, one drawn mark states every state, and the one-key shortcuts can be turned off.
- **2.4.1:** a polish round from a design assessment: the take line is plain text, lines are shorter, the ask's choices sit in even rows, and a wide comparison says it scrolls on a phone.
- **2.4.0:** each fact is said once (keep facts add to the answer, "Before this" lines point forward), and each page type gets the part its readers look for, from a decide-by date to an owner on every incident follow-up.
- **2.3.0:** fixes from a nine-reviewer deep review: one chapter at a time, bottom bars, Windows High Contrast, print, the decision skip rule, six example pages, and a guide to choosing the page type.
- **2.2.1:** sharper skill descriptions, so the skills load for the requests people make: 57 of 57 test runs, up from 47.
- **2.2.0:** fixes from a 23-page build audit: the ask and decisions answer with one tap, one colour for ★, Reading tools stays in view, flows and tiles sit evenly, and `assemble.mjs` builds a page from its body.
- **2.1.0:** a sun or moon dark switch, natural Japanese labels and typography, and a Japanese version of every example.
- **2.0.0:** a new name, glance-explainer, because two other projects already used html-explainer. Pages look the same; old pages still count.
- **1.9.1:** the dark or light switch is a button in sight on every page again, ballots included.
- **1.9.0:** a working public example of every kind of page, an [examples page](https://ariasr47.github.io/glance-explainer/examples.html) on the site and a thumbnail grid in the README.
- **1.8.1:** a polish round on the redesign: sentence-case labels, calmer callouts, roomier flow steps and a mini-map that scrolls on a phone.
- **1.8.0:** every page type redesigned around its own picture: the answer as the headline, an At a glance section on the first screen, the rail as the chapter map, one Reading tools button and a calmer chapter. Old pages get the look through `upgrade.mjs`.
- **1.7.0:** the field-guide page type, a reference with a territory map, a start-here list and a searchable index. The automatic check now skips pages made by a newer release.
- **1.6.0:** roadmap lanes that state their horizon and confidence, one fixed set of status words, exception marks, derived "Unblocks N" counts, folded history and a backlog view; buckets for prioritising, a repaired rank control and a combined ranking in the merge tool.
- **1.5.0:** a hook runs the checker at the end of every turn that wrote a page, so failures go back to the agent before you see the page (Claude Code only). `upgrade.mjs` brings a page made with an older release to the current design. Decision pages can end in tap-to-answer fields, and ballots take text options, a Pick all ★ button, warning chips and a review list with a note.
- **1.4.0:** each skill folder became self-contained, so the skills install in other agents; chapter links work inside embedded viewers; this roadmap, a public site and an automatic check on every change.

Details are in [CHANGELOG.md](CHANGELOG.md).
