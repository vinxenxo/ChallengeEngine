# C11-E E6 L4 Manifest Preparation V1.1 — Test 39 package-root correction

**Incident:** V1's active-checkout unittest run can fail in `test_39_exact_package_inventory_is_declared`. The test computed `ROOT` from the installed test module and attempted to load `PACKAGE_MANIFEST_V1.json` from the active checkout root.

**Root cause:** `PACKAGE_MANIFEST_V1.json` is a package-control file. It is intentionally present in the extracted ZIP beside the installer and is not one of V1's 12 checkout destinations. Installing it into the active checkout would unnecessarily widen the footprint and confuse package metadata with source files.

**Correction:** the test now resolves `PACKAGE_MANIFEST` as `INSTALLER.parent / 'PACKAGE_MANIFEST_V1.json'`, where `INSTALLER` is the exact extracted installer path passed in `C11E_L4_MANIFEST_PREPARATION_INSTALLER_SOURCE`. `ROOT` continues to identify the active checkout for the actual decision, execution-manifest, policy and auditor sources.

**Regression coverage:** tests 39–43 verify the exact package inventory, extracted-installer-root resolution, exact guarded replacement identity, uniqueness and safe relative form of ZIP members, and completeness of the ZIP payload hash inventory. No source or governance pin is relaxed.

**Preservation:** the original V1 ZIP, 12 installed postimages, installer receipt and all L2/L3/L4 predecessor evidence remain unchanged. V1.1 performs one exact-hash guarded replacement of the faulty test module and four documentation/prompt additions.
