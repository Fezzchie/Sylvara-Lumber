import unittest

import cv2
import numpy as np

from core.detection import (
    detect_by_otsu_adaptive_area,
    detect_by_otsu_with_area_filter,
)


class OtsuMaskInvertTests(unittest.TestCase):
    def setUp(self):
        self.hsv = np.array(
            [
                [[0, 0, 255], [0, 0, 255]],
                [[0, 255, 255], [0, 255, 255]],
            ],
            dtype=np.uint8,
        )

    def test_fixed_area_inverts_the_otsu_mask(self):
        normal_mask, _ = detect_by_otsu_with_area_filter(
            self.hsv, min_area=0, morph_kernel_size=0
        )
        inverted_mask, _ = detect_by_otsu_with_area_filter(
            self.hsv, min_area=0, morph_kernel_size=0, invert_mask=True
        )

        np.testing.assert_array_equal(inverted_mask, cv2.bitwise_not(normal_mask))

    def test_adaptive_area_passes_through_mask_inversion(self):
        normal_mask, _ = detect_by_otsu_adaptive_area(
            self.hsv, area_percentile=0, morph_kernel_size=0
        )
        inverted_mask, _ = detect_by_otsu_adaptive_area(
            self.hsv, area_percentile=0, morph_kernel_size=0, invert_mask=True
        )

        np.testing.assert_array_equal(inverted_mask, cv2.bitwise_not(normal_mask))


if __name__ == "__main__":
    unittest.main()
