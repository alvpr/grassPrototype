/* -*- c++ -*- */
/*
 * Copyright 2026 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "header_message_impl.h"
#include <gnuradio/io_signature.h>

namespace gr {
namespace grass {

header_message::sptr header_message::make(int h_bytes, int p_length)
{
    return gnuradio::make_block_sptr<header_message_impl>(h_bytes, p_length);
}

header_message_impl::header_message_impl(int h_bytes, int p_length)
    : sync_block("header_message",
                 gr::io_signature::make(1, 1, sizeof(unsigned char)),
                 gr::io_signature::make(0, 0, 0)),
      d_h_bytes(h_bytes),
      d_p_length(p_length),
      d_port(pmt::mp("header_data"))
{
    if (d_h_bytes <= 0) {
        throw std::invalid_argument("header_message: h_bytes must be > 0");
    }

    message_port_register_out(d_port);
    set_output_multiple(d_h_bytes);
}

header_message_impl::~header_message_impl() {}

int header_message_impl::work(int noutput_items,
                              gr_vector_const_void_star& input_items,
                              gr_vector_void_star& output_items)
{
    const unsigned char* in = (const unsigned char*)input_items[0];
    (void)in;
    (void)output_items;

    // Same strategy as packet_headerparser_b:
    // only act when a full header-sized chunk is available.
    if (noutput_items < d_h_bytes) {
        return 0;
    }

    // Ignore the actual byte values, only count d_h_bytes bytes.
    message_port_pub(d_port, pmt::from_long(d_p_length));

    // Consume exactly one header's worth of input bytes.
    return d_h_bytes;
}

} /* namespace grass */
} /* namespace gr */
