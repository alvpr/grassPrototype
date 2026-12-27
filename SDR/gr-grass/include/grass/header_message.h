/* -*- c++ -*- */
/*
 * Copyright 2026 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_GRASS_HEADER_MESSAGE_H
#define INCLUDED_GRASS_HEADER_MESSAGE_H

#include <gnuradio/sync_block.h>
#include <grass/api.h>

namespace gr {
namespace grass {

class GRASS_API header_message : virtual public gr::sync_block
{
public:
    typedef std::shared_ptr<header_message> sptr;
    static sptr make(int h_bytes, int p_length);
};

} // namespace grass
} // namespace gr

#endif /* INCLUDED_GRASS_HEADER_MESSAGE_H */
