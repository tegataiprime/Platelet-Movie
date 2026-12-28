"""Tests for scripts/generate_site_data.py."""

import json
import subprocess
import sys
from datetime import datetime, timezone
from io import StringIO
from pathlib import Path
from unittest.mock import MagicMock, call, mock_open, patch

import pytest

# Import after modifying path to include scripts directory
PROJECT_ROOT = Path(__file__).parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))
from generate_site_data import (  # noqa: E402
    generate_site_data,
    get_commentary,
    get_movie_data,
    prepare_telemetry_config,
    run_command,
    save_telemetry_config,
)


class TestRunCommand:
    """Tests for run_command function."""

    @patch("subprocess.run")
    def test_successful_command_returns_stdout(self, mock_run):
        """Test that successful command execution returns stdout."""
        mock_result = MagicMock()
        mock_result.stdout = "command output"
        mock_result.returncode = 0
        mock_run.return_value = mock_result

        result = run_command(["echo", "hello"])

        assert result == "command output"
        mock_run.assert_called_once_with(
            ["echo", "hello"],
            capture_output=True,
            text=True,
            check=True,
        )

    @patch("subprocess.run")
    @patch("sys.stderr", new_callable=StringIO)
    def test_failed_command_prints_error_and_raises(self, mock_stderr, mock_run):
        """Test that failed command prints error to stderr and raises exception."""
        mock_run.side_effect = subprocess.CalledProcessError(
            returncode=1,
            cmd=["fake-command"],
            stderr="command failed",
        )

        with pytest.raises(subprocess.CalledProcessError):
            run_command(["fake-command"])

        assert "Error running command" in mock_stderr.getvalue()
        assert "command failed" in mock_stderr.getvalue()


class TestPrepareTelemetryConfig:
    """Tests for static-site telemetry configuration."""

    def test_disabled_config_omits_umami_settings(self):
        """Telemetry is disabled unless explicitly enabled."""
        assert prepare_telemetry_config(enabled=False) == {"enabled": False}

    def test_enabled_config_uses_default_umami_script_url(self):
        """Enabled telemetry includes only public Umami client settings."""
        assert prepare_telemetry_config(enabled=True, website_id="website-id") == {
            "enabled": True,
            "websiteId": "website-id",
            "scriptUrl": "https://cloud.umami.is/script.js",
        }

    def test_enabled_config_requires_website_id(self):
        """Enabled telemetry cannot generate a non-functional script configuration."""
        with pytest.raises(ValueError, match="UMAMI_WEBSITE_ID"):
            prepare_telemetry_config(enabled=True)

    def test_enabled_config_requires_https_script_url(self):
        """Enabled telemetry rejects script URLs that the browser client cannot load."""
        with pytest.raises(ValueError, match="UMAMI_SCRIPT_URL"):
            prepare_telemetry_config(
                enabled=True,
                website_id="website-id",
                script_url="http://example.com/script.js",
            )


class TestSaveTelemetryConfig:
    """Tests for telemetry config file generation."""

    @patch("pathlib.Path.write_text")
    @patch("pathlib.Path.mkdir")
    def test_creates_site_directory_before_writing(self, mock_mkdir, mock_write_text):
        """Telemetry config writer creates the site directory when needed."""
        save_telemetry_config({"enabled": False})
        mock_mkdir.assert_called_once_with(parents=True, exist_ok=True)
        mock_write_text.assert_called_once()


