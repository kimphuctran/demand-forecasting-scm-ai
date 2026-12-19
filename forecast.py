"""Teaching tools for a synthetic, weekly, multi-store forecasting experiment.

Run from the repository root with Python 3.10+. No network or private files.
Week indices refer to Monday labels. An origin is the close of that week.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor

ROOT = Path(__file__).resolve().parent
STORES = ['Lille', 'Paris', 'Lyon', 'Nantes', 'Strasbourg']
COLORS = ['Black', 'Beige']
DATES = pd.date_range('2023-01-02', periods=156, freq='W-MON').strftime('%Y-%m-%d').tolist()
KEY = ['store', 'color']
HORIZONS = (1, 2, 3, 4)
CANDIDATES = ['recent', 'seasonal', 'forest', 'boost']
# Inclusive target windows. fit_end never exceeds the earliest issue week.
BLOCKS = [('validation', 96, 103, 92), ('validation', 104, 112, 100),
          ('calibration', 116, 132, 112), ('test', 136, 155, 112)]


def simulate(seed=2026):
    """Return observed weekly records and a SEPARATE simulator audit table."""
    rng = np.random.default_rng(seed)
    rows, hidden = [], []
    w = np.arange(len(DATES))
    winter = np.cos(2 * np.pi * (w - 2) / 52)
    # Plans for every colour and store are firm four weeks ahead.
    promo = rng.choice([0., .1, .2, .3], size=(2, len(w)), p=[.72, .12, .10, .06])
    promo[:, w % 52 == 46] = .3
    for j, store in enumerate(STORES):
        climate = 12 + [0, 1, 2, 1, -1][j] - 8 * winter
        shock = np.zeros(len(w))
        for t in range(1, len(w)):
            shock[t] = .55 * shock[t-1] + rng.normal(0, 2.3)
        temp = climate + shock
        for c, color in enumerate(COLORS):
            scale = [1., 1.24, 1.10, .87, .96][j] * [1., .79][c]
            # A local change in the final season creates a test of transfer.
            shift = 1 + .23 * ((j == 4) & (w >= 142)) - .13 * ((j == 2) & (w >= 142))
            normal = scale * (61 + .105 * w + 19*winter)
            lift = 1 + 1.55 * promo[c] + .24 * (w % 52 == 49)
            mu = np.maximum(3, (normal - 2.1 * shock) * lift * shift)
            demand = rng.poisson(mu)
            disruption = rng.random(len(w)) < .12
            capacity = np.maximum(5, np.rint(normal * (1.43 - .68 * disruption)
                                             + rng.normal(0, 7, len(w)))).astype(int)
            for t, date in enumerate(DATES):
                sold = min(capacity[t], demand[t])
                rows.append([t, date, store, color, promo[c, t], round(temp[t], 2),
                             round(climate[t], 2), capacity[t], sold, int(sold == capacity[t])])
                hidden.append([t, store, color, demand[t]])
    obs = pd.DataFrame(rows, columns=['week', 'monday', *KEY, 'discount', 'temp',
                                      'normal_temp', 'capacity', 'sales', 'capped'])
    truth = pd.DataFrame(hidden, columns=['week', *KEY, 'demand'])
    return obs, truth


def check_panel(obs):
    """Fail closed on misaligned calendars and impossible censoring flags."""
    required = pd.MultiIndex.from_product([STORES, COLORS, range(156)], names=KEY+['week'])
    if not obs.set_index(KEY+['week']).sort_index().index.equals(required.sort_values()):
        raise ValueError('Expected a unique, complete 10 × 156 weekly panel')
    if obs.isna().any().any() or not obs.monday.eq(obs.week.map(dict(enumerate(DATES)))).all():
        raise ValueError('Check calendar and missing values')
    if not (obs.sales.between(0, obs.capacity) & obs.capped.eq(obs.sales.eq(obs.capacity))).all():
        raise ValueError('Sales and supply limit are inconsistent')


def design(obs, h):
    """Direct forecast for target week u, issued at the close of u-h.

    Labels and audit flags travel beside the feature matrix. Only columns
    explicitly returned in features are allowed into a model.
    """
    if h not in HORIZONS:
        raise ValueError('The promotion plan is known only up to four weeks ahead')
    check_panel(obs)
    z = obs.sort_values(KEY+['week']).reset_index(drop=True).copy()
    g = z.groupby(KEY, sort=False)
    z['target'], z['origin'], z['h'] = z.week, z.week - h, h
    z['last'] = g.sales.shift(h)
    z['previous'] = g.sales.shift(h+1)
    z['fourth'] = g.sales.shift(h+3)
    z['recent'] = g.sales.transform(lambda v: v.shift(h).rolling(4).mean())
    z['seasonal'] = g.sales.shift(52)
    z['limit_at_origin'] = g.capped.shift(h)
    z['weather'] = z.normal_temp + (.55**h) * (g.temp.shift(h) - g.normal_temp.shift(h))
    z['sin52'] = np.sin(2*np.pi*z.week/52)
    z['cos52'] = np.cos(2*np.pi*z.week/52)
    z['holiday'] = (z.week % 52 == 49).astype(int)
    ids = pd.get_dummies(z[KEY], dtype=int)
    z = pd.concat([z, ids], axis=1)
    features = ['last', 'previous', 'fourth', 'recent', 'seasonal', 'limit_at_origin',
                'weather', 'sin52', 'cos52', 'holiday', 'discount', 'target', *ids.columns]
    return z.loc[z.week >= 52].reset_index(drop=True), features


def regressor(kind='boost'):
    if kind == 'forest':
        return RandomForestRegressor(n_estimators=60, min_samples_leaf=4, max_features=.8,
                                     random_state=17, n_jobs=1)
    if kind == 'boost':
        return GradientBoostingRegressor(n_estimators=65, max_depth=2, learning_rate=.08,
                                         min_samples_leaf=5, random_state=17)
    raise ValueError(kind)


def predict_block(z, features, fit_end, first, last):
    """Fit once, advance the origin weekly and update only observed predictors."""
    train = z[z.target <= fit_end]
    future = z[z.target.between(first, last)]
    if train.empty or future.empty or fit_end > future.origin.min():
        raise ValueError('Empty block or a training outcome arrived after issue')
    x, y = train[features], train.sales
    xp = future[features]
    out = future[KEY+['origin', 'target', 'h', 'discount', 'sales', 'capped',
                      'recent', 'seasonal']].copy()
    out['fit_end'] = fit_end
    for model in ['forest', 'boost']:
        out[model] = regressor(model).fit(x, y).predict(xp).clip(min=0)
    # Planned promotion ablation. Same model, training outcomes and forecast rows.
    reduced = [col for col in features if col != 'discount']
    out['no_plan'] = regressor().fit(x[reduced], y).predict(xp[reduced]).clip(min=0)
    # A sensitivity analysis, not an identified demand estimator. The first
    # model sees only uncapped training rows. Do not repair evaluation labels.
    free = train.capped.eq(0)
    proxy_model = regressor().fit(x.loc[free], y.loc[free])
    proxy = np.where(free, y, np.maximum(y, proxy_model.predict(x)))
    out['proxy'] = regressor().fit(x, proxy).predict(xp).clip(min=0)
    # Independently model chain totals for a hierarchy experiment.
    agg = z.groupby('target')[['sales','recent','seasonal','discount','weather',
                               'sin52','cos52','holiday']].mean()
    agg['sales'] = z.groupby('target').sales.sum()
    a, b = agg.loc[:fit_end], agg.loc[first:last]
    total = regressor().fit(a.drop(columns='sales'), a.sales).predict(b.drop(columns='sales'))
    out['chain_direct'] = out.target.map(dict(zip(b.index, total.clip(min=0))))
    return out


def backtest(obs):
    parts = []
    for h in HORIZONS:
        z, features = design(obs, h)
        for split, first, last, fit_end in BLOCKS:
            p = predict_block(z, features, fit_end, first, last)
            p['split'] = split
            parts.append(p)
    return pd.concat(parts, ignore_index=True).sort_values(['origin','h',*KEY]).reset_index(drop=True)


def metrics(y, prediction):
    y, p = np.asarray(y, float), np.asarray(prediction, float)
    if y.shape != p.shape or y.ndim != 1 or not y.size or not np.isfinite([y,p]).all():
        raise ValueError('Expected matched, finite, nonempty vectors')
    e = p - y
    denom = np.abs(y).sum()
    return dict(n=len(e), MAE=abs(e).mean(), RMSE=np.sqrt(np.mean(e**2)),
                WAPE_pct=100 * abs(e).sum()/denom if denom else np.nan, bias=e.mean())


def scores(df, models=CANDIDATES, truth='sales', by=('h',)):
    rows = []
    for key, group in df.groupby(list(by)):
        for name in models:
            rows.append({**dict(zip(by, key)), 'model':name, **metrics(group[truth], group[name])})
    return pd.DataFrame(rows)


def select(validation):
    """One frozen winner per horizon, WAPE first, model name breaks exact ties."""
    if set(validation.split) != {'validation'}:
        raise ValueError('Select models on validation rows only')
    s = scores(validation).sort_values(['h','WAPE_pct','model'])
    return s.drop_duplicates('h').set_index('h').model.to_dict()


def issue(df, winners):
    out = df.copy()
    out['model'] = out.h.map(winners)
    if out.model.isna().any() or not set(out.model).issubset(CANDIDATES):
        raise ValueError('Select a candidate for each horizon')
    out['selected'] = [row[name] for row, name in zip(out.to_dict('records'), out.model)]
    return out


def interval(cal, test, column='boost', coverage=.80):
    """Empirical pooled absolute-error band for a single horizon or sum."""
    if set(cal.split) != {'calibration'} or set(test.split) != {'test'}:
        raise ValueError('Use disjoint calibration and test blocks')
    if cal.target.max() > test.origin.min() or not 0 < coverage < 1:
        raise ValueError('Check timing and coverage')
    if cal.h.nunique() != 1 or set(cal.h) != set(test.h):
        raise ValueError('Calibrate one horizon at a time')
    errors = abs(cal.sales - cal[column]).to_numpy()
    k = int(np.ceil((len(errors)+1)*coverage))
    if k > len(errors):
        raise ValueError('Too few residuals for requested coverage')
    radius = np.sort(errors)[k-1]
    result = test.copy()
    result['lower'] = (test[column]-radius).clip(lower=0)
    result['upper'] = test[column]+radius
    result['covered'] = result.sales.between(result.lower, result.upper)
    result['width'] = result.upper-result.lower
    return result


def bands(df, column='boost', coverage=.80):
    return pd.concat([interval(g[g.split=='calibration'], g[g.split=='test'], column, coverage)
                      for _, g in df.groupby('h')], ignore_index=True)


def sums(df, columns=('boost','seasonal')):
    """Complete four-week paths only, all predictions from the SAME origin."""
    keys = ['split','origin',*KEY]
    if df.duplicated(keys+['h']).any() or not set(df.h).issubset(HORIZONS):
        raise ValueError('Check horizon keys')
    if not (df.origin + df.h).eq(df.target).all():
        raise ValueError('Misaligned path')
    g = df.groupby(keys, sort=True)
    total = g[['sales', *columns]].sum().loc[g.size().eq(4)].reset_index()
    total['h'], total['target'] = 'sum_1_4', total.origin+4
    return total


def reconcile(test, column='boost'):
    """Scale nonnegative leaf forecasts to an independently predicted total."""
    g = test.groupby(['origin','h'])
    if not g.size().eq(10).all() or test.duplicated(['origin','h',*KEY]).any():
        raise ValueError('Expected ten unique leaves per forecast')
    if not g.chain_direct.nunique().eq(1).all():
        raise ValueError('Conflicting totals')
    result = test.copy()
    result['bottom_up'] = g[column].transform('sum')
    share = (test[column] / result.bottom_up.replace(0, np.nan)).fillna(.1)
    result['scaled'] = share * test.chain_direct
    return result


def audit(df, truth):
    """Join simulator-only demand AFTER issuing predictions."""
    return df.merge(truth.rename(columns={'week':'target'}), on=KEY+['target'],
                    validate='many_to_one', how='left')


def replay(df, truth):
    rows = []
    for r in audit(bands(df), truth).itertuples():
        rows.append([r.origin, STORES.index(r.store), COLORS.index(r.color), r.h,
                     r.sales, r.demand, r.capped, r.seasonal, round(r.boost, 2),
                     round(r.lower, 2), round(r.upper, 2), r.discount])
    obj = dict(stores=STORES, colors=COLORS, dates=DATES, rows=rows)
    return 'window.REPLAY=' + json.dumps(obj, separators=(',', ':')) + ';\n'


if __name__ == '__main__':
    obs, oracle = simulate()
    path = ROOT/'data'
    path.mkdir(exist_ok=True)
    obs.to_csv(path/'weekly.csv', index=False)
    raw = backtest(obs)
    (path/'replay.js').write_text(replay(raw, oracle), encoding='utf-8')
    print('Wrote weekly.csv and replay.js. Rows by block and horizon')
    print(pd.crosstab(raw.split, raw.h))
