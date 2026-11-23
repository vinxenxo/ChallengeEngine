# Gate V3 execution runner withdrawal — 2026-11-22

The V3 installation remains valid evidence: 16/16 ADD_ONLY, receipt SHA `dd8333e0996ba9715dbbaa67571f1a530ed1bd81aff9725b1b19b2f300a26082`, and focused tests 72/72. Its bootstrap's CRLF predicate was corrected by the accepted TEMP-only hotfix.

However, the installed V3 authorization runner reads raw redirected stdout and applies line-anchored regexes without normalizing CRLF. This is a latent post-consent failure risk. Do not run `RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3.ps1`. Do not delete or overwrite it; preserve its hash in the install receipt. Install and use the ADD_ONLY V3.1 runner instead.

No L4 authorization record was created and no Godot/QImage execution was performed by Gate V3 install/tests. The V3.1 runner does not change the exact authorization scope or tokens.
