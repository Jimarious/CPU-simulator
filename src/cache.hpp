#include <stdint.h>
#include "pipeline.hpp"

struct Cache_Block{
    friend class Pipeline; // TD: I am setting this we will see if I will be able to actually access from PL

    bool valid = false;
    bool dirty = false;
    uint32_t tag;
    uint8_t access_time;
    uint8_t access_frequency; // Will need to use saturation later
};

class Cache {
    public:
        Cache(int argc, char *argv[]);

    private:
        std::vector<std::vector<Cache_Block>> blocks;
        uint32_t totalblocks = 512;
        uint8_t associativity = 8;
        uint16_t blocksize = 64;
        uint8_t evictionpolicy = 0;
        bool cache_access(uint32_t address);
        void cache_install();
        void cache_evict(); // TD: may need to be remade as stated
        
        int stat_read_access;
        int stat_write_access;
        int stat_read_miss;
        int stat_write_miss;
        int stat_dirty_evicts;
};