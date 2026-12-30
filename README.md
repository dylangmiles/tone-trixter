# Tone Trixie — build log

The published build log for the Tone Trixie, a guitar pedal that makes a piezo pickup sound like
a studio microphone in real time.

**Live site:** https://tonetrixie.com/ (was dylangmiles.github.io/tone-trixter/, which now redirects)

Jekyll site, served by GitHub Pages via `.github/workflows/pages.yml`. Episodes are a
folder-per-episode collection with co-located assets, not the flat `_posts` convention.

Moved here from `pico-tone-trixter/docs/` on 2026-08-13 so the log can span both hardware
platforms. The old path redirects.

## Related repos

The repo names keep the project's older name, *tone-trixter*, so existing links still work.


| Repo | Holds |
|---|---|
| [`pico-tone-trixter`](https://github.com/dylangmiles/pico-tone-trixter) | RP2350 firmware (V1 prototype, frozen) |
| [`daisy-tone-trixter`](https://github.com/dylangmiles/daisy-tone-trixter) | Daisy Seed3 firmware, PCB, enclosure (current build) |

## Local preview

```
bundle install
bundle exec jekyll serve
```
