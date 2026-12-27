/* -*- c++ -*- */
/*
 * Copyright 2026 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "samp_sync_impl.h"
#include <gnuradio/io_signature.h>

#include <algorithm>
#include <cstring>
#include <stdexcept>

namespace gr {
namespace grass {


samp_sync::sptr samp_sync::make(int nsamp)
{
    return gnuradio::make_block_sptr<samp_sync_impl>(nsamp);
}

samp_sync_impl::samp_sync_impl(int nsamp)
    : gr::block("samp_sync",
                gr::io_signature::make3(
                    3, 3,
                    sizeof(unsigned char),   // input 0: trigger
                    sizeof(gr_complex),      // input 1: complex samples 0
                    sizeof(gr_complex)),     // input 2: complex samples 1
                gr::io_signature::make2(
                    2, 2,
                    sizeof(gr_complex),      // output 0
                    sizeof(gr_complex))),    // output 1
      d_nsamp(nsamp),
      d_state(STATE_FIND_TRIGGER)
{
    if (d_nsamp < 1) {
        throw std::invalid_argument("samp_sync: nsamp must be >= 1");
    }

    set_tag_propagation_policy(TPP_DONT);
}

samp_sync_impl::~samp_sync_impl() {}

void samp_sync_impl::forecast(int noutput_items,
                              gr_vector_int& ninput_items_required)
{
    int n_items_reqd = 0;

    if (d_state == STATE_COPY) {
        n_items_reqd = d_nsamp;
    } else {
        n_items_reqd = noutput_items;
    }

    for (unsigned i = 0; i < ninput_items_required.size(); i++) {
        ninput_items_required[i] = n_items_reqd;
    }
}

bool samp_sync_impl::check_buffers_ready(int output_items_reqd,
                                         int noutput_items,
                                         int input_items_reqd,
                                         gr_vector_int& ninput_items,
                                         int n_items_read)
{
    if (noutput_items < output_items_reqd) {
        return false;
    }

    if (input_items_reqd > (ninput_items[PORT_TRIGGER] - n_items_read) ||
        input_items_reqd > (ninput_items[PORT_INPUTDATA0] - n_items_read) ||
        input_items_reqd > (ninput_items[PORT_INPUTDATA1] - n_items_read)) {
        return false;
    }

    return true;
}

int samp_sync_impl::find_trigger_signal(int max_rel_offset,
                                        const unsigned char* in_trigger)
{
    int rel_offset = max_rel_offset;

    for (int i = 0; i < max_rel_offset; i++) {
        if (in_trigger[i]) {
            rel_offset = i;
            break;
        }
    }

    return rel_offset;
}

void samp_sync_impl::copy_n_samples(const gr_complex* in0,
                                    const gr_complex* in1,
                                    gr_complex* out0,
                                    gr_complex* out1,
                                    uint64_t n_items_read_base0,
                                    uint64_t n_items_read_base1,
                                    int n_samples)
{
    std::memcpy((void*)out0, (const void*)in0, n_samples * sizeof(gr_complex));
    std::memcpy((void*)out1, (const void*)in1, n_samples * sizeof(gr_complex));

    {
        std::vector<tag_t> tags0;
        get_tags_in_range(tags0,
                          PORT_INPUTDATA0,
                          n_items_read_base0,
                          n_items_read_base0 + n_samples);

        for (size_t t = 0; t < tags0.size(); t++) {
            const uint64_t new_offset =
                nitems_written(PORT_OUTPUT0) + (tags0[t].offset - n_items_read_base0);

            add_item_tag(PORT_OUTPUT0, new_offset, tags0[t].key, tags0[t].value);
        }
    }

    {
        std::vector<tag_t> tags1;
        get_tags_in_range(tags1,
                          PORT_INPUTDATA1,
                          n_items_read_base1,
                          n_items_read_base1 + n_samples);

        for (size_t t = 0; t < tags1.size(); t++) {
            const uint64_t new_offset =
                nitems_written(PORT_OUTPUT1) + (tags1[t].offset - n_items_read_base1);

            add_item_tag(PORT_OUTPUT1, new_offset, tags1[t].key, tags1[t].value);
        }
    }

    produce(PORT_OUTPUT0, n_samples);
    produce(PORT_OUTPUT1, n_samples);
}

int samp_sync_impl::general_work(int noutput_items,
                                 gr_vector_int& ninput_items,
                                 gr_vector_const_void_star& input_items,
                                 gr_vector_void_star& output_items)
{
    const unsigned char* in_trigger =
        (const unsigned char*)input_items[PORT_TRIGGER];
    const gr_complex* in0 =
        (const gr_complex*)input_items[PORT_INPUTDATA0];
    const gr_complex* in1 =
        (const gr_complex*)input_items[PORT_INPUTDATA1];

    gr_complex* out0 =
        (gr_complex*)output_items[PORT_OUTPUT0];
    gr_complex* out1 =
        (gr_complex*)output_items[PORT_OUTPUT1];

    const int n_input_items =
        std::min(ninput_items[PORT_TRIGGER],
                 std::min(ninput_items[PORT_INPUTDATA0],
                          ninput_items[PORT_INPUTDATA1]));

    const uint64_t n_items_read_base0 = nitems_read(PORT_INPUTDATA0);
    const uint64_t n_items_read_base1 = nitems_read(PORT_INPUTDATA1);
    int n_items_read = 0;

#define CONSUME_ITEMS(items_to_consume) \
    consume_each(items_to_consume);     \
    n_items_read += (items_to_consume); \
    in_trigger += (items_to_consume);   \
    in0 += (items_to_consume);          \
    in1 += (items_to_consume);

    switch (d_state) {
    case STATE_FIND_TRIGGER: {
        const int max_rel_offset = n_input_items - n_items_read;
        const int trigger_offset =
            find_trigger_signal(max_rel_offset, in_trigger);

        if (trigger_offset < max_rel_offset) {
            d_state = STATE_COPY;
        }

        const int items_to_consume = trigger_offset;
        CONSUME_ITEMS(items_to_consume);
        break;
    }

    case STATE_COPY:
        if (check_buffers_ready(d_nsamp,
                                noutput_items,
                                d_nsamp,
                                ninput_items,
                                n_items_read)) {
            copy_n_samples(in0,
                           in1,
                           out0,
                           out1,
                           n_items_read_base0 + n_items_read,
                           n_items_read_base1 + n_items_read,
                           d_nsamp);

            CONSUME_ITEMS(d_nsamp);
            d_state = STATE_FIND_TRIGGER;
        }
        break;

    default:
        throw std::runtime_error("samp_sync: invalid state");
    }

#undef CONSUME_ITEMS

    return WORK_CALLED_PRODUCE;
}

} /* namespace grass */
} /* namespace gr */
