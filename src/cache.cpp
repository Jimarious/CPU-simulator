// TD: Check that blocksize and associativity is a power of 2
// TD: associativity must not exeed total blocks
#include "cache.hpp"
#include "pipeline.hpp"


Cache::Cache(int argc, char *argv[]) {
    for (int arg_idx = 1; arg_idx < argc; arg_idx++) {
        if (!strcmp(argv[arg_idx], "-totalblocks")) {
            totalblocks = parse_number_arg(argv, arg_idx, argc, 1, UINT32_MAX);
        } else if (!strcmp(argv[arg_idx], "-associativity")) {
            associativity = parse_number_arg(argv, arg_idx, argc, 1, 16);
        } else if (!strcmp(argv[arg_idx], "-blocksize")) {
            blocksize = parse_number_arg(argv, arg_idx, argc, 1, 1024);
        } else if (!strcmp(argv[arg_idx], "-evictionpolicy")) {
            totalblocks = parse_number_arg(argv, arg_idx, argc, 0, 2);
        }
    }
}

bool Cache::cache_access(uint32_t address) {
    // TD
    for (auto& block : blocks[]) {
        
    }
}