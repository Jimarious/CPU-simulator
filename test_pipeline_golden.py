import pytest
import re
import subprocess

expected_names = ["inst", "cycles", "ipc", "branches", "mispred"]

@pytest.mark.parametrize(
    "trace_file, pipe_width, forwardings_enable, br_pred_policy, "
    "expected_values", [
        ("sml.ptr.gz", 1, 0, 0, [100, 122, 0.820, 15, 0]),
        ("sml.ptr.gz", 2, 0, 0, [100,  77, 1.299, 15, 0]),
        ("sml.ptr.gz", 2, 1, 0, [100,  57, 1.754, 15, 0]),
        ("sml.ptr.gz", 2, 1, 1, [100,  80, 1.250, 15, 7]),
        ("sml.ptr.gz", 2, 1, 2, [100,  80, 1.250, 15, 7]),
        ("gcc.ptr.gz", 1, 0, 0, [10_000_000, 11_412_411, 0.876, 964_441,       0]),
        ("gcc.ptr.gz", 2, 0, 0, [10_000_000,  6_720_461, 1.488, 964_441,       0]),
        ("gcc.ptr.gz", 2, 1, 0, [10_000_000,  5_206_917, 1.921, 964_441,       0]),
        ("gcc.ptr.gz", 2, 1, 1, [10_000_000,  6_124_593, 1.633, 964_441, 265_253]),
        ("gcc.ptr.gz", 2, 1, 2, [10_000_000,  5_251_368, 1.904, 964_441,  12_831]),
    ], ids=[
        "sml-A1", "sml-A2", "sml-A3", "sml-B1", "sml-B2",
        "gcc-A1", "gcc-A2", "gcc-A3", "gcc-B1", "gcc-B2"
    ]
)
def test_pipeline(
    trace_file,
    pipe_width,
    forwardings_enable,
    br_pred_policy,
    expected_values
):
    expected_stats = dict(zip(expected_names, expected_values))
    command = ["./build/bin/simulator", "traces/"+trace_file, "-pipewidth", str(pipe_width), "-bpredpolicy", str(br_pred_policy)]
    if forwardings_enable:
          command += ["-enableexefwd", "-enablememfwd"]
    result = subprocess.run(command, capture_output=True, text=True, timeout=1000)
    for name in expected_names:
        match = re.search(rf"{name}\s*:\s*([\d.]+)", result.stdout, re.IGNORECASE)
        if "." in match.group(1):
            assert float(match.group(1)) == pytest.approx(expected_stats[name], abs=0.001)
        else:
            assert int(match.group(1)) == expected_stats[name]