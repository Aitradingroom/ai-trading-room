import os
import random
import tempfile
import unittest

import luck_check as L


def tmp(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False)
    f.write(text)
    f.close()
    return f.name


class T(unittest.TestCase):
    def rd(self, text, col=None):
        p = tmp(text)
        try:
            return L.read_trades(p, col)
        finally:
            os.unlink(p)

    def test_read(self):
        self.assertEqual(self.rd("1\n-2\n3\n"), [1, -2, 3])
        self.assertEqual(self.rd("profit\n1\n-2\n"), [1, -2])
        self.assertEqual(self.rd("date;profit\na;1\nb;-2\n", "Profit"), [1, -2])
        self.assertEqual(self.rd("a,1\nb,-2\n", "1"), [1, -2])
        for bad in ("", "a,b\n1,2\n", "1\nx\n"):
            with self.assertRaises(ValueError):
                self.rd(bad)

    def test_no_edge_is_calibrated(self):
        """With no edge the p-value must fall under 5% about 5% of the time."""
        rnd = random.Random(3)
        k = sum(L.luck_p([rnd.choice((-1, 1.0)) * rnd.uniform(.5, 1.5) for _ in range(120)], 400, i) < .05 for i in range(300))
        self.assertTrue(5 <= k <= 28, k)

    def test_edge_and_tries(self):
        rnd = random.Random(4)
        t = [rnd.gauss(.35, 1) for _ in range(400)]
        r = L.check(t, tries=50, runs=5000)
        self.assertTrue(all(ok for _, ok in r["tests"]))
        r = L.check([rnd.gauss(.12, 1) for _ in range(200)], tries=200, runs=1000)
        self.assertGreater(r["p_all"], r["p_one"])

    def test_cost(self):
        self.assertAlmostEqual(L.check([1, -1] * 10, cost=.5, runs=50)["total"], -10)
        with self.assertRaises(ValueError):
            L.check([1, 2, 3])


if __name__ == "__main__":
    unittest.main()
