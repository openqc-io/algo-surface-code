# Surface Code

> The rotated surface code on a 3x3 grid (distance 3). Uses 9 data qubits and 8 syndrome ancillas with nearest-neighbor connectivity. The dominant QEC code for superconducting hardware.

## At a glance

| | |
|---|---|
| Slug | `surface-code` |
| Qubits | 9 |
| Industries | foundational |
| Techniques | qec |
| Difficulty | advanced |
| Computation model | gate |
| Access | `open` |
| License | Apache-2.0 |

## Circuit

```qasm
OPENQASM 2.0;
include "qelib1.inc";
qreg data[9];
qreg anc[8];
creg syn[8];
creg res[1];
cx data[0], anc[0];
cx data[1], anc[0];
cx data[1], anc[1];
cx data[2], anc[1];
cx data[3], anc[2];
cx data[4], anc[2];
cx data[4], anc[3];
cx data[5], anc[3];
cx data[6], anc[4];
cx data[7], anc[4];
cx data[7], anc[5];
cx data[8], anc[5];
cx data[0], anc[6];
cx data[3], anc[6];
cx data[3], anc[7];
cx data[6], anc[7];
measure anc -> syn;
measure data[0] -> res[0];
```

## How to run

### Python SDK

```python
from openqc import OpenQC

qc = OpenQC(api_key="oqc_...")           # see openqc.io → Settings → API Keys
result = qc.algorithm.run("surface-code", input_data={})
print(result)
```

`input_data` is required (use `{}` if the algorithm takes no parameters).
`run()` polls until the job completes; pass `wait=False` to return the job id immediately.

### HTTP API

```bash
curl -X POST https://openqc.io/v1/jobs/algorithms/surface-code/run \
  -H "Authorization: Bearer $OPENQC_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input_data": {}, "backend": "auto"}'
```

Returns a job id; poll `GET /v1/jobs/{job_id}` until `status=completed`.

### CLI

A dedicated `openqc algorithm run ...` command is on the roadmap (Phase 9). Until then, use the SDK or HTTP examples above.

## References

- https://arxiv.org/abs/quant-ph/9707021

---
Maintained by the OpenQC team. See [CONTRIBUTING.md](https://github.com/openqc-io/algorithms-index/blob/main/CONTRIBUTING.md) for how to propose changes.
