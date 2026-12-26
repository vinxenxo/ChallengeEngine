# E1B1 preflight pin correction addendum V1.1

The E1B1 V1 package passed all 36 Windows Python tests and PowerShell AST validation. Its read-only preflight reported 11/12 stable pins. Inspection of the exact shipped runner identified one 63-character expected SHA literal: D4.8 R1V policy V2.

Verified expected/current value: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (64 hex characters). V1.1 corrects the runner constant and adds a fail-closed length validation covering all 12 protected-pin literals. The protected file itself is unchanged.

The C11C freeze hash was already a valid 64-character literal in E1B1 V1. H4 receipt remains the independent evidence for both protected paths.

V1.1 does not modify the three runtime successor sources or the binding helper. It adds a regression test. It remains a read-only preflight candidate without an installer.
