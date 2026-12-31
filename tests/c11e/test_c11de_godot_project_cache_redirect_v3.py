from __future__ import annotations

import importlib.util
import json
import pathlib
import shutil
import sys
import tempfile
import unittest
import inspect
import os
from unittest.mock import patch

MODULE_PATH = pathlib.Path(__file__).parents[2] / 'tools' / 'c11d' / 'e6' / 'c11de_godot_project_cache_redirect_v3.py'
spec = importlib.util.spec_from_file_location('cache_redirect_v3_test_module', MODULE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


class InterruptingJunctionBackend(mod.FakeJunctionBackend):
    def create(self, link_path, target_path):
        raise KeyboardInterrupt("synthetic prelaunch cache interruption")


class CacheRedirectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = pathlib.Path(self.temp.name)
        self.project = self.base / 'project'
        self.project.mkdir()
        (self.project / 'project.godot').write_text('[application]\nconfig/name="fixture"\n', encoding='utf-8')
        cache = self.project / '.godot'
        (cache / 'imported').mkdir(parents=True)
        (cache / 'imported' / 'sprite.ctex').write_bytes(b'old-import')
        (self.project / 'art').mkdir()
        (self.project / 'art' / 'sprite.png').write_bytes(b'png')
        (self.project / 'art' / 'SpriteResource.gd').write_text('extends RefCounted\n', encoding='utf-8')
        (self.project / 'art' / 'SpriteResource.gd.uid').write_text('uid://dabvri7d1thfm\n', encoding='ascii')
        (self.project / 'art' / 'sprite.png.import').write_text(
            '[remap]\npath="res://.godot/imported/sprite.ctex"\n[deps]\nsource_file="res://art/sprite.png"\ndest_files=["res://.godot/imported/sprite.ctex"]\n',
            encoding='utf-8',
        )
        self.external_parent = self.base / 'external'
        self.external_parent.mkdir()
        self.external = self.external_parent / 'txn-001'

    def tearDown(self):
        self.temp.cleanup()

    def test_read_only_plan_contains_cache_and_import_provenance(self):
        before = mod._tree_identity(self.project / '.godot')['sha256']
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        after = mod._tree_identity(self.project / '.godot')['sha256']
        self.assertEqual(before, after)
        self.assertEqual(plan['status'], 'PREPARED_READ_ONLY_NO_REDIRECT_CREATED')
        self.assertEqual(plan['import_metadata']['sidecar_count'], 1)
        self.assertEqual(plan['import_metadata']['imported_target_count'], 1)
        self.assertEqual(plan['resource_uid_metadata']['sidecar_count'], 1)
        self.assertEqual(plan['resource_uid_metadata']['unique_uid_count'], 1)
        self.assertFalse(self.external.exists())
        self.assertFalse((self.project / '.godot').is_symlink())

    def test_transaction_redirects_cache_and_restores_original_byte_identically(self):
        original = mod._tree_identity(self.project / '.godot')['sha256']
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        tx = mod.CacheRedirectTransaction(plan, backend=mod.FakeJunctionBackend())
        started = tx.begin(runtime_authorized=True, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        self.assertEqual(started['status'], 'ACTIVE_RUNTIME_CACHE_REDIRECT')
        self.assertTrue(tx.backend.is_junction(self.project / '.godot'))
        (tx.runtime_cache / 'imported' / 'new.ctex').write_bytes(b'created by fake Godot')
        tx.register_child(12345)
        tx.mark_child_stopped()
        restored = tx.restore()
        self.assertEqual(restored['receipt']['status'], 'RESTORED_BYTE_IDENTICAL')
        self.assertEqual(restored['receipt']['baseline_cache_sha256'], original)
        self.assertEqual(restored['receipt']['restored_cache_sha256'], original)
        self.assertTrue((self.project / '.godot' / 'imported' / 'sprite.ctex').is_file())
        self.assertFalse((self.project / '.godot' / 'imported' / 'new.ctex').exists())
        self.assertFalse(tx.backend.is_junction(self.project / '.godot'))
        self.assertTrue(tx.runtime_cache.exists())  # retained outside the checkout for evidence

    def test_restore_refuses_while_child_not_confirmed_stopped(self):
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        tx = mod.CacheRedirectTransaction(plan, backend=mod.FakeJunctionBackend())
        tx.begin(runtime_authorized=True, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        tx.register_child(12345)
        with self.assertRaisesRegex(mod.CacheRedirectError, 'CONFIRMED_CHILD_STOP'):
            tx.restore()

    def test_runtime_requires_explicit_one_shot_cache_authority(self):
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        tx = mod.CacheRedirectTransaction(plan, backend=mod.FakeJunctionBackend())
        with self.assertRaisesRegex(mod.CacheRedirectError, 'EXPLICIT_ONE_SHOT'):
            tx.begin(runtime_authorized=False, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        self.assertTrue((self.project / '.godot').is_dir())
        self.assertFalse(self.external.exists())

    def test_preflight_rejects_missing_imported_cache_target(self):
        (self.project / '.godot' / 'imported' / 'sprite.ctex').unlink()
        with self.assertRaisesRegex(mod.CacheRedirectError, 'CACHE_INCOMPLETE'):
            mod.build_cache_redirect_plan(self.project, self.external)

    def test_preflight_rejects_reparse_inside_cache(self):
        # Model a reparse point at the filesystem-inspection seam. This keeps the
        # security test deterministic on Windows hosts without symlink privilege.
        linked = self.project / '.godot' / 'linked'
        linked.mkdir()
        original = mod._is_reparse
        with patch.object(mod, '_is_reparse', side_effect=lambda path: pathlib.Path(path) == linked or original(pathlib.Path(path))):
            with self.assertRaisesRegex(mod.CacheRedirectError, 'REPARSE_POINT_REFUSED'):
                mod.build_cache_redirect_plan(self.project, self.external)

    def test_native_windows_backend_uses_mount_point_control_not_symlink_api(self):
        source = inspect.getsource(mod.WindowsJunctionBackend)
        self.assertIn('FSCTL_SET_REPARSE_POINT', source)
        self.assertIn('IO_REPARSE_TAG_MOUNT_POINT', source)
        self.assertIn('DeviceIoControl', source)
        self.assertNotIn('.symlink_to(', source)

    @unittest.skipUnless(os.name == "nt", "native NTFS junction probe is Windows-only")
    def test_native_windows_junction_round_trip_in_temp_only(self):
        # Exercises the real Win32 mount-point API only inside this test's
        # disposable TemporaryDirectory; never targets the active checkout.
        target = self.base / "native-junction-target"
        target.mkdir()
        sentinel = target / "sentinel.bin"
        sentinel.write_bytes(b"junction-probe")
        link = self.base / "native-junction-link"
        backend = mod.WindowsJunctionBackend()
        backend.create(link, target)
        try:
            self.assertTrue(backend.is_junction(link))
            self.assertEqual(backend.target(link), target.resolve())
            self.assertEqual((link / "sentinel.bin").read_bytes(), b"junction-probe")
        finally:
            if backend.is_junction(link):
                backend.remove(link)
        self.assertFalse(link.exists())
        self.assertTrue(sentinel.is_file())
        self.assertEqual(sentinel.read_bytes(), b"junction-probe")

    def test_preflight_honors_override_cfg_and_requires_named_cache(self):
        (self.project / 'override.cfg').write_text('[application]\nconfig/use_hidden_project_data_directory=false\n', encoding='utf-8')
        # Override selects res://godot. Because the corresponding cache is absent, fail closed.
        with self.assertRaisesRegex(mod.CacheRedirectError, 'CACHE_MISSING'):
            mod.build_cache_redirect_plan(self.project, self.external)

    def test_project_source_import_sidecar_hash_is_rechecked_after_restore(self):
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        tx = mod.CacheRedirectTransaction(plan, backend=mod.FakeJunctionBackend())
        tx.begin(runtime_authorized=True, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        (self.project / 'art' / 'sprite.png.import').write_text('tampered', encoding='utf-8')
        tx.mark_child_stopped()
        with self.assertRaisesRegex(mod.CacheRedirectError, 'SIDECARS_CHANGED'):
            tx.restore()

    def test_preflight_rejects_duplicate_uid_values(self):
        (self.project / 'art' / 'DuplicateResource.gd').write_text('extends RefCounted\n', encoding='utf-8')
        (self.project / 'art' / 'DuplicateResource.gd.uid').write_text('uid://dabvri7d1thfm\n', encoding='ascii')
        with self.assertRaisesRegex(mod.CacheRedirectError, 'RESOURCE_UID_DUPLICATE'):
            mod.build_cache_redirect_plan(self.project, self.external)

    def test_preflight_rejects_invalid_uid_sidecar_text(self):
        path = self.project / 'art' / 'SpriteResource.gd.uid'
        path.write_text('uid://zz-invalid\n', encoding='ascii')
        with self.assertRaisesRegex(mod.CacheRedirectError, 'RESOURCE_UID_SIDECAR_FORMAT_INVALID'):
            mod.build_cache_redirect_plan(self.project, self.external)

    def test_project_uid_sidecar_hash_is_rechecked_after_restore(self):
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        tx = mod.CacheRedirectTransaction(plan, backend=mod.FakeJunctionBackend())
        tx.begin(runtime_authorized=True, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        (self.project / 'art' / 'SpriteResource.gd.uid').write_text('uid://dmy07fjpoxti2\n', encoding='ascii')
        tx.register_child(12346)
        tx.mark_child_stopped()
        with self.assertRaisesRegex(mod.CacheRedirectError, 'PROJECT_UID_SIDECARS_CHANGED_DURING_GODOT_RUNTIME'):
            tx.restore()
        self.assertTrue((tx.external / 'POISONED.json').is_file())


    def test_abandoned_active_redirect_requires_operator_confirmation_and_restores(self):
        original = mod._tree_identity(self.project / ".godot")["sha256"]
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        backend = mod.FakeJunctionBackend()
        tx = mod.CacheRedirectTransaction(plan, backend=backend)
        tx.begin(runtime_authorized=True, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        tx.register_child(987654321)
        self.assertFalse((self.external / "POISONED.json").exists())
        state = json.loads(tx.state_path.read_text(encoding="utf-8"))
        import_result = {"sidecar_manifest_sha256": state["import_sidecar_manifest_sha256"]}
        uid_result = {"sidecar_manifest_sha256": state["resource_uid_sidecar_manifest_sha256"]}
        with patch.object(mod, "_pid_is_alive", return_value=False), patch.object(mod, "_parse_import_destinations", return_value=import_result), patch.object(mod, "_parse_resource_uid_sidecars", return_value=uid_result):
            with self.assertRaisesRegex(mod.CacheRedirectError, "RECOVERY_REQUIRES_OPERATOR_CONFIRMATION"):
                mod.recover_poisoned_redirect(self.external, backend=backend, operator_confirmed_no_live_godot=False)
            recovered = mod.recover_poisoned_redirect(self.external, backend=backend, operator_confirmed_no_live_godot=True)
        self.assertEqual(recovered["receipt"]["status"], "RESTORED_BYTE_IDENTICAL_BY_ABANDONED_TRANSACTION_RECOVERY")
        self.assertEqual(mod._tree_identity(self.project / ".godot")["sha256"], original)
        self.assertFalse(backend.is_junction(self.project / ".godot"))

    def test_abandoned_active_redirect_refuses_live_godot_pid_even_with_operator_confirmation(self):
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        backend = mod.FakeJunctionBackend()
        tx = mod.CacheRedirectTransaction(plan, backend=backend)
        tx.begin(runtime_authorized=True, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        tx.register_child(987654322)
        with patch.object(mod, "_pid_is_alive", return_value=True):
            with self.assertRaisesRegex(mod.CacheRedirectError, "RECOVERY_BLOCKED_GODOT_PID_STILL_ALIVE"):
                mod.recover_poisoned_redirect(self.external, backend=backend, operator_confirmed_no_live_godot=True)
        self.assertTrue(backend.is_junction(self.project / ".godot"))

    def test_keyboard_interrupt_during_begin_restores_original_cache(self):
        original = mod._tree_identity(self.project / ".godot")["sha256"]
        plan = mod.build_cache_redirect_plan(self.project, self.external)
        tx = mod.CacheRedirectTransaction(plan, backend=InterruptingJunctionBackend())
        with self.assertRaisesRegex(KeyboardInterrupt, "synthetic prelaunch cache interruption"):
            tx.begin(runtime_authorized=True, cache_redirect_authorized=True, project_reparse_point_authorized=True)
        restored = mod._tree_identity(self.project / ".godot")["sha256"]
        self.assertEqual(restored, original)
        state = json.loads(tx.state_path.read_text(encoding="utf-8"))
        self.assertEqual(state["status"], "ABORTED_RESTORED_BEFORE_CHILD_START")
        self.assertFalse((self.external / "POISONED.json").exists())

    def test_exact_orphan_allowlist_identity_is_fixed_to_one_prototype_sidecar(self):
        self.assertEqual(len(mod.ORPHAN_IMPORT_ALLOWLIST), 1)
        row = mod.ORPHAN_IMPORT_ALLOWLIST[0]
        self.assertEqual(row["path"], "artifacts/prototypes/c11c_art_direction_review/01_Geometric_Waves/GeometricWaves_v1_seed_1824333595_parametric_ribbon_music.wav.import")
        self.assertEqual(row["sidecar_sha256"], "32748328fe418d3f2c5433fc9a414e9221e5bfb18611e6797bad3080ff5ce923")
        self.assertEqual(row["uid"], "uid://hcg12k8stif3")
        self.assertEqual(row["missing_target_uri"], "res://.godot/imported/GeometricWaves_v1_seed_1824333595_parametric_ribbon_music.wav-554f3c48c97b8967dde5fd715bfd8e71.sample")

    def test_allowlisted_missing_target_is_recorded_only_for_exact_orphan_identity(self):
        rel = mod.ORPHAN_IMPORT_ALLOWLIST[0]["path"]
        sidecar = self.project / pathlib.Path(*rel.split("/"))
        sidecar.parent.mkdir(parents=True, exist_ok=True)
        source_uri = "res://artifacts/prototypes/c11c_art_direction_review/01_Geometric_Waves/GeometricWaves_v1_seed_1824333595_parametric_ribbon_music.wav"
        target_uri = mod.ORPHAN_IMPORT_ALLOWLIST[0]["missing_target_uri"]
        raw = (
            '[remap]\nimporter="wav"\ntype="AudioStreamWAV"\nuid="uid://hcg12k8stif3"\n'
            f'path="{target_uri}"\n[deps]\nsource_file="{source_uri}"\n'
            f'dest_files=["{target_uri}"]\n'
        ).encode("utf-8")
        sidecar.write_bytes(raw)
        synthetic = dict(mod.ORPHAN_IMPORT_ALLOWLIST[0])
        synthetic["sidecar_sha256"] = mod._sha(raw)
        with patch.object(mod, "ORPHAN_IMPORT_ALLOWLIST", (synthetic,)):
            result = mod._parse_import_destinations(self.project, ".godot")
        self.assertEqual(result["allowlisted_orphan_import_target_count"], 1)
        self.assertEqual(result["ignored_missing_imported_targets"], [target_uri])
        self.assertEqual(result["missing_imported_targets"], [])

    def test_allowlist_does_not_ignore_sidecar_hash_drift(self):
        rel = mod.ORPHAN_IMPORT_ALLOWLIST[0]["path"]
        sidecar = self.project / pathlib.Path(*rel.split("/"))
        sidecar.parent.mkdir(parents=True, exist_ok=True)
        source_uri = mod.ORPHAN_IMPORT_ALLOWLIST[0]["source_uri"]
        target_uri = mod.ORPHAN_IMPORT_ALLOWLIST[0]["missing_target_uri"]
        raw = (
            '[remap]\nimporter="wav"\ntype="AudioStreamWAV"\nuid="uid://hcg12k8stif3"\n'
            f'path="{target_uri}"\n[deps]\nsource_file="{source_uri}"\n'
            f'dest_files=["{target_uri}"]\n# drift\n'
        ).encode("utf-8")
        sidecar.write_bytes(raw)
        with self.assertRaisesRegex(mod.CacheRedirectError, "GODOT_IMPORTED_CACHE_INCOMPLETE"):
            mod._parse_import_destinations(self.project, ".godot")

    def test_allowlist_rejects_uid_referenced_by_live_runtime_resource(self):
        rel = mod.ORPHAN_IMPORT_ALLOWLIST[0]["path"]
        sidecar = self.project / pathlib.Path(*rel.split("/"))
        sidecar.parent.mkdir(parents=True, exist_ok=True)
        source_uri = mod.ORPHAN_IMPORT_ALLOWLIST[0]["source_uri"]
        target_uri = mod.ORPHAN_IMPORT_ALLOWLIST[0]["missing_target_uri"]
        raw = (
            '[remap]\nimporter="wav"\ntype="AudioStreamWAV"\nuid="uid://hcg12k8stif3"\n'
            f'path="{target_uri}"\n[deps]\nsource_file="{source_uri}"\n'
            f'dest_files=["{target_uri}"]\n'
        ).encode("utf-8")
        sidecar.write_bytes(raw)
        scene = self.project / "art" / "active_scene.tscn"
        scene.write_text('[ext_resource type="AudioStreamWAV" uid="uid://hcg12k8stif3" path=""]\n', encoding="utf-8")
        synthetic = dict(mod.ORPHAN_IMPORT_ALLOWLIST[0])
        synthetic["sidecar_sha256"] = mod._sha(raw)
        with patch.object(mod, "ORPHAN_IMPORT_ALLOWLIST", (synthetic,)):
            with self.assertRaisesRegex(mod.CacheRedirectError, "ALLOWLISTED_ORPHAN_UID_REFERENCED"):
                mod._parse_import_destinations(self.project, ".godot")

    def test_missing_source_with_existing_imported_target_is_reported_without_suppression(self):
        source = self.project / "art" / "deleted.wav"
        target = self.project / ".godot" / "imported" / "still_cached.sample"
        target.write_bytes(b"valid-cache-target")
        sidecar = self.project / "art" / "deleted.wav.import"
        sidecar.write_text(
            '[remap]\npath="res://.godot/imported/still_cached.sample"\n'
            '[deps]\nsource_file="res://art/deleted.wav"\n'
            'dest_files=["res://.godot/imported/still_cached.sample"]\n',
            encoding="utf-8",
        )
        result = mod._parse_import_destinations(self.project, ".godot")
        self.assertEqual(result["missing_source_file_count"], 1)
        self.assertEqual(result["allowlisted_orphan_import_target_count"], 0)

    def test_unlisted_missing_source_and_target_remains_blocked(self):
        sidecar = self.project / "art" / "unlisted.wav.import"
        sidecar.write_text(
            '[remap]\npath="res://.godot/imported/unlisted.sample"\n'
            '[deps]\nsource_file="res://art/unlisted.wav"\n'
            'dest_files=["res://.godot/imported/unlisted.sample"]\n',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(mod.CacheRedirectError, "GODOT_IMPORTED_CACHE_INCOMPLETE"):
            mod._parse_import_destinations(self.project, ".godot")

if __name__ == '__main__':
    unittest.main()
