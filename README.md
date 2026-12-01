# Stock Monitor

A personal stock-monitoring system that tracks prices, detects unusual moves,
and sends me alerts with an AI-generated explanation of *why* a stock is moving.

> 🚧 Work in progress — built as a learning and portfolio project.

## Goals
- Price alerts: price target, % change, and trailing alarms
- Detect unusual moves with ML (anomaly detection)
- Explain moves using news + RAG + an LLM, with sources
- Honestly evaluate whether price prediction works (spoiler: mostly not)

## Planned stack
Python · PostgreSQL (Supabase) · GitHub Actions · Telegram · Streamlit

## Roadmap
- [ ] Phase 1 — Price data pipeline + alerts
- [ ] Phase 2 — Anomaly detection + news sentiment
- [ ] Phase 3 — RAG over financial news
- [ ] Phase 4 — LLM explanations on alerts
- [ ] Phase 5 — Prediction model with honest backtest
- [ ] Phase 6 — Dashboard, Docker, write-up

## Disclaimer
For personal learning only. Not financial advice.
