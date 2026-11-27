"""Exercise the add-on bootstrap with real ZIPs and an isolated config directory."""

import contextlib
import io
import os
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import URLError
import zipfile


STARTUP = Path(__file__).resolve().parents[1] / "batpred-dev" / "rootfs" / "startup.py"


class StartupTests(unittest.TestCase):
    """Check branch downloads, source discovery and preservation of local configuration."""

    def run_startup(self, root, archive_root="batpred-ha-additional-loads-all", valid=True, fail_download=False):
        """Run the real bootstrap without network access, Predbat execution or sleeps."""
        downloads = []

        def download(url, destination):
            """Provide a GitHub-style archive for the requested source."""
            downloads.append((url, destination))
            if fail_download:
                raise URLError("simulated network failure")
            with zipfile.ZipFile(destination, "w") as archive:
                prefix = archive_root + ("/apps/predbat/" if valid else "/not-predbat/")
                archive.writestr(prefix + "hass.py", "combined runtime\n")
                archive.writestr(prefix + "additional_load.py", "fixed and flexible loads\n")
                archive.writestr(prefix + "apps.yaml", "top-level default\n")
                archive.writestr(prefix + "config/apps.yaml", "template config\n")
                archive.writestr(prefix + "config/secrets.yaml", "template secrets\n")

        real_exists = os.path.exists

        def exists(path):
            """Use the bootstrap's standalone fallback instead of the host's /config."""
            return False if path == "/config" else real_exists(path)

        output = io.StringIO()
        with contextlib.chdir(root), contextlib.redirect_stdout(output):
            with patch("urllib.request.urlretrieve", side_effect=download), patch("os.path.exists", side_effect=exists):
                with patch("os.system", return_value=0) as launch, patch("time.sleep") as sleep:
                    try:
                        runpy.run_path(str(STARTUP), run_name="__main__")
                    except SystemExit as exc:
                        return exc.code, downloads, launch, sleep, output.getvalue()
        return 0, downloads, launch, sleep, output.getvalue()

    def test_combined_branch_and_slash_safe_archive(self):
        """A slash-containing ref must install without creating a nested archive path."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            code, downloads, launch, sleep, _ = self.run_startup(root)
            self.assertEqual(code, 0)
            self.assertEqual(downloads[0][0], "https://github.com/Scholdan/batpred/archive/refs/heads/ha/additional-loads-all.zip")
            self.assertEqual(Path(downloads[0][1]).name, "batpred.zip")
            self.assertEqual((root / "hass.py").read_text(), "combined runtime\n")
            self.assertEqual((root / "additional_load.py").read_text(), "fixed and flexible loads\n")
            self.assertEqual((root / "apps.yaml").read_text(), "template config\n")
            self.assertEqual((root / "secrets.yaml").read_text(), "template secrets\n")
            self.assertFalse((root / "unzip").exists())
            launch.assert_called_once()
            self.assertIn("python3 hass.py", launch.call_args.args[0])
            sleep.assert_called_once_with(20)

    def test_archive_directory_is_not_assumed_to_match_branch(self):
        """A different archive prefix must still locate the application sources."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            code, _, launch, _, _ = self.run_startup(root, archive_root="batpred-475162eb")
            self.assertEqual(code, 0)
            self.assertEqual((root / "hass.py").read_text(), "combined runtime\n")
            launch.assert_called_once()

    def test_existing_configuration_survives_refresh(self):
        """Refresh executable sources while keeping both existing configuration files."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "apps.yaml").write_text("my config\n")
            (root / "secrets.yaml").write_text("my secrets\n")
            (root / "hass.py").write_text("old runtime\n")
            code, _, _, _, _ = self.run_startup(root)
            self.assertEqual(code, 0)
            self.assertEqual((root / "hass.py").read_text(), "combined runtime\n")
            self.assertEqual((root / "apps.yaml").read_text(), "my config\n")
            self.assertEqual((root / "secrets.yaml").read_text(), "my secrets\n")

    def test_missing_source_directory_does_not_launch(self):
        """An invalid archive must not overwrite the cached runtime or launch Predbat."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "hass.py").write_text("old runtime\n")
            code, _, launch, sleep, output = self.run_startup(root, valid=False)
            self.assertEqual(code, 1)
            self.assertIn("one apps/predbat source directory", output)
            self.assertEqual((root / "hass.py").read_text(), "old runtime\n")
            launch.assert_not_called()
            sleep.assert_not_called()

    def test_failed_download_does_not_launch(self):
        """A failed download must leave existing files untouched and report a failure."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "apps.yaml").write_text("my config\n")
            code, _, launch, _, output = self.run_startup(root, fail_download=True)
            self.assertEqual(code, 1)
            self.assertIn("simulated network failure", output)
            self.assertEqual((root / "apps.yaml").read_text(), "my config\n")
            launch.assert_not_called()


if __name__ == "__main__":
    unittest.main()
