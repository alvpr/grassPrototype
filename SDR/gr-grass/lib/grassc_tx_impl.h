/* -*- c++ -*- */
/*
 * Copyright 2025 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_GRASS_GRASSC_TX_IMPL_H
#define INCLUDED_GRASS_GRASSC_TX_IMPL_H

#include <grass/grassc_tx.h>

namespace gr {
namespace grass {

class grassc_tx_impl : public grassc_tx
{
private:
    static constexpr int T = 4;
    static constexpr int M = 2;

    int L = 16;
    int d_c16 = 2;

    std::vector<std::vector<gr_complex>> d_codebook; // [K][T*M]

public:
    grassc_tx_impl(int c16);
    ~grassc_tx_impl();

    // Where all the action really happens
    void forecast(int noutput_items, gr_vector_int& ninput_items_required);

    int general_work(int noutput_items,
                     gr_vector_int& ninput_items,
                     gr_vector_const_void_star& input_items,
                     gr_vector_void_star& output_items);
};

} // namespace grass
} // namespace gr

#endif /* INCLUDED_GRASS_GRASSC_TX_IMPL_H */
