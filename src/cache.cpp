// TD: Check that blocksize and associativity is a power of 2
// TD: associativity must not exeed total blocks
#include "cache.hpp"
#include "pipeline.hpp"


Cache::Cache(int argc, char *argv[]) {
    int associativity;
    for (int arg_idx = 1; arg_idx < argc; arg_idx++) {
        if (!strcmp(argv[arg_idx], "-L1Dtotalblocks")) {
            total_blocks = parse_number_arg(argv, arg_idx, argc, 1, UINT32_MAX);
        } else if (!strcmp(argv[arg_idx], "-L1Dassociativity")) {
            associativity = parse_number_arg(argv, arg_idx, argc, 1, 16);
        } else if (!strcmp(argv[arg_idx], "-L1Dblocksize")) {
            block_size = parse_number_arg(argv, arg_idx, argc, 1, 1024);
        } else if (!strcmp(argv[arg_idx], "-L1Devictionpolicy")) {
            eviction_policy = parse_number_arg(argv, arg_idx, argc, 0, 2);
        }
    }
    total_sets = total_blocks/associativity;
}

bool Cache::cache_access(uint32_t address) {
    // TD
    uint32_t block_address = address/block_size;
    for (auto& block : blocks[block_address
        & total_sets - 1]) {
            if (block.tag == block_address/total_sets)
                return 1;
            return 0;
    }
}
