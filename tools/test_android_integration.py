#!/usr/bin/env python3
"""Fast isolated tests for UNIVERSAL FAMILY TV's Kodi source integration."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import apply_universal_family_tv as integration


class AndroidIntegrationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "kodi"
        (self.source / "tools/android/packaging/xbmc").mkdir(parents=True)
        (self.source / "system/settings").mkdir(parents=True)
        (self.source / "version.txt").write_text(
            "APP_NAME Kodi\nAPP_PACKAGE org.xbmc.kodi\n"
            "APP_VERSION_MAJOR 21\nAPP_VERSION_MINOR 2\n",
            encoding="utf-8",
        )
        (self.source / "tools/android/packaging/xbmc/strings.xml.in").write_text(
            '<resources><string name="app_name">@APP_NAME@</string>'
            '<string name="search_hint">@APP_NAME@</string></resources>',
            encoding="utf-8",
        )
        (self.source / "system/settings/settings.xml").write_text(
            '<settings><setting id="lookandfeel.skin"><default>'
            'skin.estuary</default></setting></settings>',
            encoding="utf-8",
        )
        (self.source / ".git").mkdir()

    def tearDown(self) -> None:
        self.temp.cleanup()

    @patch.object(integration.subprocess, "check_call")
    @patch.object(integration.subprocess, "check_output")
    def test_prepare_sets_standalone_identity_and_default_skin(self, git_head, render_assets) -> None:
        git_head.return_value = integration.EXPECTED_COMMIT
        integration.prepare_source(self.source)

        version = (self.source / "version.txt").read_text(encoding="utf-8")
        self.assertIn("APP_NAME UniversalFamilyTV", version)
        self.assertIn(
            f"APP_PACKAGE {integration.APP_PACKAGE}", version
        )
        self.assertNotIn("APP_PACKAGE org.xbmc.kodi", version)

        strings = (
            self.source / "tools/android/packaging/xbmc/strings.xml.in"
        ).read_text(encoding="utf-8")
        self.assertEqual(strings.count(integration.APP_LABEL), 2)

        settings = (
            self.source / "system/settings/settings.xml"
        ).read_text(encoding="utf-8")
        self.assertIn(
            f"<default>{integration.SKIN_ID}</default>", settings
        )

    def test_stage_copies_complete_skin_addon(self) -> None:
        project_root = Path(__file__).resolve().parent.parent
        prefix = self.root / "depends"
        integration.stage_skin(project_root, prefix)
        installed = (
            prefix / "share/kodi/addons" / integration.SKIN_ID
        )
        self.assertTrue((installed / "addon.xml").is_file())
        self.assertTrue((installed / "1080i/Home.xml").is_file())
        self.assertTrue(
            (installed / "1080i/custom-1106-settings.xml").is_file()
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
