/* -*- c++ -*- */
/*
 * Copyright 2025 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_GRASS_GRASSC_RX_GOLAY_IMPL_H
#define INCLUDED_GRASS_GRASSC_RX_GOLAY_IMPL_H

#include <grass/grassc_rx_golay.h>

namespace gr {
namespace grass {

class grassc_rx_golay_impl : public grassc_rx_golay
{
private:
    enum decoder_state_t { WAIT_FOR_SYNC, DECODING };

    static constexpr int T = 4;
    static constexpr int M = 2;
    int L = 16;

    bool d_c16 = true;

    int d_golay_len;
    int d_info_len;
    int d_info_consumed;
    decoder_state_t d_state;
    float d_sync_threshold;

    std::vector<gr_complex> d_golay_sequence;
    std::vector<gr_complex> d_codebook;

    gr_complex codeword(int k, int t, int m) const {
        return d_codebook[k * T * M + t * M + m];
    }

public:
    grassc_rx_golay_impl(int golay_len, int info_len, float sync_threshold, bool d_c16);
    ~grassc_rx_golay_impl();

    // Where all the action really happens
    void forecast(int noutput_items, gr_vector_int& ninput_items_required);

    int general_work(int noutput_items,
                     gr_vector_int& ninput_items,
                     gr_vector_const_void_star& input_items,
                     gr_vector_void_star& output_items);
};

} // namespace grass
} // namespace gr

#endif /* INCLUDED_GRASS_GRASSC_RX_GOLAY_IMPL_H */
