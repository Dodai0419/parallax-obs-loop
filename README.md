<div align="center">

[![CI](https://github.com/Dodai0419/parallax-obs-loop/actions/workflows/ci.yml/badge.svg)](https://github.com/Dodai0419/parallax-obs-loop/actions/workflows/ci.yml)

# parallax-obs-loop

**Turn layered PNG art into an offline animated OBS browser source and a preview loop.**

![Exported output](docs/preview.webp)

Works with **Claude Code** and **Codex**

![MIT](https://img.shields.io/badge/license-MIT-blue) ![prototype](https://img.shields.io/badge/status-prototype-orange)
</div>

## Quick start

Install Pillow with `python -m pip install -r requirements.txt`.

```bash
python app.py --demo --out out
```

```text
3 layers, 240 x 136 OBS browser source -> out
```

Select overlay.html as a local file in an OBS Browser Source. Set its viewport to the printed pixel dimensions.

## The problem

Two or more equal-size PNG layers, ordered from background to foreground. Foreground layers need transparency. The source art and destination use different asset layouts.

## The solution

| Input | Export |
|---|---|
| Two or more equal-size PNG layers, ordered from background to foreground. Foreground layers need transparency. | 3 layers, 240 x 136 OBS browser source -> out |

Pass `--config config.json --layers-dir layers` to read the upstream layers[].file order. This horizontal loop uses PNG art and leaves the original perspective renderer available for authored MP4 scenes.

![Source frames](docs/input.png)

## Use with Claude Code

```text
/plugin marketplace add Dodai0419/parallax-obs-loop
/plugin install parallax-obs-loop@parallax-obs-loop
```

## Use with Codex

Load the local marketplace at `.agents/plugins/marketplace.json` or copy `skills/parallax-obs-loop` into your Codex skills folder.

## Benchmarks

Run `python bench.py` to compare the export kernel against composing each frame separately, including repeated integer offsets. Both paths produce identical bytes on the benchmark input. Timings cover the kernel only. Each row shows the minimum and median of seven warm batches.

Absolute timings vary with the runner. Run the benchmark locally to see the measured minimum and median.

| Comparison | Result |
|---|---|
| Same output as upstream, center RGB pixel in exported preview | 23/23 recorded cases |

The CLI imports a config and composites a partially covered foreground over opaque black. The fixtures span transparent through opaque pixels. Run `python record_upstream.py path/to/render_25d_parallax.py` to regenerate them. The recorder checks the SHA-256 of the original banana3 script and executes its alpha_blend_over function in isolation with NumPy. The 24 local reference cases run separately. OBS playback and the full perspective renderer were not exercised.

## Inspired by

- [maobao-ai/banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax)
- [obsproject/obs-browser](https://github.com/obsproject/obs-browser)
- Related series tool: [sprite-stacking-photo](https://github.com/Dodai0419/sprite-stacking-photo).

## Roadmap

- [ ] Add more destination-host fixtures.

## License

MIT. See NOTICE for source credits.

