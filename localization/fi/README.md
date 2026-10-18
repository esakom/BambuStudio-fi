# Finnish localization review branch

This branch adds build/review tooling to the exact public Finnish PR revision
`3e269a42f15ba877ecdb0b5fb2218c27a3b0a558`. It is separate from
`feature/finnish-localization` and is not part of PR #12256.

Application sources and all translation resources are unchanged. Windows and
Ubuntu builds use the upstream build workflows; dependency archives come from
matching official sources and have pinned SHA-256 checksums. The wrapper also
runs gettext, current-source coverage, placeholders, Finnish plurals, web tests
and a production web build. Reports are uploaded with the test packages.

The Windows VM package includes a checksum-pinned Mesa fallback for QEMU/QXL,
a Finnish review brief, build provenance and a package checksum. The built
executable and translation resources are preserved. Visual acceptance of the
October refresh and an independent Finnish review are still pending.

See [REVIEW_BRIEF.md](REVIEW_BRIEF.md) for a focused 20–30 minute check and
feedback template. Review comments belong on
[PR #12256](https://github.com/bambulab/BambuStudio/pull/12256).

The CI/review files on this branch can be excluded entirely from the upstream
localization contribution. No public release is created by these workflows.
