import pytest
import subprocess
from itertools import product

# TD: Make it using checkcase here as well

expected_names_dict = { "CYCLES" : (),
    "CORE_0": ("INST", "CYCLES", "IPC"),
    "MEMSYS": (("IFETCH", "LOAD", "STORE"),
        ("ACCESS", "AVGDELAY")),
    "DCACHE": ((("READ", "WRITE"),
        ("ACCESS", "MISS", "MISS_PERC")),
        (("DIRTY_EVICTS",),))
}
@pytest.mark.parametrize("mode", "traces", "expected_values", [
    (1, ["bzip2.mtr.gz"], 100000000)
])
def test_cache(mode, traces, expected_values):
    expected_names = ["_".join(prefix, *suffix)
        for prefix, groups in expected_names_dict.items()
        for group in groups
        for suffix in product(*group)
    ]
    expected_stats = dict(zip(expected_names, expected_values))
    # TD: May use command later to += other arguments
    command = "./build/bin/simulator" + "mode" + mode + " ".join("trace/" + trace for trace in traces);
    result = subprocess.run(command, capture_output=True, timeout=1000, text=True);
    for name in expected_names:
        match = re.search(rf"{name}\s*:\s*([\d.]+)", result.stdout, re.IGNORECASE)
        if "." in match.group(1):
            assert float(match.group(1)) == pytest.approx(expected_stats[name], abs=0.001)
        else:
            assert int(match.group(1)) == expected_stats[name]

import pytest
import subprocess
import re


def get_stat(result, name):
    match = re.search(
        rf"(?m)^\s*{re.escape(name)}\s*:\s*([\d.]+)\s*$",
        result.stdout
    )
    assert match is not None, f"Missing statistic: {name}"

    value = match.group(1)
    return float(value) if "." in value else int(value)


@pytest.mark.parametrize("mode, traces, expected_stats", [
    (
        1,
        ["bzip2.mtr.gz"],
        {
            "CYCLES": 100000001,

            "CORE_0_INST": 100000000,
            "CORE_0_CYCLES": 100000000,
            "CORE_0_IPC": 1.000,

            "MEMSYS_IFETCH_ACCESS": 100000000,
            "MEMSYS_LOAD_ACCESS": 39627441,
            "MEMSYS_STORE_ACCESS": 15885877,

            "MEMSYS_IFETCH_AVGDELAY": 0.000,
            "MEMSYS_LOAD_AVGDELAY": 0.000,
            "MEMSYS_STORE_AVGDELAY": 0.000,

            "DCACHE_READ_ACCESS": 39627441,
            "DCACHE_WRITE_ACCESS": 15885877,

            "DCACHE_READ_MISS": 655444,
            "DCACHE_WRITE_MISS": 218653,

            "DCACHE_READ_MISS_PERC": 1.654,
            "DCACHE_WRITE_MISS_PERC": 1.376,

            "DCACHE_DIRTY_EVICTS": 325242,
        }
    ),
])
def test_cache(mode, traces, expected_stats):
    command = [
        "./build/bin/simulator",
        "-mode", str(mode),
        *(f"trace/{trace}" for trace in traces),
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        timeout=1000,
        text=True,
        check=True,
    )

    for name, expected in expected_stats.items():
        actual = get_stat(result, name)

        if isinstance(expected, float):
            assert actual == pytest.approx(expected, abs=0.001), (
                f"{name}: expected {expected}, got {actual}"
            )
        else:
            assert actual == expected, (
                f"{name}: expected {expected}, got {actual}"
            )
'''
# Part A
../src/sim -mode 1 ../traces/bzip2.mtr.gz

# Part B
../src/sim -mode 2 -L2repl 1 -L2sizeKB 1024 ../traces/bzip2.mtr.gz

# Part C - Closed Page
../src/sim -mode 3 -L2repl 1 -dram_policy 1 -L2sizeKB 1024 ../traces/bzip2.mtr.gz

# Part C - Open Page
../src/sim -mode 3 -L2repl 1 -dram_policy 0 -L2sizeKB 1024 ../traces/bzip2.mtr.gz

# Part D
../src/sim -mode 4 -L2repl 1 ../traces/bzip2.mtr.gz ../traces/libq.mtr.gz 

# Part E
../src/sim -mode 5 -L2repl 2 -SWP_core0ways 4 ../traces/bzip2.mtr.gz ../traces/libq.mtr.gz
'''

