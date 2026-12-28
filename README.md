# Platelet-Movie

Discover Movies on Netflix that are long enough for a **Platelet Donation** (≥ 135 minutes).

Platelet donation typically takes 2–3 hours, so this CLI tool helps you find Netflix films that will keep you entertained throughout the entire process.

**🌐 [View the live GitHub Pages site](https://tegataiprime.github.io/Platelet-Movie/)** – Updated weekly with Lady Whistledown's commentary!

---

## How it works

Platelet-Movie uses the **TMDB (The Movie Database) API** to:

1. Query movies available on Netflix in your region
2. Filter by runtime (≥ a configurable minimum, default **135 minutes**)
3. Return sorted results by runtime, then title

TMDB provides reliable watch provider data (including Netflix availability) that is updated regularly. This approach is faster and more reliable than web scraping.

---

## Features

- 🎬 Uses the free TMDB API – no web scraping required
- 🔐 Only requires a free TMDB API key (no Netflix credentials needed)
- ⏱️ Filters movies by runtime range (min/max configurable, default: **135-145 minutes**)
- 🌐 Filter by original language (ISO 639-1 codes, default: **English**)
- ⭐ Shows **TMDB score**, **MPAA rating** (R, PG-13, etc.), **genres**, and **movie descriptions** for each movie
- 🖼️ Includes **movie poster images** from TMDB (displayed on website and included in JSON output)
- 📋 Returns results **sorted ascending** by runtime, then by title
- 📄 **Multiple output formats**: Markdown (default), HTML, CSV, and JSON
- 🌍 Supports different Netflix regions (US, GB, CA, etc.)
- 🎭 **Regency-inspired GitHub Pages site** with parchment/theater themes, a plum-and-gold palette, period typography and ornaments, persistent runtime filters, sortable columns, movie poster thumbnails, and Lady Whistledown commentary
- 📈 **Optional anonymous analytics** via Umami Cloud, tracking aggregate pageviews and privacy-safe UI interactions
- ⏰ **Runtime filter format follows the display toggle**: switching the website's runtime display between "minutes" and "hours & minutes" also switches the minimum/maximum runtime filter inputs to match, with validation to ensure the maximum is never less than the minimum
- 🌏 **Multi-region support on website**: Switch between US 🇺🇸, UK 🇬🇧, and India 🇮🇳 Netflix catalogs with preference persistence
- 💧 **Favourites feature**: Mark movies you want to watch with a platelet yellow drip icon (persisted in browser's local storage), toggle to show only your favourites, and clear all favourites
- 🇬🇧🇺🇸 **Localised interface**: British English spelling for UK & India regions, American English for US region (favourites/favorites, films/movies)
- 🐍 Written in Python 3.11+, managed with [Poetry](https://python-poetry.org/) and task-automated with [Poe the Poet](https://poethepoet.natn.io/)
- 🔍 **Code quality monitoring** with SonarCloud integration and real-time feedback via SonarLint

---

## Requirements

| Tool | Version |
|------|---------|
| Python | ≥ 3.11 |
| Poetry | ≥ 2.0 |
| Poe the Poet | ≥ 0.32 |

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/tegataiprime/Platelet-Movie.git
cd Platelet-Movie
```

### 2. Install dependencies with Poetry

```bash
poetry install
```

### 3. Get a free TMDB API key

1. Create a free account at [themoviedb.org](https://www.themoviedb.org/signup)
2. Go to [Settings → API](https://www.themoviedb.org/settings/api)
3. Request an API key (it's free for personal use)

### 4. Activate the virtual environment (optional)

```bash
poetry shell
```

---

## Configuration (Environment Variables)

Platelet-Movie follows the [12-Factor App](https://12factor.net/config) methodology – all settings are read from **environment variables**.

### Runtime Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `TMDB_API_KEY` | ✅ | – | Your TMDB API key (v3 auth) |
| `TMDB_REGION` | ❌ | `US` | Netflix region code (ISO 3166-1 alpha-2, e.g., US, GB, CA) |
| `TMDB_MAX_PAGES` | ❌ | `10` | Maximum number of TMDB result pages to fetch (20 movies per page) |
| `ENABLE_TELEMETRY` | ❌ | `false` | Enable anonymous Umami analytics when generating the GitHub Pages site |
| `UMAMI_WEBSITE_ID` | ❌ | – | Public Umami website identifier (required when `ENABLE_TELEMETRY=true`) |
| `UMAMI_SCRIPT_URL` | ❌ | `https://cloud.umami.is/script.js` | Umami browser script URL |

### Development Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `SONAR_TOKEN` | ❌ | – | SonarCloud authentication token (for code quality analysis in Codespaces) |
| `DOPPLER_TOKEN` | ❌ | – | Doppler API token (for secrets management) |

### Setting environment variables

**Linux / macOS:**

```bash
export TMDB_API_KEY="your_api_key_here"
export TMDB_REGION="US"
```

**Windows (PowerShell):**

```powershell
$env:TMDB_API_KEY = "your_api_key_here"
$env:TMDB_REGION = "US"
```

You can also use a `.env` file with a tool like [direnv](https://direnv.net/).

> **Note:** The `.env` file is listed in `.gitignore` and should **never** be committed to source control.

---

## Usage

### Running via Poetry

```bash
poetry run platelet-movie
```

### Running directly (with the virtual environment active)

```bash
platelet-movie
```

### Options

```
Usage: platelet-movie [OPTIONS]

  Discover Netflix movies long enough for a Platelet Donation.

Options:
  --min-minutes INTEGER RANGE  Minimum movie runtime in minutes.  [default: 135; x>=0]
  --max-minutes INTEGER RANGE  Maximum movie runtime in minutes.  [default: 145; x>=1]
  --language TEXT              Original language filter (ISO 639-1 code).  [default: en]
  --max-pages INTEGER          Max result pages to fetch (20 movies/page). [default: 10]
  --api-key TEXT               TMDB API key (overrides TMDB_API_KEY env var).
  --region TEXT                Netflix region code (e.g., US, GB). Default: US.
  --format [markdown|html|csv|json]
                               Output format for the movie list.  [default: markdown]
  -v, --verbose                Enable verbose debug logging to stderr.
  --version                    Show the version and exit.
  --help                       Show this message and exit.
```

### Example

```bash
# Use the default runtime range (135-145 minutes) for US Netflix
platelet-movie

# Lower the threshold
platelet-movie --min-minutes 120

# Set a runtime range (e.g., 135-180 minutes)
platelet-movie --min-minutes 135 --max-minutes 180

# Search for Spanish-language movies
platelet-movie --language es

# Combine filters: French movies between 140-200 minutes
platelet-movie --language fr --min-minutes 140 --max-minutes 200

# Enable verbose debug logging to see API calls
platelet-movie --verbose

# Search Netflix UK catalog
platelet-movie --region GB

# Fetch more results (default: 10 pages = 200 movies)
platelet-movie --max-pages 20

# Pass API key directly (not recommended for production)
platelet-movie --api-key your_key_here

# Output as HTML table (useful for email reports)
platelet-movie --format html

# Output as CSV (useful for spreadsheets)
platelet-movie --format csv

# Output as JSON (useful for programmatic consumption)
platelet-movie --format json
```

#### Sample Output

Default (Markdown) format:
```
Netflix movies with a runtime 135-145 minutes:

   Runtime    Year   Score  Rated    Genres               Title                     Description
-----------------------------------------------------------------------------------------
    135 m    2019     8.1  R        Crime, Drama         The Irishman              A mob hitman recalls...
    138 m    2013     7.9  PG-13    Thriller, Drama      Prisoners                 When his daughter goes...
    140 m    1995     8.0  R        Drama, Crime         Heat                      A group of professional...
    142 m    2014     8.5  PG-13    Drama, Mystery       Interstellar              A team of explorers...
    145 m    2023     7.8  R        Action, Thriller     John Wick: Chapter 4      John Wick uncovers...
```

JSON format (includes poster URLs and full descriptions):
```json
[
  {
    "title": "The Irishman",
    "runtime_minutes": 135,
    "year": 2019,
    "genres": ["Crime", "Drama"],
    "vote_average": 8.1,
    "certification": "R",
    "description": "A mob hitman recalls his possible involvement with the slaying of Jimmy Hoffa.",
    "poster_url": "https://image.tmdb.org/t/p/w500/mbm8k3GFhXS0ROd9AD1gqYbIFbM.jpg"
  }
]
```

---

## API Rate Limits

TMDB has generous rate limits for their free API tier:

- **40 requests per 10 seconds**
- No daily limit for reasonable usage

For typical usage (discovering movies), you won't hit these limits. If you do, the tool will display a clear error message.

---

## Troubleshooting

### "Missing required environment variable: TMDB_API_KEY"

You need to set your TMDB API key. Get a free one at [themoviedb.org/settings/api](https://www.themoviedb.org/settings/api).

### "Invalid API key"

Double-check that your API key is correct and is a v3 auth key (not v4).

### "No movies found"

- Netflix catalog varies by region. Try a different `--region`.
- The TMDB watch providers data may have a 24-48 hour lag.
- Try lowering `--min-minutes` to see if shorter movies are available.

---

## GitHub Pages Site

The project includes a static website hosted on GitHub Pages that displays the weekly movie selections with Lady Whistledown's commentary.

**🌐 [Visit the live site](https://tegataiprime.github.io/Platelet-Movie/)**

### Features

- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices with optimized layouts for each screen size
- **Accessibility (WCAG 2.1 AA)**: 
  - ARIA attributes for screen readers (aria-sort, aria-live regions)
  - Keyboard navigation support (Enter/Space on table headers, skip-to-content link)
  - Touch target compliance (minimum 48×48px on mobile)
  - Focus indicators for keyboard users
- **Runtime Display Format**: Toggle movie run-times between **hours & minutes** (default, e.g. "2 h 15 m") and **minutes only** (e.g. "135 m") with the "Show Runtime in Minutes" / "Show Runtime in Hrs & Mins" button. **Preference is saved to browser local storage and persists between visits.**
- **Parchment/Theater Themes**: Toggle between the light parchment theme and dark theater theme, with the preference saved in browser local storage
- **Regency-Inspired Design**: Plum, parchment, and gold palette; Libre Baskerville headings; Lora body text; mirrored floral ornaments; and a responsive illustrated banner
- **Movie Poster Thumbnails**: Each movie displays a 60px poster thumbnail from TMDB, aligned to the left of the movie title and description
- **Runtime Filter**: Filter movies by minimum (default: 90 min) and maximum (default: 160 min) runtime with inline validation. **Filter selections are automatically saved to browser local storage and persist between visits.**
- **Favourites Feature**: 
  - Mark movies you want to watch by clicking the platelet yellow drip icon (💧)
  - Unselected drips appear white, selected drips appear in platelet yellow (#FFD700)
  - Favourites are persisted in browser's local storage using TMDB ID as the key
  - Toggle between viewing all movies or only your favourites with the "Show Favourites Only" button
  - "Clear All Favourites" button to instantly remove all saved favourites
  - Reset button restores all filter settings including favourites mode
  - Favourites persist even if the movie temporarily leaves the catalog
- **Localised Interface**: British English spelling for UK 🇬🇧 & India 🇮🇳 regions ("Favourites", "Films"), American English for US 🇺🇸 region ("Favorites", "Movies")
- **Multi-Region Support**: Switch between US 🇺🇸, UK 🇬🇧, and India 🇮🇳 Netflix catalogs with preference persistence
- **Sortable Columns**: Click or use keyboard (Enter/Space) on any column header to sort (all columns sortable, including genres); visual indicators show sort state (⇅ / ▲ / ▼)
- **Anonymous Usage Telemetry**: When enabled by the site operator, Umami collects aggregate page views, broad provider-reported geography, and privacy-safe interactions with filters, sorting, favourites, display preferences, movie-description expansion, region selection, and categorized outbound links. The site does not send user IDs, movie titles, TMDB IDs, freeform input, full outbound URLs, or precise location.
- **Lady Whistledown Commentary**: AI-generated introduction in the style of Bridgerton
- **Acknowledgements**: Proper attribution for TMDB data, accuracy disclaimers, and Bridgerton credits

### Deployment

The site is automatically updated every **Friday at 8:00 PM UTC** (same schedule as the weekly email report) via GitHub Actions.

The workflow:
1. Generates fresh movie data using the `platelet-movie` CLI
2. Creates Lady Whistledown commentary using OpenAI
3. Builds region-specific `data-us.json`, `data-gb.json`, and `data-in.json` files
4. Deploys the static site to GitHub Pages

### Enabling Umami telemetry

Create the site in Umami Cloud, then configure these GitHub Actions **repository variables**:

| Variable | Value |
|----------|-------|
| `ENABLE_TELEMETRY` | `true` |
| `UMAMI_WEBSITE_ID` | The public website ID from Umami |
| `UMAMI_SCRIPT_URL` | Optional; defaults to `https://cloud.umami.is/script.js` |

No Umami API token is needed. `UMAMI_WEBSITE_ID` is intentionally a public browser identifier, not a secret. The free Umami Cloud Hobby tier includes one website, 100K monthly events, six months of data retention, and community support. Review an upgrade or self-hosted deployment if sustained telemetry exceeds 80K events per month or longer retention is needed.

The Umami tracker is loaded once by the site's root `index.html` and records pageviews
automatically. The application does not manually emit pageviews and does not use client-side or
hash-based routing.

Custom events use fixed names and allowlisted, low-cardinality properties:

| Event | Interaction |
|-------|-------------|
| `filter_duration_changed` | Apply a valid runtime range, reported as broad runtime buckets |
| `sort_changed` | Sort a column, including the allowlisted column and direction |
| `favorite_toggled` | Add or remove an individual favourite |
| `favorites_filter_changed` | Show favourites only or return to all movies |
| `favorites_cleared` | Clear all favourites |
| `filters_reset` | Reset filters |
| `theme_changed` | Switch between light and theater themes |
| `runtime_display_changed` | Switch between minutes and hours/minutes |
| `region_changed` | Select the US, UK, or India catalog |
| `description_toggled` | Expand or collapse a truncated movie description |
| `outbound_link_clicked` | Open a categorized TMDB, Red Cross, or GitHub link |

### Social Media Previews

The site includes Open Graph (Facebook/LinkedIn) and Twitter Card meta tags so shared links render rich previews with a banner image, title, and description.

The preview image (`site/preview.png`, 1672×941) is deployed alongside the static site and referenced as:

```
https://tegataiprime.github.io/Platelet-Movie/preview.png
```

**After deploying changes to these tags**, use the [Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/) to force a re-scrape and clear the cached preview. Enter the site URL and click **Scrape Again**.

### Manual Deployment

You can manually trigger a deployment from the Actions tab:
1. Go to **Actions** → **Deploy GitHub Pages**
2. Click **Run workflow**

### Enabling GitHub Pages

**Note:** GitHub Pages is automatically configured when the repository becomes public. For private repositories, you may need to enable it manually:

1. Go to **Settings** → **Pages**
2. Under **Source**, select **GitHub Actions**
3. The site will be available at `https://tegataiprime.github.io/Platelet-Movie/`

---

## Automated Weekly Email Report

A GitHub Actions workflow automatically runs `platelet-movie` weekly and emails the results to subscribers with a witty Lady Whistledown-style introduction.

### Setup

1. **Configure repository secrets** (Settings → Secrets and variables → Actions):

   | Secret | Required | Description |
   |--------|----------|-------------|
   | `TMDB_API_KEY` | ✅ | Your TMDB API key |
   | `PLATELET_MOVIE_SUBSCRIBERS` | ✅ | Comma-separated email addresses |
   | `MAIL_SERVER` | ✅ | SMTP server (e.g., `smtp.gmail.com`) |
   | `MAIL_PORT` | ❌ | SMTP port (default: `587`) |
   | `MAIL_USERNAME` | ✅ | SMTP username/email |
   | `MAIL_PASSWORD` | ✅ | SMTP password or app password |
   | `MAIL_FROM` | ❌ | From address (default: `MAIL_USERNAME`) |
   | `OPENAI_API_KEY` | ❌ | OpenAI API key for Lady Whistledown commentary (optional) |

2. **Configure repository variables** (optional):

   | Variable | Default | Description |
   |----------|---------|-------------|
   | `TMDB_REGION` | `US` | Netflix region code |

### Schedule

The workflow runs every **Friday at 8:00 PM UTC** (4:00 PM EDT / 3:00 PM EST). You can also trigger it manually from the Actions tab.

### Lady Whistledown Commentary

The weekly email includes an AI-generated introduction written in the style of Lady Whistledown from Bridgerton. This feature requires an OpenAI API key (`OPENAI_API_KEY` secret). If the API key is not configured, the workflow will use a charming fallback message instead.

### Gmail Setup

For Gmail, use an [App Password](https://support.google.com/accounts/answer/185833):
- `MAIL_SERVER`: `smtp.gmail.com`
- `MAIL_PORT`: `587`
- `MAIL_USERNAME`: your Gmail address
- `MAIL_PASSWORD`: your 16-character App Password

---

## Poe the Poet Tasks

All common developer tasks are available via [Poe the Poet](https://poethepoet.natn.io/):

| Command | Description |
|---------|-------------|
| `poe test` | Run the full test suite with coverage (≥ 80% required) |
| `poe test-ui` | Run Playwright browser UI tests for the static website in `site/` |
| `poe install-browsers` | Install the Playwright Chromium browser (one-time setup, required before `poe test-ui`) |
| `poe lint` | Lint source code and tests with Ruff |
| `poe format` | Auto-format source code and tests with Ruff |
| `poe run` | Run the CLI (`platelet-movie`) |
| `poe generate` | Regenerate the region-specific `site/data-*.json` files with fresh movie data and Lady Whistledown commentary (fetches 50 pages per region by default) |
| `poe site` | Serve the static website locally for preview (port 8000) |

### Examples

```bash
# Run tests with coverage
poe test

# Install Playwright's Chromium browser (one-time setup)
poe install-browsers

# Run browser-based UI tests for the website
poe test-ui

# Lint
poe lint

# Format code
poe format

# Regenerate the website data (fetches fresh movies & generates commentary)
poe generate

# Regenerate with custom max-pages for faster testing (default: 50)
python scripts/generate_site_data.py --max-pages 5

# Preview the static site locally
poe site
# Then open http://localhost:8000 in your browser
# Works in GitHub Codespaces (port is auto-forwarded)
```

---

## Development

### Generating Site Data

The `scripts/generate_site_data.py` script fetches movie data from TMDB and generates Lady Whistledown commentary for the static website. It supports generating data for multiple Netflix regions.

**Usage:**
```bash
# Generate data for all supported regions (US, GB, IN) - default behavior
python scripts/generate_site_data.py

# Generate with custom max-pages for faster testing (all regions)
python scripts/generate_site_data.py --max-pages 5

# Generate for a specific region only
python scripts/generate_site_data.py --region US
python scripts/generate_site_data.py --region GB
python scripts/generate_site_data.py --region IN

# Or use the Poe task (generates all regions with default 50 pages)
poe generate
```

**Options:**
- `--max-pages INTEGER`: Maximum number of TMDB result pages to fetch (default: 50, each page contains ~20 movies). Use a positive integer. Invalid limits stop generation before any files are written.
- `--region CODE`: Netflix region code (US, GB, or IN). If not specified, generates data for all supported regions.

**Output:**
The script generates region-specific data files in the `site/` directory:
- `data-us.json` - United States Netflix catalog
- `data-gb.json` - United Kingdom Netflix catalog
- `data-in.json` - India Netflix catalog

**Note:** Using a lower `--max-pages` value is recommended for faster end-to-end testing during development.

### Running Tests Manually

```bash
pytest tests/ --ignore=tests/ui -v --cov=platelet_movie --cov-report=term-missing
```

**Note:** `tests/ui` is excluded above because it requires Playwright's Chromium browser (`poe install-browsers`) and exercises the static website rather than the `platelet_movie` package. Running `pytest tests/` without `--ignore=tests/ui` will also collect it and can fail if the browser isn't installed. See "UI Browser Tests (Playwright)" below to run it separately with `poe test-ui`.

### UI Browser Tests (Playwright)

The static website in `site/` has a Playwright-based UI test suite in `tests/ui/` that exercises real browser behavior (DOM visibility, CSS cascade effects, and user interactions) rather than just JavaScript logic. This catches regressions that unit tests can't, such as a CSS rule silently overriding a JavaScript-driven visibility toggle.

**One-time setup:**
```bash
poe install-browsers   # installs the Playwright Chromium browser
```

**Running the UI tests:**
```bash
poe test-ui
```

The tests serve `site/` over a local HTTP server and mock the `data-{region}.json` network responses (via Playwright route interception), so they run deterministically without depending on or mutating the real generated site data files. They are excluded from `poe test` / the coverage requirement since they exercise the static website rather than the `platelet_movie` package, and are run as a separate step in CI.

**Coverage includes:**
- The runtime display toggle ("Show Runtime in Minutes" / "Show Runtime in Hrs & Mins") correctly shows only the matching filter input format (minutes-only vs. hours+minutes) — a regression test for a CSS specificity bug where `.filter-group { display: flex }` silently overrode the `hidden` attribute
- Runtime value conversion between the two filter input formats
- Filter validation (maximum runtime must be ≥ minimum runtime)
- Reset-to-defaults behavior
- Basic rendering of movies from the data feed

### Code Coverage

The project requires **≥ 80% code coverage** (enforced by CI) for both the `platelet_movie` package and the `scripts` directory.

All TMDB API interactions are tested by mocking the `requests.get` calls via `pytest-mock`. The Lady Whistledown commentary generator (`scripts/lady_whistledown.py`) is also tested with mocked OpenAI API calls and is included in coverage requirements.

### Code Quality with SonarCloud

The project uses [SonarCloud](https://sonarcloud.io/project/overview?id=tegataiprime_Platelet-Movie) for continuous code quality and security analysis.

**Integration Points:**

1. **SonarLint VS Code Extension** - Real-time feedback while coding
   - Shows issues directly in the editor
   - Configured in connected mode with `tegataiprime` organization
   - Project key: `tegataiprime_Platelet-Movie`

2. **SonarQube MCP Server** - AI-assisted code analysis via GitHub Copilot
   - Available in GitHub Codespaces
   - Integrates security scanning into development workflow
   - Requires `SONAR_TOKEN` environment variable

**Setup in Codespaces:**

The devcontainer is pre-configured with:
- SonarLint extension for VS Code
- Docker support for running the SonarQube MCP server
- Automatic injection of `SONAR_TOKEN` from Codespace secrets

To enable SonarCloud features:
1. Add `SONAR_TOKEN` as a [Codespace secret](https://github.com/tegataiprime/Platelet-Movie/settings/secrets/codespaces)
2. Configure SonarLint connection via Command Palette → "SonarLint: Add SonarCloud Connection"
3. Use organization key: `tegataiprime`

**Code Quality Standards:**

All code must pass SonarCloud quality gates before merging:
- 🔴 **Blockers**: Must fix immediately - prevents merge
- 🟠 **Critical/High**: Fix before merge
- 🟡 **Medium**: Fix in same PR if possible, create issue if not
- ⚪ **Low/Info**: Optional improvements

CI and devcontainer dependency installs set Poetry's `installer.only-binary` policy to `:all:`. This prevents dependencies from being built from source during those installs; if a dependency has no compatible wheel, installation fails rather than running its source build scripts.

See [.github/copilot-instructions.md](.github/copilot-instructions.md) for detailed code quality guidelines.

### Continuous Integration

The project uses GitHub Actions to ensure code quality:

**Pull Request Testing** (`test-pr.yml`):
- Runs linting with Ruff (`poe lint`)
- Executes the full test suite with coverage (`poe test`)
- Enforces the 80% coverage threshold
- Installs Playwright's Chromium browser and runs the website UI test suite (`poe test-ui`)
- Triggers on: PR opened, synchronized, reopened, or marked ready for review

**Main Branch Testing** (`test-main.yml`):
- Runs linting, the full test suite, and the Playwright UI test suite on every push to `main`
- Validates that merged code maintains quality standards
- Provides immediate feedback if issues slip through

**PR Movie Report Test** (`pr-movie-report-test.yml`):
- End-to-end functional test of the weekly movie report workflow
- Runs the full `platelet-movie` CLI with the same configuration as the weekly report
- Generates Lady Whistledown commentary using the OpenAI API
- Posts the complete report as a PR comment (instead of sending email)
- Validates that the entire movie discovery and reporting pipeline works correctly
- Triggers on: PR opened, synchronized, reopened

**GitHub Pages Deployment** (`deploy-github-pages.yml`):
- Automatically generates and deploys the static website
- Runs every Friday at 8:00 PM UTC (same schedule as the weekly email)
- Generates movie data and Lady Whistledown commentary for the US, UK, and India region files
- Deploys to GitHub Pages for public viewing
- Can be triggered manually from the Actions tab

**Note:** To block PRs from being merged when tests fail, configure branch protection rules in repository settings to require the "Test Pull Request" workflow to pass before merging.

### Project Structure

```
Platelet-Movie/
├── .github/
│   ├── workflows/
│   │   ├── weekly-movie-report.yml       # Weekly email report automation
│   │   ├── deploy-github-pages.yml       # GitHub Pages deployment
│   │   ├── pr-movie-report-test.yml      # E2E functional test for PRs
│   │   ├── test-pr.yml                   # PR testing (lint + coverage)
│   │   └── test-main.yml                 # Main branch testing
│   └── copilot-instructions.md           # Development guidelines for GitHub Copilot
├── .devcontainer/
│   ├── devcontainer.json                 # Codespaces configuration
│   └── post-create.sh                    # Container setup script
├── .vscode/
│   ├── settings.json                     # Workspace settings
│   ├── mcp.json                          # MCP server configuration
│   └── mcp.md                            # MCP server documentation
├── site/                                 # GitHub Pages static site
│   ├── index.html                        # Main HTML page
│   ├── styles.css                        # Regency palette, typography, and themes
│   ├── app.js                            # Filtering, sorting, favourites, and themes
│   ├── telemetry.js                      # Privacy-conscious Umami event tracking
│   ├── telemetry-config.js               # Generated telemetry configuration
│   ├── preview.png                       # Header banner and social preview image
│   └── data-{us,gb,in}.json              # Generated regional movie data
├── platelet_movie/
│   ├── __init__.py       # Package metadata
│   ├── cli.py            # Click-based CLI entry point
│   ├── tmdb_client.py    # TMDB API client (fetches movies, posters, descriptions)
│   ├── config.py         # 12-Factor configuration (env vars)
│   ├── models.py         # Movie data model (with poster_url field)
│   └── formatters.py     # Output formatters (markdown, HTML, CSV, JSON)
├── tests/
│   ├── __init__.py
│   ├── test_cli.py
│   ├── test_tmdb_client.py
│   ├── test_config.py
│   ├── test_models.py
│   ├── test_generate_site_data.py
│   ├── test_lady_whistledown.py
│   ├── test_telemetry.py
│   └── ui/                 # Playwright browser UI tests for site/
│       ├── conftest.py
│       ├── test_regency_typography.py
│       ├── test_runtime_filter_toggle.py
│       ├── test_section_ornaments.py
│       ├── test_social_meta_tags.py
│       └── test_theater_theme.py
├── scripts/
│   ├── generate_site_data.py # Regional site data and telemetry config generator
│   └── lady_whistledown.py   # OpenAI-powered commentary generator
├── pyproject.toml        # Poetry + Poe tasks + Ruff config
├── poetry.lock
└── README.md
```

### Architecture

Platelet-Movie is designed as a **12-Factor Application**:

1. **Codebase** – single repository, tracked in git
2. **Dependencies** – all declared in `pyproject.toml`, managed by Poetry
3. **Config** – stored in environment variables (`TMDB_API_KEY`, `TMDB_REGION`)
4. **Processes** – stateless CLI process; no shared state

#### Data Flow

```
CLI (cli.py)
  │
  └─► Config (config.py)          ← environment variables
        │
        └─► TMDBClient (tmdb_client.py)
              │
              ├─► TMDB /discover/movie API
              │      └─► Filter by Netflix provider
              │
              ├─► TMDB /movie/{id} API
              │      └─► Get runtime
              │
              ├─► TMDB /movie/{id}/watch/providers API
              │      └─► Verify Netflix availability in region
              │
              └─► [Movie]  →  sorted list  →  CLI output
```

---

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details on:

- Code of conduct
- Development setup
- Testing requirements
- Code style guidelines
- Pull request process

---

## Acknowledgements & Disclaimers

### 📊 Data Source

This product uses the [TMDB API](https://www.themoviedb.org/) but is not endorsed or certified by TMDB. Movie data, ratings, and Netflix availability information are provided by [The Movie Database (TMDB)](https://www.themoviedb.org/).

### ⚠️ Accuracy Disclaimer

Netflix availability and movie data may have a 24-48 hour lag from TMDB's updates. Regional availability varies, and content may be removed or added without notice. Always verify movie availability on Netflix before your donation appointment.

### ✍️ Commentary Attribution

"Lady Whistledown" commentary is AI-generated in the style of the character from *Bridgerton*, a Netflix series created by Chris Van Dusen and produced by Shondaland. *Bridgerton* is based on the novels by Julia Quinn. This is a parody/homage and is not affiliated with Netflix, Shondaland, or Julia Quinn.

### 🩸 About Platelet Donation

Platelet donation typically takes 2-3 hours and helps cancer patients, trauma victims, and surgical patients. Learn more about platelet donation at the [American Red Cross](https://www.redcross.org/give-blood/how-to-donate/types-of-blood-donations/platelet-donation.html).

### ⚠️ Red Cross Disclaimer

This project is not affiliated with, endorsed by, or connected to the American Red Cross or any other Red Cross organization. References and links related to platelet donation are provided for informational purposes only. All trademarks belong to their respective owners.

---

## License

This project is licensed under the terms of the [MIT License](LICENSE).
