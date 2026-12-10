# ClockWork website

The public pages for the ClockWork app: home, Support, Privacy Policy and Terms of Service. They're served by GitHub Pages from the `main` branch, and the App Store listing links to them.

To change a page, edit `build.py`, run `python3 build.py`, and commit the regenerated HTML.

The Privacy Policy and Terms match the text inside the app (`apps/mobile/src/features/legal/content.ts` in the app repository). When one changes, change the other too.
