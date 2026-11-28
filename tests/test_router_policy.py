import unittest

import numpy as np

from router.policy import calibrated, net_gain, select
from router.predict import surface, verification


class RoutingTest(unittest.TestCase):
    def test_primary_confidence_and_tie_resolution(self):
        self.assertEqual(select([.1, .8, 1, .8], 2, [0, 0, 1, 0]), [1, 3])
        self.assertEqual(select([.1, .8, 1, .8], 2), [2, 1])

    def test_verifier_prefix_and_abstention(self):
        self.assertEqual(verification(["The AI generated answer is Correct.", "unparsed"]), [1, .5, 0, 0])
        self.assertEqual(verification(["unknown"]), [0, 0, 0, 0])
        self.assertEqual(surface("Which is larger?", [], "noanswer")[-3:],
                         [1, np.log1p(3), 1])

    def test_direction_of_gain(self):
        class Fixed:
            classes_ = np.arange(4)
            def predict_proba(self, x):
                return np.asarray([[.1, .6, .1, .2]])
        self.assertAlmostEqual(net_gain(Fixed(), [[0]], 1)[0], .5)
        np.testing.assert_allclose(calibrated(np.asarray([[.1,.2,.3,.4]]), 2).sum(1), [1])


if __name__ == "__main__":
    unittest.main()
