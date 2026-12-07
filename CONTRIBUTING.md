# Contributing

Thanks for helping with Nothing OS 5.0 / Phone (2) community development.

## Before submitting changes

- Explain the problem and target subsystem.
- Confirm changes are for Phone (2), codename `pong`.
- Link the upstream source or issue when relevant.
- Include test steps and results; distinguish tested from untested behavior.
- Keep unrelated changes in separate pull requests.

## Source and licensing

- Do not commit proprietary firmware, vendor blobs, leaked files, paid content, or third-party applications unless redistribution is explicitly permitted.
- Preserve copyright notices and upstream attribution.
- Include source URLs and pinned revisions for imported code.
- Do not copy code from projects with incompatible licenses.
- Do not upload user data, device identifiers, private logs, or credentials.

## Build claims

Do not describe a change as a successful ROM build unless a complete build was actually produced. Do not mark an artifact flashable without device testing, integrity checks, prerequisites and recovery instructions.

## CI

The current CI performs lightweight repository validation only. Full Android compilation is intentionally disabled until a suitable free build environment and verified source baseline exist.