class TestGetMovieData:
    """Tests for get_movie_data function."""

    @patch("generate_site_data.run_command")
    @patch("sys.stderr", new_callable=StringIO)
    def test_successful_movie_data_fetch(self, mock_stderr, mock_run_command):
        """Test successful fetching and parsing of movie data."""
        mock_movies = [
            {
                "title": "The Matrix",
                "runtime_minutes": 136,
                "year": 1999,
                "genres": ["Action", "Sci-Fi"],
                "rating": 8.7,
                "certification": "R",
            },
            {
                "title": "Inception",
                "runtime_minutes": 148,
                "year": 2010,
                "genres": ["Action", "Sci-Fi", "Thriller"],
                "rating": 8.8,
                "certification": "PG-13",
            },
        ]
        mock_run_command.return_value = json.dumps(mock_movies)

        result = get_movie_data()

        assert result == mock_movies
        assert len(result) == 2
        assert result[0]["title"] == "The Matrix"
        mock_run_command.assert_called_once_with(
            [
                "platelet-movie",
                "--format",
                "json",
                "--min-minutes",
                "90",
                "--max-minutes",
                "160",
                "--max-pages",
                "50",
                "--region",
                "US",
            ]
        )
        assert "Fetching movie data from TMDB for region US..." in mock_stderr.getvalue()

    @patch("generate_site_data.run_command")
    def test_invalid_json_raises_error(self, mock_run_command):
        """Test that invalid JSON response raises JSONDecodeError."""
        mock_run_command.return_value = "not valid json{"

        with pytest.raises(json.JSONDecodeError):
            get_movie_data()

    @patch("generate_site_data.run_command")
    def test_empty_json_array(self, mock_run_command):
        """Test handling of empty movie array."""
        mock_run_command.return_value = "[]"

        result = get_movie_data()

        assert result == []

    @patch("generate_site_data.run_command")
    def test_cli_command_failure_propagates(self, mock_run_command):
        """Test that CLI command failure is propagated."""
        mock_run_command.side_effect = subprocess.CalledProcessError(
            returncode=1,
            cmd=["platelet-movie", "--format", "json"],
            stderr="API key missing",
        )

        with pytest.raises(subprocess.CalledProcessError):
            get_movie_data()

    @patch("generate_site_data.run_command")
    def test_custom_max_pages(self, mock_run_command):
        """Test that custom max_pages value is passed to CLI."""
        mock_run_command.return_value = "[]"

        get_movie_data(max_pages=10)

        mock_run_command.assert_called_once_with(
            [
                "platelet-movie",
                "--format",
                "json",
                "--min-minutes",
                "90",
                "--max-minutes",
                "160",
                "--max-pages",
                "10",
                "--region",
                "US",
            ]
        )

    @patch("generate_site_data.run_command")
    def test_max_pages_as_string(self, mock_run_command):
        """Test that max_pages can be passed as a string (e.g., from CLI args)."""
        mock_run_command.return_value = "[]"

        get_movie_data(max_pages="25")

        mock_run_command.assert_called_once_with(
            [
                "platelet-movie",
                "--format",
                "json",
                "--min-minutes",
                "90",
                "--max-minutes",
                "160",
                "--max-pages",
                "25",
                "--region",
                "US",
            ]
        )

    @patch("generate_site_data.run_command")
    def test_get_movie_data_with_gb_region(self, mock_run_command):
        """Test that custom region value is passed to CLI."""
        mock_run_command.return_value = "[]"

        get_movie_data(region="GB")

        mock_run_command.assert_called_once_with(
            [
                "platelet-movie",
                "--format",
                "json",
                "--min-minutes",
                "90",
                "--max-minutes",
                "160",
                "--max-pages",
                "50",
                "--region",
                "GB",
            ]
        )

    @pytest.mark.parametrize("region", ["US --max-pages=1", "-h", "U;S"])
    @patch("generate_site_data.run_command")
    def test_rejects_invalid_region_before_running_command(self, mock_run_command, region):
        """Test that non-country-code regions cannot add CLI arguments."""
        with pytest.raises(ValueError, match="region"):
            get_movie_data(region=region)

        mock_run_command.assert_not_called()

    @pytest.mark.parametrize("max_pages", ["--help", "1 2", "0", "-1", "\u0661"])
    @patch("generate_site_data.run_command")
    def test_rejects_invalid_max_pages_before_running_command(self, mock_run_command, max_pages):
        """Test that invalid page counts cannot add CLI arguments."""
        with pytest.raises(ValueError, match="max_pages"):
            get_movie_data(max_pages=max_pages)

        mock_run_command.assert_not_called()


