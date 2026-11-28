import unittest

from .detector import PresenceDebouncer, normalized_region


class VisualDecisionTests(unittest.TestCase):
    def test_normalized_region_scales_to_pixel_bounds(self):
        self.assertEqual(
            normalized_region(1280, 720, (0.25, 0.5, 0.75, 1.0)),
            (320, 360, 960, 720),
        )

    def test_invalid_region_is_rejected(self):
        with self.assertRaises(ValueError):
            normalized_region(100, 100, (0.8, 0.2, 0.4, 0.9))

    def test_short_score_spikes_do_not_toggle_presence(self):
        state = PresenceDebouncer(0.8, 0.6, on_frames=2, off_frames=3)
        self.assertIsNone(state.update(0.9))
        self.assertIsNone(state.update(0.7))  # A miss breaks the hit streak.
        self.assertIsNone(state.update(0.9))
        self.assertEqual(state.update(0.85), 'appeared')
        self.assertIsNone(state.update(0.5))
        self.assertIsNone(state.update(0.7))  # Between thresholds: no clearing.
        self.assertIsNone(state.update(0.5))
        self.assertIsNone(state.update(0.5))
        self.assertEqual(state.update(0.5), 'disappeared')

    def test_bad_score_is_rejected(self):
        state = PresenceDebouncer(0.8, 0.6)
        with self.assertRaises(ValueError):
            state.update(float('nan'))


if __name__ == '__main__':
    unittest.main()
