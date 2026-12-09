# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE — proposed for this session; instructor confirmation pending.

Source: data/sample/bloomberg_reference_sample.json
Expected canonical reference: data/sample/bloomberg_reference_expected.json
Live connectivity: not demonstrated.

The sample contains illustrative teaching values reused from
data/sample/prices.csv. These are not certified Bloomberg historical
observations.

The input fields are teaching wrapper keys, not Bloomberg LIVE field
mnemonics.

The handbook reference labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
was not found in our repository. The mapping will be based on the
provided sample and checked against the expected canonical reference.

## Market instruments

| Role | Canonical ticker | Provider identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

The supplied sample contains 21 observations per series,
from 2026-09-01 to 2026-09-30.

These identifiers and observations come from the teaching sample.
They do not demonstrate live Bloomberg connectivity.

## Field mapping

The source fields below are teaching wrapper keys from the sample,
not Bloomberg LIVE field mnemonics.

| MarketPulse field | Sample source | Normalization |
|---|---|---|
| date | observation_date | Keep as a YYYY-MM-DD string |
| ticker | canonical_ticker of the containing series | Keep AAPL or SP500 |
| open | open_value | Convert to float |
| high | high_value | Convert to float |
| low | low_value | Convert to float |
| close | close_value | Convert to float |
| volume | volume_value | Convert to int |

The provider_identifier identifies the source instrument.
It does not replace the canonical ticker in normalized rows.

The benchmark volume values are zero in this teaching sample.
Preserve these values without treating them as evidence of live
Bloomberg trading volumes.

### Inspection of the AAPL US Equity series

- 21 observations, from 2026-09-01 to 2026-09-30, sorted by
  ascending date, no duplicate date.
- 2026-09-07 is absent (US market holiday); weekends are absent.
- 13 AAPL price values are written as JSON integers
  (for example low_value 248, close_value 250): the float
  conversion is required, not optional.
- volume_value is always an integer.
- First expected canonical row:
  {"date": "2026-09-01", "ticker": "AAPL", "open": 249.2,
  "high": 251.5, "low": 248.0, "close": 250.0, "volume": 38000000}

### Check against the expected reference

Applying the table above to both series of
data/sample/bloomberg_reference_sample.json produces 42 rows
(21 AAPL + 21 SP500) identical to the rows of
data/sample/bloomberg_reference_expected.json.

## TD10 handoff

Target file: src/providers/bloomberg_provider.py
(branch feature/bloomberg-provider).

- Default mode: APPROVED_SAMPLE. LIVE is not implemented and must
  not be presented as working.
- Identifier mapping stays inside src/providers/:
  AAPL -> AAPL US Equity, SP500 -> SPX Index.
- Each series is selected by its provider_identifier, then
  normalized with the field mapping above.
- Output: canonical rows
  {date str "YYYY-MM-DD", ticker "AAPL"/"SP500",
  open/high/low/close float, volume int}, already sorted by date.
- Acceptance test: the provider output must equal the rows of
  data/sample/bloomberg_reference_expected.json.
- src/analytics.py does not change. build_market_snapshot() in
  src/main.py consumes these rows and must display the provider
  mode as "Bloomberg stage - APPROVED_SAMPLE".
