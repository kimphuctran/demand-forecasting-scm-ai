"""Run from the repository root with python -m unittest discover -s tests."""
import json
import unittest

import numpy as np
import pandas as pd

import forecast as f


class ForecastTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.obs, cls.truth = f.simulate()
        cls.raw = f.backtest(cls.obs)
        cls.test = cls.raw[cls.raw.split == 'test']

    def test_calendar_and_censoring(self):
        saved = pd.read_csv(f.ROOT / 'data/weekly.csv')
        pd.testing.assert_frame_equal(saved, self.obs, check_dtype=False)
        self.assertNotIn('demand', saved)
        joined = saved.merge(self.truth, on=['week', *f.KEY], validate='one_to_one')
        np.testing.assert_array_equal(joined.sales, np.minimum(joined.capacity, joined.demand))
        with self.assertRaises(ValueError):
            f.check_panel(saved.iloc[1:])

    def test_future_realizations_cannot_change_issued_features(self):
        origin = 135
        alternate = self.obs.copy()
        future = alternate.week > origin
        # A stockout at every future outlet, and a different weather shock.
        # Keep the published promotion and normal temperature unchanged.
        alternate.loc[future, ['capacity', 'sales', 'capped']] = [5, 5, 1]
        alternate.loc[future, 'temp'] += 10
        for h in range(1, 5):
            with self.subTest(h=h):
                a, cols = f.design(self.obs, h)
                b, other = f.design(alternate, h)
                self.assertEqual(cols, other)
                pd.testing.assert_frame_equal(a.loc[a.origin <= origin, cols],
                                              b.loc[b.origin <= origin, cols])
                self.assertFalse(a.loc[a.origin > origin, cols].equals(b.loc[b.origin > origin, cols]))

    def test_time_boundaries(self):
        self.assertTrue((self.raw.fit_end <= self.raw.origin).all())
        self.assertTrue((self.raw.origin + self.raw.h == self.raw.target).all())
        self.assertFalse(self.raw.duplicated([*f.KEY, 'origin', 'h']).any())
        for split, first, last in [('validation', 96, 112), ('calibration', 116, 132), ('test', 136, 155)]:
            block = self.raw[self.raw.split == split]
            self.assertEqual(set(block.target), set(range(first, last+1)))
            self.assertEqual(len(block), 40 * (last-first+1))
        z, cols = f.design(self.obs, 4)
        with self.assertRaises(ValueError):
            f.predict_block(z, cols, fit_end=133, first=136, last=155)

    def test_metrics_and_sign(self):
        m = f.metrics([10, 0], [9, 3])
        self.assertEqual((m['MAE'], m['WAPE_pct'], m['bias']), (2, 40, 1))
        self.assertAlmostEqual(m['RMSE'], np.sqrt(5))
        self.assertTrue(np.isnan(f.metrics([0], [1])['WAPE_pct']))

    def test_selection_and_freeze(self):
        val = self.raw[self.raw.split == 'validation'].copy()
        # Force an exact tie on h=1, with all other predictions one unit high.
        for model in f.CANDIDATES:
            val[model] = val.sales + 1
        val.loc[val.h == 1, ['boost', 'forest']] -= 1
        val.loc[val.h != 1, 'recent'] -= 1
        winners = f.select(val)
        self.assertEqual(winners, {1:'boost', 2:'recent', 3:'recent', 4:'recent'})
        issued = f.issue(self.test, winners)
        expected = np.where(issued.h == 1, issued.boost, issued.recent)
        np.testing.assert_array_equal(issued.selected, expected)
        with self.assertRaises(ValueError):
            f.select(self.raw)

    def test_four_week_paths(self):
        totals = f.sums(self.test)
        self.assertEqual(len(totals), 170)
        self.assertEqual(set(totals.origin), set(range(135, 152)))
        for r in totals.iloc[::13].itertuples():
            rows = self.test.query('store == @r.store and color == @r.color and origin == @r.origin')
            self.assertEqual(set(rows.h), {1, 2, 3, 4})
            self.assertAlmostEqual(r.boost, rows.boost.sum())
            self.assertEqual(r.sales, rows.sales.sum())
        with self.assertRaises(ValueError):
            f.sums(pd.concat([self.test, self.test.iloc[:1]]))

    def test_interval_rank_and_timing(self):
        # Four errors. At 80% the rank is ceil(5 × .8) = 4, radius 9.
        cal = pd.DataFrame(dict(split='calibration', target=[1, 2, 3, 4], h=1,
                                sales=[1, 9, 2, 3], boost=0))
        test = pd.DataFrame(dict(split='test', origin=[4, 5], h=1, sales=[12, 13], boost=3))
        band = f.interval(cal, test)
        self.assertEqual(band.lower.tolist(), [0, 0])
        self.assertEqual(band.upper.tolist(), [12, 12])
        self.assertEqual(band.covered.tolist(), [True, False])
        with self.assertRaises(ValueError):
            f.interval(cal, test.assign(origin=3))

    def test_reconciled_totals(self):
        for frame in [self.test, self.test.assign(boost=0)]:
            groups = f.reconcile(frame).groupby(['origin', 'h'])
            np.testing.assert_allclose(groups.scaled.sum(), groups.chain_direct.first())
        with self.assertRaises(ValueError):
            f.reconcile(self.test.iloc[1:])

    def test_offline_replay(self):
        js = (f.ROOT / 'data/replay.js').read_text(encoding='utf-8')
        data = json.loads(js.strip().removeprefix('window.REPLAY=').removesuffix(';'))
        self.assertEqual((data['stores'], data['colors'], data['dates']), (f.STORES, f.COLORS, f.DATES))
        cols = ['origin', 'store', 'color', 'h', 'sales', 'demand', 'capped',
                'seasonal', 'boost', 'lower', 'upper', 'discount']
        shown = pd.DataFrame(data['rows'], columns=cols)
        shown.store = shown.store.map(dict(enumerate(f.STORES)))
        shown.color = shown.color.map(dict(enumerate(f.COLORS)))
        self.assertEqual(len(shown), 800)
        self.assertTrue(shown.boost.between(shown.lower, shown.upper).all())
        # ML predictions may vary slightly across scikit-learn versions.
        keys = ['origin', 'store', 'color', 'h']
        fixed = ['sales', 'demand', 'capped', 'seasonal', 'discount']
        expected = f.audit(self.test, self.truth)
        pd.testing.assert_frame_equal(shown.set_index(keys)[fixed].sort_index(),
                                      expected.set_index(keys)[fixed].sort_index(), check_dtype=False)


if __name__ == '__main__':
    unittest.main()
