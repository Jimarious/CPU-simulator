import pytest
import re
import subprocess


@pytest.mark.parametrize(
    "trace_file, pipe_width, forwardings_enable, br_pred_policy, "
    "expected_inst, expected_cycles, expected_ipc, "
    "expected_branches, expected_mispred", [
        ("sml.ptr.gz", 1, 0, 0, 100, 122, 0.820, 15, 0),
        ("sml.ptr.gz", 2, 0, 0, 100,  77, 1.299, 15, 0),
        ("sml.ptr.gz", 2, 1, 0, 100,  57, 1.754, 15, 0),
        ("sml.ptr.gz", 2, 1, 1, 100,  80, 1.250, 15, 7),
        ("sml.ptr.gz", 2, 1, 2, 100,  80, 1.250, 15, 7),
        ("gcc.ptr.gz", 1, 0, 0, 10_000_000, 11_412_411, 0.876, 964_441,       0),
        ("gcc.ptr.gz", 2, 0, 0, 10_000_000,  6_720_461, 1.488, 964_441,       0),
        ("gcc.ptr.gz", 2, 1, 0, 10_000_000,  5_206_917, 1.921, 964_441,       0),
        ("gcc.ptr.gz", 2, 1, 1, 10_000_000,  6_124_593, 1.633, 964_441, 265_253),
        ("gcc.ptr.gz", 2, 1, 2, 10_000_000,  5_251_368, 1.904, 964_441,  12_831),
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
    expected_inst,
    expected_cycles,
    expected_ipc,
    expected_branches,
    expected_mispred
):    
    command = ["./build/bin/simulator", "traces/"+trace_file, "-pipewidth", str(pipe_width), "-bpredpolicy", str(br_pred_policy)]
    if forwardings_enable:
          command += ["-enableexefwd", "-enablememfwd"]
    result = subprocess.run(command, capture_output=True, text=True, timeout=1000)


    assert get_stat(result, "INST") == expected_inst
    assert get_stat(result, "CYCLES") == expected_cycles
    assert get_stat(result, "IPC") == pytest.approx(expected_ipc, abs=0.001)
    assert get_stat(result, "BPRED_BRANCHES") == expected_branches
    assert get_stat(result, "BPRED_MISPRED") == expected_mispred
# TD: Make this test check stats in the presence of two cores and run it first
# TD: or make it not work for 2 idk

def get_stat(result, name):
    match = re.search(
        rf"{name}\s*:\s*([\d.]+)",
        result.stdout
    )
    assert match is not None, f"Missing {name} in simulator output"
    return float(match.group(1))