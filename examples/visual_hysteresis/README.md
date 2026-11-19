# Stable visual thresholds

**Inspired by:** `fish_on` · **Language:** Python (standard library only)

## What this shows

- A region of interest is stored as fractions of the image size and converted into half-open pixel bounds at runtime, so it scales across resolutions.
- A high threshold turns a detection on only after consecutive hits; a lower clear threshold turns it off only after consecutive misses. The gap between thresholds is hysteresis, which helps noisy scores avoid flickering.

## Run the tests

```bash
python -m unittest examples.visual_hysteresis.test_detector -v
```

## Reuse when

A feature consumes image, sensor, or other noisy confidence scores. Replace the example thresholds and frame counts with measured, documented values. The snippet does not capture screens, load images, or implement a detector; it only demonstrates coordinate normalization and state transitions.
