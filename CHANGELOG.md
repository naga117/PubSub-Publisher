# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog and this project follows Semantic Versioning.

## [1.0.3] - 2026-06-08

### Added
- Add native Apple Silicon and Intel release builds with architecture verification.
- Show the installed build architecture in Settings and the About dialog.
- Add architecture-specific download buttons to the release website.

### Changed
- Require macOS 13 or newer for current Qt 6 release builds.
- Make local PyInstaller builds explicitly select and validate their target architecture.

## [1.0.2] - 2026-03-01

### Added
- Add web release hub and downloadable release artifacts
- Add automated GitHub releases and changelog workflow
- Add visible app version and native macOS menu actions

### Changed
- Update README for version display and macOS menu bar
- Improve publish performance and fix bundled app startup
- Update README for GitHub and remove personal identifiers
- Merge remote main history
- Initial commit
- Initial commit: PubSub Publisher app

### Fixed
- Fix macOS dock icon consistency and refine splash startup flow

## [1.0.1] - 2026-02-28

### Added
- Visible app version in Settings and Help -> About dialog.
- Native macOS menu bar sections for File, Edit, View, Window, and Help.

### Changed
- Reused Pub/Sub publisher clients to reduce per-message overhead.
- Improved bulk publish throughput by batching in-flight publish futures.
- Debounced project change handling to reduce repeated sync calls and config writes.

### Fixed
- Fixed bundled macOS app startup failure caused by relative import resolution.
