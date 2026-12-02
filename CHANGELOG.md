# Changelog

All notable changes to **LiveParameters** are documented in this file.

## [1.2.3] - 2026-09-08

### Fixed
- **Multi-monitor palette fix:** palette geometry is now remapped onto the display Fusion is actually running on when the saved position belongs to a different monitor, so floating palettes stay visible instead of disappearing until Fusion is dragged.

### Added
- Added a standalone `PaletteDisplayCheck.py` diagnostic script for troubleshooting saved palette positions.

## [1.2.2] - 2026-08-25

### Fixed
- Fixed the Edit (✎) button silently failing to open for a parameter whose comment contained a straight apostrophe (e.g. "what's") or a line break by properly encoding comments before they reach the edit dialog.
- Fixed related escaping edge cases for an unescaped `"` in a text parameter's expression or in an imported theme's ID.

## [1.2.1] - 2026-08-08

### Fixed
- Accessibility pass: ensured Themes tab Font Family and Base Font Size settings reach buttons, inputs, and dropdown controls.

## [1.2.0] - 2026-08-08

### Added
- Fleet UI standardization with Themes tab, theme import/export, and WCAG accessibility tokens.

## [1.1.0] - 2026-01-19

### Changed
- Manifest and packaging updates.

## [1.0.0] - 2026-01-19

### Added
- Initial release of **LiveParameters**, a persistent, modeless palette for managing Fusion User Parameters in real time.
