# mdcv

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A small Linux-first command-line tool that turns ordinary Markdown into matching, professionally styled CVs and cover letters (personliga brev).

**Keep your content in Markdown. Keep your design in CSS.** No office suite, account, or GUI required.

## How it works

```text
cv.md ─────┐                     ┌─ cv.pdf
           ├─ Pandoc → HTML ─────┤
letter.md ─┘       + CSS theme   └─ letter.pdf
                    WeasyPrint
```

Python provides the CLI; Pandoc parses Markdown; WeasyPrint renders searchable, A4 PDF documents. Both documents use the same stylesheets. No Python packages are needed by the CLI itself.

## Installation

Requires Python 3.8+, Pandoc and WeasyPrint on your PATH. Liberation Sans or DejaVu Sans is recommended for consistent fonts.

On Debian/Ubuntu:

```sh
sudo apt update
sudo apt install python3 pandoc weasyprint fonts-liberation
```

On Arch Linux / CachyOS:

```sh
sudo pacman -S --needed python pandoc-cli python-weasyprint ttf-liberation
```

For other distributions, install the same tools using your package manager, or follow [Pandoc installation](https://pandoc.org/installing.html) and [WeasyPrint installation](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html). Package names and versions may vary.

From the cloned or extracted project directory:

```sh
chmod +x mdcv
./mdcv --help
./mdcv themes
./mdcv build input/cv.md input/letter.md --theme modern
```

The PDFs appear in `output/`. To rebuild existing files, pass `--force`.

Optional: expose the command anywhere by symlinking it (keep this checkout in place):

```sh
mkdir -p ~/.local/bin
ln -s "$(pwd)/mdcv" ~/.local/bin/mdcv
```

Ensure `~/.local/bin` is on your PATH, then use `mdcv build ...` from any directory.

## Usage

```sh
./mdcv build input/cv.md input/letter.md -t modern -o output --lang sv
./mdcv build input/cv.md input/letter.md -t minimal -o output/minimal
./mdcv build input/cv.md input/letter.md -t swiss -o output/swiss
./mdcv build input/cv.md -t ./my-theme.css --force
```

| Option | Meaning |
| --- | --- |
| `-t`, `--theme` | Built-in name or path to a CSS file; default `modern` |
| `-o`, `--output` | Output directory; default `output/` |
| `--lang` | HTML document language, e.g. `sv` or `en`; default `en` |
| `--force` | Replace existing PDFs |

Multiple Markdown files can be built in a single invocation. Filenames are preserved (`letter.md` becomes `letter.pdf`). Relative image paths resolve from the source Markdown file's directory. Existing files are protected unless `--force` is supplied. Each PDF is replaced only after its rendering succeeds; a multi-file build is not transactional.

## Markdown input format

`mdcv` converts Markdown into HTML using Pandoc, then applies a CSS theme to produce a PDF. The layout depends on the structure of the Markdown, not just the text. For example, a section heading should be written as `## Experience`, not just `**Experience**`.

There is no required CV schema, YAML front matter, or mandatory set of sections. You can write in any language, rename sections, and add or remove content. The guidelines below give the built-in themes a predictable structure to style.

### 1. Formatting rules

Save your documents as UTF-8 `.md` (or `.markdown`) files, such as `input/cv.md` and `input/letter.md`.

| Markdown syntax | Use it for |
| --- | --- |
| `# Your Name` | Your name at the top of each document; use one H1 |
| `## Experience` | Main CV sections or the cover letter subject |
| `### Job title · Company` | Individual jobs, education or projects in a CV |
| `**Skills:**` | Bold labels and important text |
| `*2024 – Present*` | Dates, locations and other secondary details |
| `- An achievement` | Bullet points; put each item on its own line |
| `[Portfolio](https://example.com)` | Clickable web links |
| `[you@example.com](mailto:you@example.com)` | Clickable email address |
| A blank line | Separate headings, paragraphs, lists and blocks |
| Two spaces at the end of a line | A deliberate line break inside a paragraph |

Use a space after the heading marker (`## Experience`, not `##Experience`) and after the list marker (`- Linux`, not `-Linux`). Do not indent normal text with four spaces: Markdown may interpret it as a code block.

A single newline in ordinary Markdown is normally rendered as a space. For separate paragraphs, insert a blank line. For an address, contact block or signature where you want consecutive lines without a new paragraph, use two trailing spaces or a backslash at the end of the line (Pandoc hard line break):

```markdown
Example Company\
Example Street 10\
123 45 Example City
```

The backslashes are visible in the Markdown source but not in the resulting PDF. Do not rely on repeated spaces, tabs or empty lines to align columns or control page layout; that is the theme's job.

### 2. Choose the correct header structure for your theme

For `modern`, `minimal` and `swiss`, begin both documents with a plain H1 immediately followed by **one contact paragraph**. Do not put an image, horizontal rule, list, another heading or other content between the H1 and that paragraph. If you want several contact lines, use hard line breaks inside the same paragraph.

For `studio`, you can use the same plain header (with one paragraph), or use a `.nameplate` block to style multiple paragraphs together. The explicit block is recommended when using Studio.

Keep the name, contact details, links and line breaks identical in both documents. Use the same theme when building them. The CV and letter should share the same visual identity, but the body of each document can have a different structure.

### 3. Complete CV example (all built-in themes)

Save the following as `input/cv.md`. Replace the fictional content with your own when working privately.

```markdown
# Alex Example

IT Student · Linux and Technical Support\
Example City · [alex@example.com](mailto:alex@example.com) · +46 70 000 00 00

## Profile

IT student interested in Linux, automation and technical problem-solving.
I enjoy learning new tools and documenting solutions clearly.

## Work Experience

### IT Support Intern · Example Company

*August 2025 – December 2025 | Example City*

- Troubleshot common hardware and software problems.
- Documented support requests and created internal guides.
- Assisted with setting up workstations.

### Previous Role · Example Organisation

*2023 – 2024 | Example City*

- Supported colleagues with daily technical tasks.
- Worked with documentation and customer service.

## Education

### IT and Technology · Example School

*2024 – Present*

Coursework in networking, operating systems and programming.

## Technical Skills

**Operating systems:** Linux, Windows\
**Programming:** Python, Bash\
**Tools:** Git, Docker, Markdown

## Projects

### Linux Automation

Created scripts to automate repetitive system administration tasks.

## Languages

- Swedish – Native
- English – Professional proficiency
```

Use H2 headings for the major sections and H3 headings for individual entries. Put dates immediately below their corresponding H3 in a separate italic paragraph. Prefer short bullets for responsibilities and achievements. Remove sections you do not need; the headings themselves are not fixed keywords.

### 4. Complete cover letter example (all built-in themes)

Save the following as `input/letter.md`. A cover letter (personligt brev) is a letter, not a second CV: use paragraphs for the main content, with an optional subject heading.

```markdown
# Alex Example

IT Student · Linux and Technical Support\
Example City · [alex@example.com](mailto:alex@example.com) · +46 70 000 00 00

Example Company\
Attn: Hiring Manager\
Example City, 15 December 2026

## Application for IT Support Internship

Dear Hiring Manager,

I am an IT student applying for an internship in technical support.
I am interested in this role because it combines problem-solving,
communication and practical experience with computer systems.

Through my studies and personal projects, I have gained experience
with Linux, networking, Bash and Python. I enjoy identifying the
cause of technical issues and documenting the solutions clearly.

During my previous internship, I helped resolve everyday technical
problems and learned the importance of communicating with users
who have different levels of technical experience. I would like to
continue developing these skills as part of your team.

I would welcome the opportunity to discuss how I could contribute
to your organisation. Thank you for considering my application.

Kind regards,\
**Alex Example**
```

The recommended order is:

1. Name and contact details (the same header as your CV).
2. Recipient, optional attention line, location and date, in a separate paragraph.
3. Subject (`## Application for ...`), if desired.
4. Greeting, in its own paragraph.
5. Introduction: which role you are applying for and why.
6. Main paragraphs: relevant skills, experience and why you fit the organisation.
7. Closing paragraph and signature.

For a Swedish letter, use e.g. `## Ansökan om tjänsten som IT-supporttekniker`, `Hej,` and `Med vänliga hälsningar,` instead. Keep the letter as normal paragraphs separated by blank lines; there is no need to add H2 headings such as “Introduction” or “Conclusion” to the actual letter.

### 5. Optional layout blocks for the Studio theme

Studio supports Pandoc fenced divs: opening `::: {.class}` and closing `:::` lines that wrap ordinary Markdown. They are optional, but make the intended layout explicit. Leave blank lines around each block and keep the opening and closing markers on their own lines.

| Class | Where to use it | Effect in Studio |
| --- | --- | --- |
| `.nameplate` | CV and letter | Shared coloured header; supports multiple paragraphs and links |
| `.entry` | CV | Groups a job, education or project entry; tries to keep it on one page |
| `.recipient` | Letter | Styles the recipient and date block |
| `.signature` | Letter | Adds closing/signature spacing and tries to keep it together |

To adapt the two complete examples to Studio, replace the opening name and contact paragraph in **both** files with this block:

```markdown
::: {.nameplate}
# Alex Example

IT Student · Linux and Technical Support

Example City · [alex@example.com](mailto:alex@example.com) · +46 70 000 00 00
:::
```

In the CV, optionally wrap each job or education entry (not the whole CV section) like this:

```markdown
## Work Experience

::: {.entry}
### IT Support Intern · Example Company

*August 2025 – December 2025 | Example City*

- Troubleshot hardware and software issues.
- Documented support requests.
:::
```

In the letter, optionally wrap the recipient and signature separately. The greeting, subject and body remain ordinary Markdown:

```markdown
::: {.recipient}
Example Company\
Attn: Hiring Manager\
Example City, 15 December 2026
:::

## Application for IT Support Internship

Dear Hiring Manager,

Write your letter here, using normal paragraphs.

::: {.signature}
Kind regards,\
**Alex Example**
:::
```

These classes are Pandoc Markdown extensions, not universal Markdown layout syntax. Some Markdown editors may show the markers in their previews. They are understood by `mdcv` through Pandoc, but only themes with corresponding CSS rules give them special styling. In particular, when switching back to `modern`, `minimal` or `swiss`, remove the `.nameplate` wrapper and restore the single contact paragraph to retain the original header styling.

### 6. Build and check the documents

Run from the project directory:

```sh
./mdcv build input/cv.md input/letter.md -t studio --lang en --force
```

For Swedish documents, use `--lang sv`. This sets the document language; it does not translate content. To use the plain examples with the original theme, replace `studio` with `modern` (or `minimal` / `swiss`).

The resulting files are `output/cv.pdf` and `output/letter.pdf`. The `--force` flag replaces existing PDFs; omit it if you want overwrite protection.

Open both PDFs and check the header, section headings, spacing, links and page breaks. The tool does not enforce a fixed layout or automatically shrink a document to one page.

### 7. Common formatting problems

| Problem | What to check |
| --- | --- |
| Header is missing its background or divider | Start with H1 and a single contact paragraph, or use `.nameplate` with Studio. Do not put a title, image or horizontal rule above it. |
| Part of the contact information appears outside the header | Use hard line breaks in one paragraph for the original themes, or use Studio's `.nameplate` for multiple paragraphs. |
| Section headings look like normal text | Use `## Section` rather than bold text alone. |
| Bullet points do not render as a list | Put a blank line before the list and use `- ` at the start of each item. |
| Address or signature appears on one line | Use a backslash or two trailing spaces before each intended line break. |
| A job entry is split across pages | With Studio, wrap the entry in `.entry`. A block taller than a page can still split. |
| Layout markers appear literally or have no effect | Check matching `:::`, spelling of the class, and whether the selected theme supports it. |
| Content extends onto a second page | Shorten the content or adjust font sizes, spacing and margins in the CSS. |
| An image does not appear | Check the image path relative to the Markdown file. |
| Existing PDF is not overwritten | Pass `--force` when you intend to replace it. |

For debugging, inspect how Pandoc interprets your source:

```sh
pandoc --from=markdown --to=html5 input/cv.md
```

This prints the generated HTML fragment. Look for `<h1>`, `<h2>`, `<h3>`, `<p>`, `<ul>` and, when using Studio blocks, an element with `class="nameplate"` or `class="entry"` (Pandoc may emit a `section` rather than a `div`). If the HTML is correct but the PDF layout is not, the issue is more likely related to the selected CSS theme than the Markdown itself.

## Themes

| Theme | Style |
| --- | --- |
| `modern` | Slate-blue nameplate, restrained section dividers |
| `minimal` | Monochrome, compact and ink-friendly |
| `swiss` | Strong typography and rust-coloured editorial accents |
| `studio` | Teal nameplate, optional layout blocks and grouped entries |

All themes share `themes/base.css`, which defines A4 margins, fonts, spacing, page breaks and Markdown element styling. Built-in themes override that base. To create your own, copy an existing theme and change its colours or typography, then pass the CSS path to `--theme`. The same theme can be used for every document in a job application.

## Development

```sh
python3 -m unittest discover -s tests -v
```

Integration tests render every theme when the external PDF tools are present. GitHub Actions runs the tests on Ubuntu. The CLI has no network service or account requirement, but referenced remote images or other external resources may be fetched by the renderer. Only render Markdown/CSS you trust.

## Privacy and publishing

The sample files in `input/` and the sample PDFs in `output/` are intended for fictional content only. The project’s public preview exceptions in `.gitignore` allow `input/cv.md`, `input/letter.md`, `output/cv.pdf` and `output/letter.pdf` to be tracked. Do not overwrite those with personal documents and then commit them.

Store your real documents outside the repository or inside the ignored `private/` directory. For example:

```sh
./mdcv build private/cv.md private/letter.md -t studio -o private/output --lang sv --force
```

Check `git status` and `git diff --cached` before publishing. `.gitignore` does not protect files already tracked by Git.

## License

MIT — see [LICENSE](LICENSE).
