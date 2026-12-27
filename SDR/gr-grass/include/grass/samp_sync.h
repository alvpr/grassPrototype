/* -*- c++ -*- */
/*
 * Copyright 2026 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_GRASS_SAMP_SYNC_H
#define INCLUDED_GRASS_SAMP_SYNC_H

#include <gnuradio/block.h>
#include <grass/api.h>

namespace gr {
namespace grass {

class GRASS_API samp_sync : virtual public gr::block
{
public:
    typedef std::shared_ptr<samp_sync> sptr;

    static sptr make(int nsamp);
};

} // namespace grass
} // namespace gr
#endif /* INCLUDED_GRASS_SAMP_SYNC_H */