class TestGetCommentary:
    """Tests for get_commentary function."""

    @patch("subprocess.run")
    @patch("sys.stderr", new_callable=StringIO)
    def test_commentary_from_movie_list(self, mock_stderr, mock_subprocess_run):
        """Test generating commentary from a list of movie dicts."""
        mock_result = MagicMock()
        mock_result.stdout = "Dear Reader, what a delightful selection!"
        mock_result.returncode = 0
        mock_subprocess_run.return_value = mock_result

        movies = [
            {"title": "The Matrix", "runtime_minutes": 136, "year": 1999},
            {"title": "Inception", "runtime_minutes": 148, "year": 2010},
        ]

        result = get_commentary(movies)

        assert result == "Dear Reader, what a delightful selection!"
        assert "Generating Lady Whistledown commentary..." in mock_stderr.getvalue()

        # Verify the subprocess was called correctly
        call_args = mock_subprocess_run.call_args
        assert call_args[1]["input"].startswith("Movies:\n")
        assert "- The Matrix (136m, 1999)" in call_args[1]["input"]
        assert "- Inception (148m, 2010)" in call_args[1]["input"]
        assert call_args[1]["capture_output"] is True
        assert call_args[1]["text"] is True
        assert call_args[1]["check"] is True

    @patch("subprocess.run")
    def test_commentary_from_markdown_string(self, mock_subprocess_run):
        """Test generating commentary from a markdown string."""
        mock_result = MagicMock()
        mock_result.stdout = "Dear Reader, scandalous!"
        mock_result.returncode = 0
        mock_subprocess_run.return_value = mock_result

        markdown = "- The Matrix (136m, 1999)\n- Inception (148m, 2010)"

        result = get_commentary(markdown)

        assert result == "Dear Reader, scandalous!"

        # Verify the input was passed as-is
        call_args = mock_subprocess_run.call_args
        assert call_args[1]["input"] == markdown

    @patch("subprocess.run")
    def test_commentary_strips_trailing_whitespace(self, mock_subprocess_run):
        """Test that trailing whitespace is stripped from commentary."""
        mock_result = MagicMock()
        mock_result.stdout = "Commentary text\n\n  "
        mock_result.returncode = 0
        mock_subprocess_run.return_value = mock_result

        result = get_commentary([{"title": "Test", "runtime_minutes": 100, "year": 2020}])

        assert result == "Commentary text"

    @patch("subprocess.run")
    def test_commentary_handles_missing_movie_fields(self, mock_subprocess_run):
        """Test that missing movie fields use default values."""
        mock_result = MagicMock()
        mock_result.stdout = "Commentary"
        mock_result.returncode = 0
        mock_subprocess_run.return_value = mock_result

        movies = [
            {},  # All fields missing
            {"title": "Only Title"},  # Missing runtime and year
            {"runtime_minutes": 100},  # Missing title and year
        ]

        get_commentary(movies)

        call_args = mock_subprocess_run.call_args
        markdown_input = call_args[1]["input"]
        assert "- Unknown (?m, )" in markdown_input
        assert "- Only Title (?m, )" in markdown_input
        assert "- Unknown (100m, )" in markdown_input

    @patch("subprocess.run")
    def test_lady_whistledown_script_failure_raises(self, mock_subprocess_run):
        """Test that lady_whistledown.py failure raises exception."""
        mock_subprocess_run.side_effect = subprocess.CalledProcessError(
            returncode=1,
            cmd=["python", "lady_whistledown.py"],
            stderr="API error",
        )

        with pytest.raises(subprocess.CalledProcessError):
            get_commentary([{"title": "Test", "runtime_minutes": 100, "year": 2020}])


