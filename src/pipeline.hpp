#include "instruction.hpp"
#include "gshare.hpp"
#include "cache.hpp"
#include <optional>
#include <boost/iostreams/filtering_stream.hpp>

struct Pipeline_stats {
    /* TD: eg and whatever else   uint64_t instructions;
    uint64_t cycles;
    uint64_t branches;
    uint64_t mispredictions;*/
    int instruction_count;
    int cycle_count;
    int total_br_count;
    int mispred_br_count;
    bool sim_cache;
};


class Pipeline {
public:
    Pipeline (int argc, char *argv[]);
    boost::iostreams::filtering_istream trace_file;
    bool done = false;
    void cycle();
    Pipeline_stats get_stats();

private:
    int PIPE_WIDTH = 1;
    int BR_PRED = 0;
    bool FWD_EXE = false, FWD_MEM = false;
    int min_stalled_lane;
    bool flush = false;
    std::vector<Instruction> instruction_array[5];
    std::optional<Gshare> gshare;
    std::optional<Cache> L1_Dcache;

    int instruction_count = 0;
    int cycle_count = 0;
    int total_br_count = 0;
    int mispred_br_count = 0;

    void IF();
    void ID();
    void MEM();

    void update_stall_for_rs1(int lane_young);
    void update_stall_for_rs2(int lane_young);
    void update_stall_for_cc(int lane_young);
};

int parse_number_arg(char *argv[], int &arg_idx, int argc, int left_bound, int right_bound);
