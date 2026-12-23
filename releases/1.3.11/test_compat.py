import hashlib, json, shutil, sys, tempfile, unittest, zipfile
from pathlib import Path
from unittest.mock import Mock, patch

WORK = Path(__file__).resolve().parent
# Running from the published repository: extract the exact release ZIP into
# a disposable directory; never install into the user's Kodi profile.
BUILD_TMP = tempfile.TemporaryDirectory()
with zipfile.ZipFile(WORK.parents[1] / "script.streamselect.installer/script.streamselect.installer-1.3.11.zip") as archive:
    archive.extractall(BUILD_TMP.name)
ADDON = Path(BUILD_TMP.name) / "script.streamselect.installer"
sys.path.insert(0, str(ADDON))
from installer_core import build_plan, safe_extract, addon_metadata, has_entry_points, helper_languages, sync_language
from tmdb_compat import prepare_zip, verify_zip, SHA256, ZIP_NAME

HELPER = "plugin.video.themoviedb.helper"
RES = ADDON / "resources"
MANIFEST = json.loads((RES / "manifest.json").read_text())
HELPER_PACKAGE = next(p for p in MANIFEST["packages"] if p["id"] == HELPER)

class CompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.stage = self.root / "stage"
        self.installed = self.root / "addons"
        self.installed.mkdir()
        safe_extract(RES / "payload.zip", self.stage, MANIFEST["sha256"], HELPER)

    def tearDown(self):
        self.temp.cleanup()

    def install_copy(self, version=None):
        target = self.installed / HELPER
        shutil.copytree(self.stage / HELPER, target)
        if version:
            p = target / "addon.xml"
            p.write_text(p.read_text(encoding="utf-8").replace('version="6.17.9"', f'version="{version}"', 1), encoding="utf-8")
        return target

    def test_new_install(self):
        self.assertEqual(HELPER_PACKAGE["version"], "6.17.9")
        self.assertEqual(HELPER_PACKAGE["minimum"], "6.17.9")
        self.assertEqual(len(build_plan(self.stage, self.installed, [HELPER_PACKAGE])), 1)

    def test_repaired_shield_stays_at_6179(self):
        self.install_copy()
        self.assertEqual(build_plan(self.stage, self.installed, [HELPER_PACKAGE]), [])

    def test_healthy_newer_version_untouched(self):
        self.install_copy("6.22.9")
        self.assertEqual(build_plan(self.stage, self.installed, [HELPER_PACKAGE]), [])

    def test_older_version_upgraded(self):
        self.install_copy("6.16.0")
        self.assertEqual(len(build_plan(self.stage, self.installed, [HELPER_PACKAGE])), 1)

    def test_corrupt_newer_not_overwritten(self):
        from installer_core import InstallError
        target = self.install_copy("6.22.9")
        (target / "resources/plugin.py").unlink()
        with self.assertRaises(InstallError):
            build_plan(self.stage, self.installed, [HELPER_PACKAGE])

    def test_recovery_zip_verified_and_idempotent(self):
        home = self.root / "home"
        home.mkdir()
        original = RES / ZIP_NAME
        verify_zip(original)
        path = prepare_zip(original, home)
        self.assertEqual(path.parent, home / "streamselect-recovery")
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), SHA256)
        self.assertEqual(prepare_zip(original, home), path)

    def test_bad_zip_rejected_without_writes(self):
        home = self.root / "home"
        home.mkdir()
        bad = self.root / "bad.zip"
        bad.write_bytes(b"corrupt")
        with self.assertRaises(ValueError):
            prepare_zip(bad, home)
        self.assertEqual(list(home.iterdir()), [])

    def test_german_locale_supported(self):
        languages = helper_languages(self.stage / HELPER / "resources/tmdbhelper/lib/addon/consts.py")
        addon = Mock()
        value = [0]
        addon.getSettingInt.side_effect = lambda _: value[0]
        addon.setSettingInt.side_effect = lambda _, index: value.__setitem__(0, index)
        self.assertEqual(sync_language(addon, "de-DE", languages).lower(), "de-de")

if __name__ == "__main__":
    unittest.main(verbosity=2)
