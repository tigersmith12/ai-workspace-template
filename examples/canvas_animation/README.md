# One-loop canvas animation

**Inspired by:** `MatrixRain` · **Language:** JavaScript (browser + Node tests)

## What this shows

The browser code owns one `requestAnimationFrame` loop, sizes the backing canvas for high-density displays, caps large frame deltas, and returns a cleanup function that cancels the loop and removes the resize listener. A pure particle step is tested separately from browser APIs.

## Try it

From this folder, serve the files locally (ES modules need an HTTP origin):

```bash
python -m http.server 8000
```

Open `http://localhost:8000` in a browser. Run the logic test from the repository root:

```bash
node --test examples/canvas_animation/animation.test.mjs
```

## Reuse when

A browser feature needs a canvas render loop. Keep one owner for the loop, provide cleanup when the component/page is removed, and account for resizing and reduced-motion needs in your actual UI. This demo is illustrative, not a full animation framework.
