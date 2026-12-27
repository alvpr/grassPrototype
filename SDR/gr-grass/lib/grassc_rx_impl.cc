/* -*- c++ -*- */
/*
 * Copyright 2025 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "grassc_rx_impl.h"
#include <gnuradio/io_signature.h>

namespace gr {
namespace grass {


using input_type = float;
using output_type = float;
grassc_rx::sptr grassc_rx::make(int c16) { return gnuradio::make_block_sptr<grassc_rx_impl>(c16); }


/*
 * The private constructor
 */
grassc_rx_impl::grassc_rx_impl(int c16)
    : gr::block("grassc_rx",
                gr::io_signature::make(2, 2, sizeof(gr_complex)),
                gr::io_signature::make(1, 1, sizeof(uint8_t))),
                d_c16(c16)

{

    
    if (d_c16 == 16){

        L = 16;   // compile-time

        d_codebook.resize(L * T * M);

        const gr_complex raw_codebook[16][T][M] = {
        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)}
        },
        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3827f, 0.3827f)},
            {gr_complex(0.3827f, 0.3827f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(0.3827f, 0.3827f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, -0.3827f)}
        },
        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, -0.5946f)},
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)}
        },

        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(-0.3827f, 0.3827f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, 0.3827f)}
        },
        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, 0.5946f)},
            {gr_complex(-0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(-0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, -0.5946f)}
        },
        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3827f, -0.3827f)},
            {gr_complex(-0.3827f, 0.3827f), gr_complex(0.0f, 0.0f)}
        },

        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(-0.5946f, -0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, -0.5946f)}
        },
        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, -0.3827f)},
            {gr_complex(-0.3827f, -0.3827f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(-0.3827f, -0.3827f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3827f, 0.3827f)}
        },
        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(-0.5946f, -0.5946f), gr_complex(0.0f, 0.0f)}
        },

        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(0.3827f, -0.3827f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3827f, -0.3827f)}
        },
        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, -0.5946f)},
            {gr_complex(0.5946f, -0.5946f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.3828f, 0.3828f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.3828f, 0.3828f)},
            {gr_complex(0.5946f, -0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.5946f, 0.5946f)}
        },
        {
            {gr_complex(0.5946f, 0.5946f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5946f, 0.5946f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.3827f, 0.3827f)},
            {gr_complex(0.3827f, -0.3827f), gr_complex(0.0f, 0.0f)}
        }};

    for (int k = 0; k < L; ++k)
        for (int t = 0; t < T; ++t)
            for (int m = 0; m < M; ++m)
                d_codebook[k * T * M + t * M + m] = raw_codebook[k][t][m];

    } else if (d_c16 == 2){

        L = 2;

        d_codebook.resize(L * T * M);

        const gr_complex raw_codebook[2][T][M] = {
        {
            {gr_complex(0.7071f, 0.7071f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.7071f, 0.7071f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.7071f, 0.7071f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.7071f, 0.7071f)}
        }};

    for (int k = 0; k < L; ++k)
        for (int t = 0; t < T; ++t)
            for (int m = 0; m < M; ++m)
                d_codebook[k * T * M + t * M + m] = raw_codebook[k][t][m];

    } else {
    throw std::invalid_argument(
        "grassc_rx: invalid constellation size d_c16 = " +
        std::to_string(d_c16) +
        ". Expected 2 or 16."
    );
}

}

/*
 * Our virtual destructor.
 */
grassc_rx_impl::~grassc_rx_impl() {}

void grassc_rx_impl::forecast(int noutput_items, gr_vector_int& ninput_items_required)
{
    // Each output symbol requires T samples per input stream
    ninput_items_required[0] = noutput_items * T;
    ninput_items_required[1] = noutput_items * T;
}

int grassc_rx_impl::general_work(int noutput_items,
                                 gr_vector_int& ninput_items,
                                 gr_vector_const_void_star& input_items,
                                 gr_vector_void_star& output_items)
{
    const gr_complex *in0 = static_cast<const gr_complex*>(input_items[0]);
    const gr_complex *in1 = static_cast<const gr_complex*>(input_items[1]);
    uint8_t *out = static_cast<uint8_t*>(output_items[0]);

    int available_symbols = std::min(ninput_items[0], ninput_items[1]) / T;
    int symbols_to_process = std::min(available_symbols, noutput_items);

    for (int i = 0; i < symbols_to_process; ++i) {
        const gr_complex *x0 = &in0[i * T];
        const gr_complex *x1 = &in1[i * T];

        float best_score = -1e30f;
        int best_idx = 0;

        for (int k = 0; k < L; ++k) {
            // Accumulate the inner products for C_k^H * Y
            gr_complex acc00(0, 0);  // Ck_row0^H · Y_col0
            gr_complex acc01(0, 0);  // Ck_row0^H · Y_col1
            gr_complex acc10(0, 0);  // Ck_row1^H · Y_col0
            gr_complex acc11(0, 0);  // Ck_row1^H · Y_col1

            for (int t = 0; t < T; ++t) {
                // Y[t,0] = x0[t] (from antenna 1), Y[t,1] = x1[t] (from antenna 2)
                gr_complex y0 = x0[t];
                gr_complex y1 = x1[t];

                // C_k[t,0] and C_k[t,1] from codebook
                gr_complex c0 = codeword(k, t, 0);
                gr_complex c1 = codeword(k, t, 1);

                // Accumulate the entries of C_k^H * Y (complex matrix multiplication)
                acc00 += std::conj(c0) * y0;
                acc01 += std::conj(c0) * y1;
                acc10 += std::conj(c1) * y0;
                acc11 += std::conj(c1) * y1;
            }

            // Compute the Frobenius norm squared of the resulting 2x2 matrix
            float score = std::norm(acc00) + std::norm(acc01) +
                          std::norm(acc10) + std::norm(acc11);

            // Keep the best-matching codeword
            if (score > best_score) {
                best_score = score;
                best_idx = k;
            }
        }




        out[i] = static_cast<uint8_t>(best_idx);
    }

    consume(0, symbols_to_process * T);
    consume(1, symbols_to_process * T);
    return symbols_to_process;
}

} /* namespace grass */
} /* namespace gr */
