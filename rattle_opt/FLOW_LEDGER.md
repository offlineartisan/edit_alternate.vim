# Flow Ledger — `tjdevries/edit_alternate.vim`

## License & Policy Gate
- Root license: MIT; target files (`autoload/edit_alternate/rule.vim`, `autoload/edit_alternate.vim`): MIT, zero copyleft headers.
- AI policy: none declared; open PRs touching target files: none.

## Proved Rattle Crates (x86-64 Linux)
- `//base:editalt_base` (`editalt_base_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//opt:editalt_opt` (`editalt_opt_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//:editalt_bridge` + `//:libeditalt_rattle.so`: built (`-O3`, whole-program), 3 exported C ABI symbols.
- Planted-bug check on Rattle `editalt_base`: changing `slots[j] = s - 1;` to `slots[j] = s;` rejected by proof checker (`remove_named_slot_base-loop-j-preserved`); restored to GREEN.

## Direct Python `ctypes` FFI Parity & Timing
- `FFI_PARITY`: PASS (`remove_named_slot & prefix_match base == opt == Python`).
- `prefix_match` (54B path mismatch): `rattle-base` 630.6 ns vs `rattle-opt` 616.6 ns (`1.02x`).

## Correctness Fix Branch (`fix/rule-clear-and-oops-matching`)
- Recorded RED on unmodified `upstream/master`:
  - Clearing named rule `r1` then `edit_alternate#rule#get('c', 'r2')`: `Vim(return):E684: List index out of range: 1`.
  - Clearing extension `'c'` then `edit_alternate#rule#get('c', 'r2')`: `Vim(return):E716: Key not present in Dictionary: "c"`.
  - `edit_alternate#oops('file.', ['fileX', 'file.c'])`: returned `['fileX', 'file.c']` (unescaped `.`).
  - `edit_alternate#choose_oops(['file.h', 'file.c'], ['.h', '.c'])`: ignored `a:file_options` and failed without `conf.vim`.
- Fixed and verified GREEN (14/14 Vader cases, 38/38 assertions across `oops.vader`, `rule.vader`, `util.vader`).

## Pinned CPU-0 Timing (AMD Ryzen 9 7900X3D, Neovim v0.12.6, 25 interleaved rounds after 10 warm-up calls)
| Workload | Upstream | Fix Branch | Speedup |
|---|---:|---:|---:|
| `edit_alternate#oops` (202-entry directory) | 518.36 us | 245.93 us | 2.11x |