class TestGenerateSiteData:
    """Tests for generate_site_data function."""

    @patch("generate_site_data.get_movie_data")
    @patch("generate_site_data.get_commentary")
    @patch("generate_site_data.generate_telemetry_config")
    @patch("builtins.open", new_callable=mock_open)
    @patch("pathlib.Path.mkdir")
    @patch("sys.stderr", new_callable=StringIO)
    @patch("generate_site_data.datetime")
    def test_successful_site_data_generation(
        self,
        mock_datetime,
        mock_stderr,
        mock_mkdir,
        mock_file,
        mock_generate_telemetry_config,
        mock_get_commentary,
        mock_get_movie_data,
    ):
        """Test successful generation of site data JSON for all supported regions."""
        # Mock current time
        mock_now = datetime(2026, 4, 14, 12, 0, 0, tzinfo=timezone.utc)
        mock_datetime.now.return_value = mock_now

        # Mock movie data
        mock_movies = [
            {"title": "The Matrix", "runtime_minutes": 136, "year": 1999},
            {"title": "Inception", "runtime_minutes": 148, "year": 2010},
        ]
        mock_get_movie_data.return_value = mock_movies

        # Mock commentary
        mock_get_commentary.return_value = "Dear Reader, what a selection!"

        # Run the function (should generate for all 3 regions: US, GB, IN)
        generate_site_data()

        # Verify get_movie_data was called 3 times (once per region)
        assert mock_get_movie_data.call_count == 3
        expected_calls = [
            call(max_pages=50, region="US"),
            call(max_pages=50, region="GB"),
            call(max_pages=50, region="IN"),
        ]
        mock_get_movie_data.assert_has_calls(expected_calls)

        # Verify get_commentary was called 3 times
        assert mock_get_commentary.call_count == 3
        for call_args in mock_get_commentary.call_args_list:
            commentary_arg = call_args[0][0]
            assert "- The Matrix (136m, 1999)" in commentary_arg
            assert "- Inception (148m, 2010)" in commentary_arg

        # Verify directory creation (once for each region)
        assert mock_mkdir.call_count == 3
        mock_mkdir.assert_called_with(parents=True, exist_ok=True)

        # Verify file writing (3 files, one for each region)
        assert mock_file.call_count == 3

        # Verify success message for all regions
        stderr_output = mock_stderr.getvalue()
        assert "Generating data for region: US" in stderr_output
        assert "Generating data for region: GB" in stderr_output
        assert "Generating data for region: IN" in stderr_output
        assert stderr_output.count("✓ Generated") == 3
        assert stderr_output.count("2 movies") == 3

    @patch("generate_site_data.get_movie_data")
    @patch("sys.stderr", new_callable=StringIO)
    def test_movie_data_fetch_failure_exits(self, mock_stderr, mock_get_movie_data):
        """Test that movie data fetch failure exits with code 1 for specific region."""
        mock_get_movie_data.side_effect = subprocess.CalledProcessError(
            returncode=1,
            cmd=["platelet-movie", "--format", "json"],
            stderr="TMDB API error",
        )

        # Pass a specific region; errors should cause SystemExit
        with pytest.raises(SystemExit) as exc_info:
            generate_site_data(region="US")

        assert exc_info.value.code == 1
        assert "Error: Failed to generate site data" in mock_stderr.getvalue()

    @patch("generate_site_data.get_movie_data")
    @patch("sys.stderr", new_callable=StringIO)
    def test_json_decode_error_exits(self, mock_stderr, mock_get_movie_data):
        """Test that JSON decode error causes exit with code 1 when specific region is requested."""
        mock_get_movie_data.side_effect = json.JSONDecodeError("Expecting value", "doc", 0)

        # Pass a specific region; errors should cause SystemExit
        with pytest.raises(SystemExit) as exc_info:
            generate_site_data(region="US")

        assert exc_info.value.code == 1
        assert "Error: Invalid JSON in response" in mock_stderr.getvalue()

    @patch("generate_site_data.get_movie_data")
    @patch("generate_site_data.get_commentary")
    @patch("sys.stderr", new_callable=StringIO)
    def test_unexpected_error_exits(self, mock_stderr, mock_get_commentary, mock_get_movie_data):
        """Test that unexpected errors cause exit with code 1 when specific region is requested."""
        mock_get_movie_data.return_value = [{"title": "Test", "runtime_minutes": 100, "year": 2020}]
        mock_get_commentary.side_effect = RuntimeError("Unexpected error")

        # Pass a specific region; errors should cause SystemExit
        with pytest.raises(SystemExit) as exc_info:
            generate_site_data(region="US")

        assert exc_info.value.code == 1
        assert "Error: Unexpected error during site generation" in mock_stderr.getvalue()

    @patch("generate_site_data.get_movie_data")
    @patch("generate_site_data.get_commentary")
    @patch("builtins.open", new_callable=mock_open)
    @patch("pathlib.Path.mkdir")
    @patch("sys.stderr", new_callable=StringIO)
    def test_handles_empty_movie_list(
        self,
        mock_stderr,
        mock_mkdir,
        mock_file,
        mock_get_commentary,
        mock_get_movie_data,
    ):
        """Test handling of empty movie list."""
        mock_get_movie_data.return_value = []
        mock_get_commentary.return_value = "Dear Reader, alas, no movies!"

        # Test with specific region to avoid multi-region generation
        generate_site_data(region="US")

        # Verify empty movie list is handled
        handle = mock_file()
        written_data = "".join(call.args[0] for call in handle.write.call_args_list)
        site_data = json.loads(written_data)

        assert site_data["movies"] == []
        assert "0 movies" in mock_stderr.getvalue()

    @patch("generate_site_data.get_movie_data")
    @patch("generate_site_data.get_commentary")
    @patch("builtins.open", new_callable=mock_open)
    @patch("pathlib.Path.mkdir")
    def test_handles_movie_dict_with_movies_key(
        self,
        mock_mkdir,
        mock_file,
        mock_get_commentary,
        mock_get_movie_data,
    ):
        """Test handling when get_movie_data returns dict with 'movies' key."""
        mock_movies = [{"title": "Test Movie", "runtime_minutes": 100, "year": 2020}]
        mock_get_movie_data.return_value = {"movies": mock_movies, "total": 1}
        mock_get_commentary.return_value = "Commentary"

        # Test with specific region to avoid multi-region generation
        generate_site_data(region="US")

        # Verify movies are extracted from dict
        handle = mock_file()
        written_data = "".join(call.args[0] for call in handle.write.call_args_list)
        site_data = json.loads(written_data)

        assert site_data["movies"] == mock_movies

    @patch("generate_site_data.generate_telemetry_config")
    @patch("generate_site_data.generate_region_data")
    def test_invalid_page_limit_stops_before_generating_any_files(
        self, mock_generate_region, mock_telemetry, capsys
    ):
        with pytest.raises(SystemExit) as exc_info:
            generate_site_data(max_pages=0)

        assert exc_info.value.code == 1
        assert "max_pages must be a positive integer" in capsys.readouterr().err
        mock_telemetry.assert_not_called()
        mock_generate_region.assert_not_called()

    @patch("generate_site_data.generate_telemetry_config")
    @patch("sys.stderr", new_callable=StringIO)
    def test_telemetry_config_error_exits_cleanly(self, mock_stderr, mock_generate_telemetry):
        """Telemetry config errors are reported without traceback."""
        mock_generate_telemetry.side_effect = ValueError("UMAMI_WEBSITE_ID missing")

        with pytest.raises(SystemExit) as exc_info:
            generate_site_data()

        assert exc_info.value.code == 1
        assert "Error: Invalid telemetry configuration: UMAMI_WEBSITE_ID missing" in (
            mock_stderr.getvalue()
        )