"""
#GPT tests:
import os
import re
import subprocess
from pathlib import Path

import pytest

SIM_BIN = os.environ.get("SIM_BIN", "./src/sim")
TRACE_DIR = Path(os.environ.get("TRACE_DIR", "./traces"))


# Shared statistics for the bzip2 single-core runs (Parts A/B/C).
BZIP2_BASE = {
    "CORE_0_INST": 100_000_000,
    "MEMSYS_IFETCH_ACCESS": 100_000_000,
    "MEMSYS_LOAD_ACCESS": 39_627_441,
    "MEMSYS_STORE_ACCESS": 15_885_877,
    "DCACHE_READ_ACCESS": 39_627_441,
    "DCACHE_WRITE_ACCESS": 15_885_877,
    "DCACHE_READ_MISS": 655_444,
    "DCACHE_WRITE_MISS": 218_653,
    "DCACHE_READ_MISS_PERC": 1.654,
    "DCACHE_WRITE_MISS_PERC": 1.376,
    "DCACHE_DIRTY_EVICTS": 325_242,
}

# Additional invariant statistics in Parts B/C.
BZIP2_MULTI_LEVEL = {
    **BZIP2_BASE,
    "MEMSYS_IFETCH_AVGDELAY": 1.000,
    "ICACHE_READ_ACCESS": 100_000_000,
    "ICACHE_WRITE_ACCESS": 0,
    "ICACHE_READ_MISS": 222,
    "ICACHE_WRITE_MISS": 0,
    "ICACHE_READ_MISS_PERC": 0.000,
    "ICACHE_WRITE_MISS_PERC": 0.000,
    "ICACHE_DIRTY_EVICTS": 0,
    "L2CACHE_READ_ACCESS": 874_319,
    "L2CACHE_WRITE_ACCESS": 325_242,
    "L2CACHE_READ_MISS": 342_546,
    "L2CACHE_WRITE_MISS": 63_029,
    "L2CACHE_READ_MISS_PERC": 39.179,
    "L2CACHE_WRITE_MISS_PERC": 19.379,
    "L2CACHE_DIRTY_EVICTS": 183_890,
    "DRAM_READ_ACCESS": 342_546,
    "DRAM_WRITE_ACCESS": 183_890,
}

# Shared statistics for the two-core mix1 runs (Parts D/E).
MIX1_BASE = {
    "CORE_0_INST": 100_000_000,
    "CORE_1_INST": 100_000_000,
    "MEMSYS_IFETCH_ACCESS": 200_000_000,
    "MEMSYS_LOAD_ACCESS": 75_980_799,
    "MEMSYS_STORE_ACCESS": 23_386_645,
    "MEMSYS_IFETCH_AVGDELAY": 1.000,
    "ICACHE_0_READ_ACCESS": 100_000_000,
    "ICACHE_0_WRITE_ACCESS": 0,
    "ICACHE_0_READ_MISS": 222,
    "ICACHE_0_WRITE_MISS": 0,
    "ICACHE_0_READ_MISS_PERC": 0.000,
    "ICACHE_0_WRITE_MISS_PERC": 0.000,
    "ICACHE_0_DIRTY_EVICTS": 0,
    "DCACHE_0_READ_ACCESS": 39_627_441,
    "DCACHE_0_WRITE_ACCESS": 15_885_877,
    "DCACHE_0_READ_MISS": 655_444,
    "DCACHE_0_WRITE_MISS": 218_653,
    "DCACHE_0_READ_MISS_PERC": 1.654,
    "DCACHE_0_WRITE_MISS_PERC": 1.376,
    "DCACHE_0_DIRTY_EVICTS": 325_242,
    "ICACHE_1_READ_ACCESS": 100_000_000,
    "ICACHE_1_WRITE_ACCESS": 0,
    "ICACHE_1_READ_MISS": 17,
    "ICACHE_1_WRITE_MISS": 0,
    "ICACHE_1_READ_MISS_PERC": 0.000,
    "ICACHE_1_WRITE_MISS_PERC": 0.000,
    "ICACHE_1_DIRTY_EVICTS": 0,
    "DCACHE_1_READ_ACCESS": 36_353_358,
    "DCACHE_1_WRITE_ACCESS": 7_500_768,
    "DCACHE_1_READ_MISS": 1_186_718,
    "DCACHE_1_WRITE_MISS": 4,
    "DCACHE_1_READ_MISS_PERC": 3.264,
    "DCACHE_1_WRITE_MISS_PERC": 0.000,
    "DCACHE_1_DIRTY_EVICTS": 265_840,
    "L2CACHE_READ_ACCESS": 2_061_058,
    "L2CACHE_WRITE_ACCESS": 591_082,
}


@pytest.mark.parametrize(
    "args, traces, expected",
    [
        pytest.param(
            ["-mode", "1"],
            ["bzip2.mtr.gz"],
            {
                **BZIP2_BASE,
                "CYCLES": 100_000_001,
                "CORE_0_CYCLES": 100_000_000,
                "CORE_0_IPC": 1.000,
                "MEMSYS_IFETCH_AVGDELAY": 0.000,
                "MEMSYS_LOAD_AVGDELAY": 0.000,
                "MEMSYS_STORE_AVGDELAY": 0.000,
            },
            id="A.bzip2.res",
        ),
        pytest.param(
            ["-mode", "2", "-L2repl", "1", "-L2sizeKB", "1024"],
            ["bzip2.mtr.gz"],
            {
                **BZIP2_MULTI_LEVEL,
                "CYCLES": 126_005_161,
                "CORE_0_CYCLES": 126_005_160,
                "CORE_0_IPC": 0.794,
                "MEMSYS_LOAD_AVGDELAY": 1.656,
                "MEMSYS_STORE_AVGDELAY": 2.070,
                "DRAM_READ_DELAY_AVG": 100.000,
                "DRAM_WRITE_DELAY_AVG": 100.000,
            },
            id="B.S1MB.bzip2.res",
        ),
        pytest.param(
            ["-mode", "3", "-L2repl", "1", "-dram_policy", "1", "-L2sizeKB", "1024"],
            ["bzip2.mtr.gz"],
            {
                **BZIP2_MULTI_LEVEL,
                "CYCLES": 126_005_161,
                "CORE_0_CYCLES": 126_005_160,
                "CORE_0_IPC": 0.794,
                "MEMSYS_LOAD_AVGDELAY": 1.656,
                "MEMSYS_STORE_AVGDELAY": 2.070,
                "DRAM_READ_DELAY_AVG": 100.000,
                "DRAM_WRITE_DELAY_AVG": 100.000,
            },
            id="C.S1MB.CP.bzip2.res",
        ),
        pytest.param(
            ["-mode", "3", "-L2repl", "1", "-dram_policy", "0", "-L2sizeKB", "1024"],
            ["bzip2.mtr.gz"],
            {
                **BZIP2_MULTI_LEVEL,
                "CYCLES": 129_657_001,
                "CORE_0_CYCLES": 129_657_000,
                "CORE_0_IPC": 0.771,
                "MEMSYS_LOAD_AVGDELAY": 1.748,
                "MEMSYS_STORE_AVGDELAY": 2.398,
                "DRAM_READ_DELAY_AVG": 125.903,
                "DRAM_WRITE_DELAY_AVG": 144.624,
            },
            id="C.S1MB.OP.bzip2.res",
        ),
        pytest.param(
            ["-mode", "4", "-L2repl", "1"],
            ["bzip2.mtr.gz", "libq.mtr.gz"],
            {
                **MIX1_BASE,
                "CYCLES": 224_767_631,
                "CORE_0_CYCLES": 178_145_155,
                "CORE_0_IPC": 0.561,
                "CORE_1_CYCLES": 224_767_630,
                "CORE_1_IPC": 0.445,
                "MEMSYS_LOAD_AVGDELAY": 3.670,
                "MEMSYS_STORE_AVGDELAY": 2.101,
                "L2CACHE_READ_MISS": 1_914_222,
                "L2CACHE_WRITE_MISS": 199_782,
                "L2CACHE_READ_MISS_PERC": 92.876,
                "L2CACHE_WRITE_MISS_PERC": 33.799,
                "L2CACHE_DIRTY_EVICTS": 496_287,
                "DRAM_READ_ACCESS": 1_914_222,
                "DRAM_WRITE_ACCESS": 496_287,
                "DRAM_READ_DELAY_AVG": 108.690,
                "DRAM_WRITE_DELAY_AVG": 144.772,
            },
            id="D.mix1.res",
        ),
        pytest.param(
            ["-mode", "5", "-L2repl", "2", "-SWP_core0ways", "4"],
            ["bzip2.mtr.gz", "libq.mtr.gz"],
            {
                **MIX1_BASE,
                "CYCLES": 221_520_091,
                "CORE_0_CYCLES": 169_559_015,
                "CORE_0_IPC": 0.590,
                "CORE_1_CYCLES": 221_520_090,
                "CORE_1_IPC": 0.451,
                "MEMSYS_LOAD_AVGDELAY": 3.514,
                "MEMSYS_STORE_AVGDELAY": 2.151,
                "L2CACHE_READ_MISS": 1_841_810,
                "L2CACHE_WRITE_MISS": 98_413,
                "L2CACHE_READ_MISS_PERC": 89.362,
                "L2CACHE_WRITE_MISS_PERC": 16.650,
                "L2CACHE_DIRTY_EVICTS": 505_004,
                "DRAM_READ_ACCESS": 1_841_810,
                "DRAM_WRITE_ACCESS": 505_004,
                "DRAM_READ_DELAY_AVG": 107.169,
                "DRAM_WRITE_DELAY_AVG": 144.840,
            },
            id="E.Q1.mix1.res",
        ),
    ],
)
def test_lab04_reference(args, traces, expected):
    trace_paths = [TRACE_DIR / filename for filename in traces]
    for path in trace_paths:
        assert path.is_file(), f"Missing trace file: {path}"

    command = [SIM_BIN, *args, *(str(path) for path in trace_paths)]
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True,
        timeout=1800,
    )

    # Example output: 'L2CACHE_READ_MISS_PERC :     39.179'
    fields = re.findall(
        r"^\s*([A-Z][A-Z0-9_]*)\s*:\s*([+-]?\d+(?:\.\d+)?)\s*$",
        result.stdout,
        flags=re.MULTILINE,
    )
    actual = {
        name: (float(value) if "." in value else int(value))
        for name, value in fields
    }

    for name, want in expected.items():
        assert name in actual, f"Missing {name} in simulator output:\n{result.stdout}"
        if isinstance(want, float):
            # PDF figures are rounded to 3 decimal places.
            assert actual[name] == pytest.approx(want, abs=0.00051), name
        else:
            assert actual[name] == want, (
                f"{name}: expected {want}, got {actual[name]}"
            )
"""