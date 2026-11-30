#include "pipeline.hpp"
#include "simulator.hpp"
#include <boost/iostreams/filter/gzip.hpp>
#include <boost/iostreams/device/file.hpp>
#include <filesystem>

using namespace std;

int main(int argc, char *argv[]) {
    Pipeline pipeline(argc, argv);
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
    for (int core_idx = 0; core_idx < num_traces; core_idx++) {
        cores[core_idx]->print_stats();
        cores[core_idx]->print_stats();
    }
    
}