class TestMainEntryPoint:
    """Tests for the __main__ entry point."""

    def test_main_with_default_args(self):
        """Test running script as main with default arguments."""
        script_path = SCRIPTS_DIR / "generate_site_data.py"

        # Run with --help to verify the script can be executed
        result = subprocess.run(
            [sys.executable, str(script_path), "--help"],
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0
        assert "Generate data-{region}.json files" in result.stdout
        assert "--max-pages" in result.stdout
        assert "--region" in result.stdout

    @patch("generate_site_data.generate_site_data")
    def test_main_parses_max_pages_argument(self, mock_generate):
        """Test that __main__ block correctly parses --max-pages argument."""
        script_path = SCRIPTS_DIR / "generate_site_data.py"

        # Note: We can't easily test the actual execution without mocking,
        # but we test that the help text documents the argument correctly
        result = subprocess.run(
            [sys.executable, str(script_path), "--help"],
            capture_output=True,
            text=True,
        )

        assert "Maximum number of pages to fetch from TMDB" in result.stdout
        assert "50" in result.stdout  # default value

    @patch("generate_site_data.generate_site_data")
    def test_main_parses_region_argument(self, mock_generate):
        """Test that __main__ block correctly documents region argument."""
        script_path = SCRIPTS_DIR / "generate_site_data.py"

        result = subprocess.run(
            [sys.executable, str(script_path), "--help"],
            capture_output=True,
            text=True,
        )

        assert "Netflix region code" in result.stdout
        assert "US, GB, IN" in result.stdout
