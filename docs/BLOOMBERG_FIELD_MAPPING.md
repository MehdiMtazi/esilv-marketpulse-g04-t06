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
## TD10 handoff