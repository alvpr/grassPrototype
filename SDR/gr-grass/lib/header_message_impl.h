/* -*- c++ -*- */
/*
 * Copyright 2026 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_GRASS_HEADER_MESSAGE_IMPL_H
#define INCLUDED_GRASS_HEADER_MESSAGE_IMPL_H

#include <grass/header_message.h>

namespace gr {
namespace grass {

class header_message_impl : public header_message
{
private:
    int d_h_bytes;
    int d_p_length;
    pmt::pmt_t d_port;

public:
    header_message_impl(int h_bytes, int p_length);
    ~header_message_impl() override;

    int work(int noutput_items,
             gr_vector_const_void_star& input_items,
             gr_vector_void_star& output_items) override;
};


} // namespace grass
} // namespace gr

#endif /* INCLUDED_GRASS_HEADER_MESSAGE_IMPL_H */
