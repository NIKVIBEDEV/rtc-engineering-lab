# RTC lifecycle reference

[![Reference tests](https://github.com/NIKVIBEDEV/rtc-engineering-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/NIKVIBEDEV/rtc-engineering-lab/actions/workflows/tests.yml)


A small, dependency-free Python reference model for deterministic call-state transitions. This AI-assisted portfolio example was created separately from RealSaathi; it is not extracted production code.

## Run

```bash
python -m unittest -v
```

The model handles acceptance, rejection, cancellation, timeout and completion. Duplicate or stale events do not reopen terminal calls. Unknown event names are rejected.

## Scope

This is a pure state machine, not a network service. Production implementations must separately handle authorization, concurrent writes, idempotency keys, durable state, timers and SDK synchronization.

[Back to profile](https://github.com/NIKVIBEDEV)

## WebSocket transport reference

Install `python -m pip install -r requirements-dev.txt`. Run `python ws_demo.py` to start the loopback WebSocket service at `ws://127.0.0.1:8765`. A new connection starts in ringing state; send JSON such as `{"event":"accept"}`. The test suite includes a real local socket roundtrip. This demo does not implement production authentication, distributed presence or media transport.

## Quality and releases

[CI and coverage artifacts](https://github.com/NIKVIBEDEV/rtc-engineering-lab/actions/workflows/tests.yml) · [Versioned releases](https://github.com/NIKVIBEDEV/rtc-engineering-lab/releases) · [Changelog](CHANGELOG.md)

The release workflow runs tests before publishing a new VERSION, and never overwrites an existing release.
