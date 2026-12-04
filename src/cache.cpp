// TD: Check that blocksize and associativity is a power of 2
// TD: associativity must not exeed total blocks
#include "cache.hpp"


Cache::Cache(int argc, char *argv[]) {
    // TD: Make it so that cache handles the argyments
    for (int arg_idx = 1; arg_idx < argc; arg_idx++) {
     else if (!strcmp(argv[arg_idx], "-totalblocks")) {
            L1_cache->totalblocks = parse_number_arg(argv, arg_idx, argc, 1, UINT32_MAX);
            enable_L1_cache = true;
        } else if (!strcmp(argv[arg_idx], "-associativity")) {
            L1_cache->associativity = parse_number_arg(argv, arg_idx, argc, 1, 16);
            enable_L1_cache = true;
        } else if (!strcmp(argv[arg_idx], "-blocksize")) {
            L1_cache->blocksize = parse_number_arg(argv, arg_idx, argc, 1, 1024);
            enable_L1_cache = true;
        } else if (!strcmp(argv[arg_idx], "-evictionpolicy")) {
            L1_cache->totalblocks = parse_number_arg(argv, arg_idx, argc, 0, 2);
            enable_L1_cache = true;
        }
    }
}

bool Cache::cache_access(uint32_t address) {
    // TD
}