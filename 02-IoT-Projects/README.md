[Portfolio](../README.md) · [Source](telemetry.py) · [Run log](../13-Technical-Documentation/results.txt)

# HTTP temperature gateway

A synthetic sensor sends JSON to a temporary loopback HTTP server. The gateway enters alarm at 30 °C and clears at 28 °C. Between the thresholds it keeps its last state.



## Run from this folder

```sh
python telemetry.py
```

## Verification

The 29 °C reading holds the alarm. A 999 °C sample returns HTTP 400 without changing state.

## Lab exercise

Try 28.1 °C after entering alarm, then 28.0 °C. The second value clears it. This single-sensor demo stays on localhost. It has no device authentication or cloud deployment.
