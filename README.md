# Long Tail — Risk Scanning for Long-Tail Tokens (Paper Mode)

**By HACK-BLACKSITE.** Built for the Long Tail hackathon
(Solana ecosystem).

## The problem

Long-tail tokens are where risk hides: thin liquidity, concentrated
holders, and sudden volatility can turn a small position into a total
loss before a person notices. Watching them by hand does not scale,
and acting on them automatically without guardrails is worse.

## What Long Tail does

Long Tail scans long-tail tokens from local sample data, evaluates
risk and liquidity signals, classifies each token as **HEALTHY**,
**WATCH**, or **HIGH_RISK**, and raises alerts for the ones that need
human attention.

- **Paper mode only.** No trading, no keys, no custody.
- **Fail-closed.** Without the owner's own data access configured, it
  refuses before making any external call.
- **Nothing invented.** Risk signals that are not present in the data
  are never fabricated; missing enrichment is reported as missing.
- **Alerts, not actions.** The output is a classification for human
  review.

## Verified results

- 17 automated tests pass.
- A static live demo presents the classification and alerts.

## License

MIT — see `LICENSE`.
