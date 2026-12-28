#ifndef EDITALT_RATTLE_H
#define EDITALT_RATTLE_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/*
 * Preconditions: 1 <= n <= rules_len, removed < n, non-aliasing slices.
 * Compacts rules[0..n] by removing `removed` and adjusts slots[0..slots_len]
 * so surviving named rule indices remain valid. Returns n - 1.
 */
size_t editalt_rattle_remove_named_slot_base(
    uint32_t *rules_ptr, size_t rules_len,
    size_t n,
    size_t *slots_ptr, size_t slots_len,
    size_t removed);

/*
 * Preconditions: text_ptr/pat_ptr non-NULL when respective lengths > 0.
 * Returns 1 iff pat is a literal byte prefix of text, else 0.
 */
uint32_t editalt_rattle_prefix_match_base(
    const uint8_t *text_ptr, size_t text_len,
    const uint8_t *pat_ptr, size_t pat_len);

uint32_t editalt_rattle_prefix_match_opt(
    const uint8_t *text_ptr, size_t text_len,
    const uint8_t *pat_ptr, size_t pat_len);

#ifdef __cplusplus
}
#endif

#endif /* EDITALT_RATTLE_H */
