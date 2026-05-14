"""Auto-generated template for surface-code.

Migrated from legacy openqc-algorithms JSON. The QASM is inlined so the
sandbox (no file/network access) can execute it without reading circuit.qasm.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\nqreg data[9];\nqreg anc[8];\ncreg syn[8];\ncreg res[1];\ncx data[0], anc[0];\ncx data[1], anc[0];\ncx data[1], anc[1];\ncx data[2], anc[1];\ncx data[3], anc[2];\ncx data[4], anc[2];\ncx data[4], anc[3];\ncx data[5], anc[3];\ncx data[6], anc[4];\ncx data[7], anc[4];\ncx data[7], anc[5];\ncx data[8], anc[5];\ncx data[0], anc[6];\ncx data[3], anc[6];\ncx data[3], anc[7];\ncx data[6], anc[7];\nmeasure anc -> syn;\nmeasure data[0] -> res[0];"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
