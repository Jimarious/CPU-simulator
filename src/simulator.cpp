#include "pipeline.hpp"
#include "simulator.hpp"
#include <boost/iostreams/filter/gzip.hpp>
#include <boost/iostreams/device/file.hpp>
#include <filesystem>
#include <iostream>

using namespace std;

int main(int argc, char *argv[]) {
    Simulator simulator(argc, argv);
}

Simulator::Simulator(int argc, char *argv[]) {
    for (int arg_idx = 1; arg_idx < argc; arg_idx++) {
        if (std::filesystem::is_regular_file(argv[arg_idx])) {
            if (num_traces > 1) 
                throw runtime_error("Too many trace files, max number of cores is 2\n");
            boost::iostreams::file_source trace_file_gz(argv[arg_idx], ios::binary);
            if(!trace_file_gz.is_open()) {
                throw runtime_error(string("Problem opening: \"") + argv[arg_idx] + "\"\n");
            }
            cores[num_traces].emplace(argc, argv);
            cores[num_traces]->trace_file.push(boost::iostreams::gzip_decompressor());
            cores[num_traces]->trace_file.push(trace_file_gz);
        }
    }
    if (!num_traces) {
        throw runtime_error("No trace file provided\n");
    }
}

void Simulator::run() {
    int done_cores;
    while (done_cores != num_traces) {
        done_cores = 0;
        for (int core_idx = 0; core_idx < num_traces; core_idx++)
            if (!cores[core_idx]->done)
                cores[core_idx]->cycle();
            else
                done_cores++;
    }
}

void Simulator::print_stats() {
    Pipeline_stats pipeline_stats;
    for (int core_idx = 0; core_idx < num_traces; core_idx++) {
        pipeline_stats = cores[core_idx]->get_stats();
        string core_label = "CORE_" + to_string(core_idx);
        cout << left << setw(22) << core_label + "_INST" << ":"
        << right << setw(22) << pipeline_stats.instruction_count << "\n";
        cout << left << setw(22) << core_label + "_CYCLES" << ":"
        << right << setw(22) << pipeline_stats.cycle_count << "\n";
        cout << left << setw(22) << core_label + "_IPC" << ":"
        << right << setw(22)
        << static_cast<float>(pipeline_stats.instruction_count)/pipeline_stats.cycle_count << "\n";
        if (pipeline_stats.sim_cache) {
            // TD: Update the memsys stats here with +=
            // TD: Thinking about creating a memsys module so that it can keep these stats so that caches do not have to hold memsys stats as well
            
        } else { 
            cout << left << setw(22) << "LAB2_BPRED_BRANCHES" << ":"
            << right << setw(22) << pipeline_stats.total_br_count << "\n";
            cout << left << setw(22) << "LAB2_BPRED_MISPRED" << ":"
            << right << setw(22) << pipeline_stats.mispred_br_count << "\n";
        }
    }
    // TD: Print the global stats here
    if (pipeline_stats.sim_cache) {
        cout << left << setw()   
    }
}