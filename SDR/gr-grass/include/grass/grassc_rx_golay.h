/* -*- c++ -*- */
/*
 * Copyright 2025 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_GRASS_GRASSC_RX_GOLAY_H
#define INCLUDED_GRASS_GRASSC_RX_GOLAY_H

#include <gnuradio/block.h>
#include <grass/api.h>

namespace gr {
namespace grass {

/*!
 * \brief <+description of block+>
 * \ingroup grass
 *
 */
class GRASS_API grassc_rx_golay : virtual public gr::block
{
public:
    typedef std::shared_ptr<grassc_rx_golay> sptr;

    /*!
     * \brief Return a shared_ptr to a new instance of grass::grassc_rx_golay.
     *
     * To avoid accidental use of raw pointers, grass::grassc_rx_golay's
     * constructor is in a private implementation
     * class. grass::grassc_rx_golay::make is the public interface for
     * creating new instances.
     */
    static sptr make(int golay_len, int info_len, float sync_threshold, bool c16);
};

} // namespace grass
} // namespace gr

#endif /* INCLUDED_GRASS_GRASSC_RX_GOLAY_H */
