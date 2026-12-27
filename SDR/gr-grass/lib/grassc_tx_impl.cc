/* -*- c++ -*- */
/*
 * Copyright 2025 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "grassc_tx_impl.h"
#include <gnuradio/io_signature.h>

namespace gr {
namespace grass {


using input_type = float;

using output_type = float;

grassc_tx::sptr grassc_tx::make(int c16) { return gnuradio::make_block_sptr<grassc_tx_impl>(c16); }


/*
 * The private constructor
 */
grassc_tx_impl::grassc_tx_impl(int c16)
    : gr::block("grassc_tx",
                gr::io_signature::make(1, 1, sizeof(uint8_t)),
                gr::io_signature::make(2, 2, sizeof(gr_complex))),
                d_c16(c16)
{
    // Initialize codebook: [K][T * M]

    if (d_c16 == 16){

        L = 16;

        d_codebook.resize(L, std::vector<gr_complex>(T * M));

        d_codebook[0] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)
        };

        d_codebook[1] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3827f, 0.3827f),
            gr_complex(0.3827f, 0.3827f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[2] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(0.3827f, 0.3827f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, -0.3827f)
        };

        d_codebook[3] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, -0.5946f),
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[4] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(-0.3827f, 0.3827f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, 0.3827f)
        };

        d_codebook[5] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, 0.5946f),
            gr_complex(-0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[6] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(-0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, -0.5946f)
        };

        d_codebook[7] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3827f, -0.3827f),
            gr_complex(-0.3827f, 0.3827f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[8] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(-0.5946f, -0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, -0.5946f)
        };

        d_codebook[9] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, -0.3827f),
            gr_complex(-0.3827f, -0.3827f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[10] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(-0.3827f, -0.3827f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3827f, 0.3827f)
        };

        d_codebook[11] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(-0.5946f, -0.5946f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[12] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(0.3827f, -0.3827f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3827f, -0.3827f)
        };

        d_codebook[13] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, -0.5946f),
            gr_complex(0.5946f, -0.5946f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[14] = {
            gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f),
            gr_complex(0.5946f, -0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, 0.5946f)
        };

        d_codebook[15] = {
            gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f),
            gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, 0.3827f),
            gr_complex(0.3827f, -0.3827f), gr_complex(0.0f, 0.0f)
        };


    } else if (d_c16 == 2) {

        L = 2;

        d_codebook.resize(L, std::vector<gr_complex>(T * M));

        d_codebook[0] = {
            gr_complex(0.7071f, 0.7071f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.7071f, 0.7071f),
            gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f)
        };

        d_codebook[1] = {
            gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f),
            gr_complex(0.7071f, 0.7071f), gr_complex(0.0f, 0.0f),
            gr_complex(0.0f, 0.0f), gr_complex(0.7071f, 0.7071f)
        };
 
    } else {
    throw std::invalid_argument(
        "grassc_tx: invalid constellation size d_c16 = " +
        std::to_string(d_c16) +
        ". Expected 2 or 16."
    );
}
     
}

/*
 * Our virtual destructor.
 */
grassc_tx_impl::~grassc_tx_impl() {}

void grassc_tx_impl::forecast(int noutput_items, gr_vector_int &ninput_items_required)
{
    int symbols_needed = (noutput_items + T - 1) / T;
    ninput_items_required[0] = symbols_needed;
}

int grassc_tx_impl::general_work(int noutput_items,
                                 gr_vector_int& ninput_items,
                                 gr_vector_const_void_star& input_items,
                                 gr_vector_void_star& output_items)
{
    const uint8_t* in = static_cast<const uint8_t*>(input_items[0]);
    gr_complex* out0 = static_cast<gr_complex*>(output_items[0]);
    gr_complex* out1 = static_cast<gr_complex*>(output_items[1]);

    int nin = std::min(ninput_items[0], noutput_items / T);
    int produced = 0;

    for (int i = 0; i < nin; ++i) {
        uint8_t sym = in[i];

        if (sym >= L) {
            GR_LOG_WARN(d_logger,
                        std::string("Symbol index out of bounds: ") +
                        std::to_string(sym));
            continue;
        }

        const auto& codeword = d_codebook[sym];


        for (int t = 0; t < T; ++t) {
            out0[produced * T + t] = codeword[t * M];
            out1[produced * T + t] = codeword[t * M + 1];
        }

        ++produced;
    }

    consume_each(nin);
    return produced * T;
}

} /* namespace grass */
} /* namespace gr */
