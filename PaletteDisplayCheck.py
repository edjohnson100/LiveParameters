# PaletteDisplayCheck.py
#
# Standalone helper for diagnosing why a saved floating palette position may be
# invisible on a multi-monitor setup.
#
# Usage:
#   python PaletteDisplayCheck.py
#
# It reads the repo's persisted palette geometry from config.json and reports
# which display Fusion's own window occupies versus where the saved palette
# position would land.

import json
import os

import display_utils


def main():
    root = os.path.dirname(os.path.realpath(__file__))
    config_path = os.path.join(root, 'config.json')

    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except Exception as exc:
        print(f'Could not load {config_path}: {exc}')
        return 1

    geometry = config.get('palette_geometry', {})
    if not geometry:
        print('No palette_geometry found in config.json.')
        return 1

    width = geometry.get('width', 360)
    height = geometry.get('height', 400)
    left = geometry.get('left')
    top = geometry.get('top')

    if left is None or top is None:
        print('Saved palette_geometry is missing left/top values.')
        return 1

    app_rect = display_utils.get_app_window_rect()
    displays = display_utils.get_displays()
    resolved_left, resolved_top, report = display_utils.resolve_palette_position(
        left, top, width, height, app_rect=app_rect, displays=displays
    )

    print(display_utils.describe(geometry, app_rect))
    print()
    print('Resolved geometry: left={} top={}'.format(resolved_left, resolved_top))
    print('Report status: {}'.format(report.get('status')))
    if report.get('reason'):
        print('Reason: {}'.format(report.get('reason')))

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
