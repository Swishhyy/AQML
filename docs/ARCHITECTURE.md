# Architecture

AQML separates orchestration from model training. The Rust workspace contains
shared types and the command-line entry point; Python is reserved for model
training, evaluation and inference. Keep the boundary small and versioned.

## Foundation

- `crates/aqml-core`: shared configuration and domain types.
- `crates/aqml-cli`: command-line entry point.
- `python/aqml_worker`: isolated model worker.
- `scripts/run.py`: portable development commands.
- `tests/`: worker and integration tests.

## Implementation order

1. Provider-neutral historical data ingestion, validation and persistent storage.
2. Causal feature generation and chronological dataset splits.
3. CPU baseline models, immutable forecasts and outcome evaluation.
4. Scheduled retraining and incremental learning with versioned checkpoints.
5. Optional GPU backends; validate availability and resource limits before use.
6. API, scheduler and web dashboard once the core pipeline is reliable.

Keep CPU operation available on every supported installation. GPU and hybrid
modes are configuration vocabulary only until actual backends are implemented.
Use simple benchmarks before adding complexity. No brokerage or execution
functionality is planned for the initial research engine.
