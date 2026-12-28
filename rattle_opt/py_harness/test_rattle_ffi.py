#!/usr/bin/env python3
"""Direct Python ctypes parity & benchmark harness for edit_alternate.vim."""

import ctypes
import os
import statistics
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SO_PATH = os.path.join(REPO_ROOT, "rattle_opt", "build", "libeditalt_rattle.so")


def load_lib():
    lib = ctypes.CDLL(SO_PATH)
    u32_p = ctypes.POINTER(ctypes.c_uint32)
    u8_p = ctypes.POINTER(ctypes.c_uint8)
    sz_p = ctypes.POINTER(ctypes.c_size_t)

    lib.editalt_rattle_remove_named_slot_base.argtypes = [
        u32_p, ctypes.c_size_t, ctypes.c_size_t, sz_p, ctypes.c_size_t, ctypes.c_size_t
    ]
    lib.editalt_rattle_remove_named_slot_base.restype = ctypes.c_size_t

    for name in ("editalt_rattle_prefix_match_base", "editalt_rattle_prefix_match_opt"):
        fn = getattr(lib, name)
        fn.argtypes = [u8_p, ctypes.c_size_t, u8_p, ctypes.c_size_t]
        fn.restype = ctypes.c_uint32
    return lib


def check_parity(lib):
    rules = (ctypes.c_uint32 * 4)(10, 20, 30, 40)
    slots = (ctypes.c_size_t * 4)(0, 1, 2, 3)
    new_n = lib.editalt_rattle_remove_named_slot_base(rules, 4, 4, slots, 4, 1)
    assert new_n == 3
    assert list(rules)[:3] == [10, 30, 40]
    assert list(slots) == [0, 3, 1, 2]

    for text, pat in [
        (b"file.c", b"file."),
        (b"fileX", b"file."),
        (b"/tmp/dir/file.h", b"/tmp/dir/file."),
        (b"short", b"longer_prefix."),
        (b"a+b[0].c", b"a+b[0]."),
    ]:
        t = (ctypes.c_uint8 * len(text))(*text)
        p = (ctypes.c_uint8 * len(pat))(*pat)
        rb = lib.editalt_rattle_prefix_match_base(t, len(text), p, len(pat))
        ro = lib.editalt_rattle_prefix_match_opt(t, len(text), p, len(pat))
        exp = 1 if text.startswith(pat) else 0
        assert rb == ro == exp, f"{text} vs {pat}: {rb}, {ro}, {exp}"

    print("FFI_PARITY: PASS (remove_named_slot & prefix_match base == opt == Python)")


def bench_ffi(lib, rounds=25):
    text = b"/home/user/project/src/other_module_implementation.cpp"
    pat = b"/home/user/project/src/target_module_implementation."
    t = (ctypes.c_uint8 * len(text))(*text)
    p = (ctypes.c_uint8 * len(pat))(*pat)
    for _ in range(50):
        lib.editalt_rattle_prefix_match_base(t, len(text), p, len(pat))
        lib.editalt_rattle_prefix_match_opt(t, len(text), p, len(pat))
    iters = 10000
    tb, to = [], []
    for _ in range(rounds):
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            lib.editalt_rattle_prefix_match_base(t, len(text), p, len(pat))
        tb.append((time.perf_counter_ns() - t0) / iters)
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            lib.editalt_rattle_prefix_match_opt(t, len(text), p, len(pat))
        to.append((time.perf_counter_ns() - t0) / iters)
    mb, mo = statistics.median(tb), statistics.median(to)
    print(f"RATTLE_FFI prefix_match (54B path mismatch): base={mb:.1f} ns, opt={mo:.1f} ns, speedup={mb/mo:.2f}x")


if __name__ == "__main__":
    lib = load_lib()
    check_parity(lib)
    bench_ffi(lib)
