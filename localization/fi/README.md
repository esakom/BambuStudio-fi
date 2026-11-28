# Finnish localization review branch

This branch adds build/review tooling to the exact public Finnish PR revision
`50489ebd3`. It is separate from
`feature/finnish-localization` and is not part of PR #12256.

Application sources and all translation resources are unchanged. Windows and
Ubuntu builds use the upstream build workflows. Ubuntu can reuse the matching
checksum-pinned official dependency archive. Windows builds dependencies with
a Boost.Locale CMake source-group fix confined to the CI workflow. The wrapper also
runs gettext, current-source coverage, placeholders, Finnish plurals, web tests
and a production web build. Reports are uploaded with the test packages.

The Windows VM package includes a checksum-pinned Mesa fallback for QEMU/QXL,
a Finnish review brief, build provenance and a package checksum. The built
executable and translation resources are preserved. Visual acceptance of the
2.9.2 refresh and an independent Finnish review are still pending.

See [REVIEW_BRIEF.md](REVIEW_BRIEF.md) for a focused 20–30 minute check and
feedback template. Review comments belong on
[PR #12256](https://github.com/bambulab/BambuStudio/pull/12256).

The CI/review files on this branch can be excluded entirely from the upstream
localization contribution. No public release is created by these workflows.
