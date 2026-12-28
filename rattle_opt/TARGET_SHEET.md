# Target Sheet — `tjdevries/edit_alternate.vim`

## 1. Repository & Upstream Policy
- **Upstream:** `https://github.com/tjdevries/edit_alternate.vim` (default branch: `master`)
- **Fork:** `https://github.com/offlineartisan/edit_alternate.vim`
- **License:** MIT (`LICENSE` root file, Copyright (c) 2016 TJ DeVries; zero copyleft headers)
- **AI policy / CONTRIBUTING:** None declared
- **Open PRs:** None (`[]`)

## 2. Intended Execution Environments & Build Matrix
| Target | Hot-Path Backend | Runtime / Arch | Verification Method |
|---|---|---|---|
| Neovim / Vim (`autoload/edit_alternate/rule.vim`, `autoload/edit_alternate.vim`) | Vimscript interpreter | Neovim v0.12.6 on x86-64 Linux (AMD Ryzen 9 7900X3D) | Native (`run`, 3 Vader suites) |
| Rattle x86-64 reference | Compiled `libeditalt_rattle.so` (`-O3`, whole-program) | x86-64 Linux via `ctypes` | Native (`run`) |

## 3. Configuration Options
- `edit_alternate#conf#get('defaults', 'oops_order')` (default `['.c', '.cpp', '.h', '.py']`).

## 4. Shipped-Build Impact Truth Table
- `autoload/edit_alternate/rule.vim` (`edit_alternate#rule#clear`) — called when removing named or extension rules.
- `autoload/edit_alternate.vim` (`edit_alternate#oops`, `edit_alternate#choose_oops`) — called by `:EditOops` and tests.

## 5. Exactness Contract
- **Regime A (Exact discrete index & string matching semantics):** Fixes 4 verified defects on branch `fix/rule-clear-and-oops-matching`.

## 6. Role of Rattle
- `editalt_base` and `editalt_opt` (`#![total]`, `proved = True`, 0 axioms, 0 `unproved`) prove named-rule slot compaction preserves all surviving rule index mappings and prove literal byte-prefix matching equivalence.
