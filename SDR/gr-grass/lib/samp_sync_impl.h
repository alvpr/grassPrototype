/* -*- c++ -*- */
/*
 * Copyright 2026 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_GRASS_SAMP_SYNC_IMPL_H
#define INCLUDED_GRASS_SAMP_SYNC_IMPL_H

#include <grass/samp_sync.h>

namespace gr {
namespace grass {

class samp_sync_impl : public samp_sync
{
private:
    enum samp_sync_states_t {
        STATE_FIND_TRIGGER = 0,
        STATE_COPY
    };

    enum port_indexes_t {
        PORT_TRIGGER    = 0,
        PORT_INPUTDATA0 = 1,
        PORT_INPUTDATA1 = 2,
        PORT_OUTPUT0    = 0,
        PORT_OUTPUT1    = 1
    };

    const int d_nsamp;
    int d_state;

    bool check_buffers_ready(int output_items_reqd,
                             int noutput_items,
                             int input_items_reqd,
                             gr_vector_int& ninput_items,
                             int n_items_read);

    int find_trigger_signal(int max_rel_offset,
                            const unsigned char* in_trigger);

    void copy_n_samples(const gr_complex* in0,
                        const gr_complex* in1,
                        gr_complex* out0,
                        gr_complex* out1,
                        uint64_t n_items_read_base0,
                        uint64_t n_items_read_base1,
                        int n_samples);

public:
    explicit samp_sync_impl(int nsamp);
    ~samp_sync_impl() override;

    void forecast(int noutput_items, gr_vector_int& ninput_items_required) override;

    int general_work(int noutput_items,
                     gr_vector_int& ninput_items,
                     gr_vector_const_void_star& input_items,
                     gr_vector_void_star& output_items) override;
};




} // namespace mymodule
} // namespace gr



#endif /* INCLUDED_GRASS_SAMP_SYNC_IMPL_H */
