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
./mdcv build cv.md letter.md -t modern -o output --lang sv
./mdcv build cv.md letter.md -t minimal -o output/minimal
./mdcv build cv.md letter.md -t swiss -o output/swiss
./mdcv build cv.md -t ./my-theme.css --force
```

| Option | Meaning |
| --- | --- |
| `-t`, `--theme` | Built-in name or path to a CSS file; default `modern` |
| `-o`, `--output` | Output directory; default `output/` |
| `--lang` | HTML document language, e.g. `sv` or `en`; default `en` |
| `--force` | Replace existing PDFs |

Multiple Markdown files can be built in a single invocation. Filenames are preserved (`letter.md` becomes `letter.pdf`). Relative image paths resolve from the source Markdown file's directory. Existing files are protected unless `--force` is supplied. Each PDF is replaced only after its rendering succeeds; a multi-file build is not transactional.

## Markdown format

No mandatory YAML metadata or custom syntax. Standard Markdown works. For a matching nameplate, use the same first heading and contact paragraph in both documents:

```markdown
# Your Name

City · [you@example.com](mailto:you@example.com) · Phone

## Experience

### Job title · Company

*2024 – present*

- Your achievements go here.
```

For the letter, use the same name and contact details, followed by the recipient, date, and letter body. Two trailing spaces before a line break create a Markdown hard line break. See `input/` for complete fictional examples.

If your existing Markdown uses another heading structure, it will still render, but the nameplate depends on an opening H1 immediately followed by a paragraph. YAML metadata is not used for layout. Long documents may span multiple pages; there is no automatic one-page shrinking.

## Themes

| Theme | Style |
| --- | --- |
| `modern` | Slate-blue nameplate, restrained section dividers |
| `minimal` | Monochrome, compact and ink-friendly |
| `swiss` | Strong typography and rust-coloured editorial accents |

All themes share `themes/base.css`, which defines A4 margins, fonts, spacing, page breaks and Markdown element styling. Built-in themes override that base. To create your own, copy an existing theme and change its colours or typography, then pass the CSS path to `--theme`. The same theme can be used for every document in a job application.

## Development

```sh
python3 -m unittest discover -s tests -v
```

Integration tests render every theme when the external PDF tools are present. GitHub Actions runs the tests on Ubuntu. The CLI has no network service or account requirement, but referenced remote images or other external resources may be fetched by the renderer. Only render Markdown/CSS you trust.

## Privacy and publishing

The examples are fictional. Store your real CV and letters outside the repository or inside the ignored `private/` directory. Generated `output/` PDFs are also ignored. Check `git status` before committing; other Markdown and PDF files are not automatically excluded.

A license has not been selected yet. Choose one before distributing this project as open source.
