/* -*- c++ -*- */
/*
 * Copyright 2025 gr-grass author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "grassc_rx_golay_impl.h"
#include <gnuradio/io_signature.h>

namespace gr {
namespace grass {


grassc_rx_golay::sptr grassc_rx_golay::make(int golay_len, int info_len, float sync_threshold, bool c16)
{
    return gnuradio::make_block_sptr<grassc_rx_golay_impl>(golay_len, info_len, sync_threshold, c16);
}


/*
 * The private constructor
 */
grassc_rx_golay_impl::grassc_rx_golay_impl(int golay_len, int info_len, float sync_threshold, bool c16)
    : gr::block("grassc_rx_golay",
                gr::io_signature::make(2, 2, sizeof(gr_complex)),
                gr::io_signature::make(1, 1, sizeof(uint8_t))),
      d_golay_len(golay_len),
      d_info_len(info_len),
      d_info_consumed(0),
      d_state(WAIT_FOR_SYNC),
      d_sync_threshold(sync_threshold), // adjust empirically
      d_c16(c16)
{
    // Initialize Golay A + B sequence manually (no normalization needed)
    d_golay_sequence = {
        1, 1, 1, 1, 1, -1, 1, -1, -1, -1, 1, 1, 1, -1, -1, 1,
        1, 1, -1, -1, 1, -1, -1, 1, -1, -1, -1, -1, 1, -1, 1, -1,
       -1, -1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, -1, 1, 1, -1,
        1, 1, -1, -1, 1, -1, -1, 1, -1, -1, -1, -1, 1, -1, 1, -1
    };

    if (d_c16){

        L = 16;   // compile-time

        d_codebook.resize(L * T * M);

        const gr_complex raw_codebook[16][T][M] = {
        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(0.8408f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8408f, 0.0f)}
        },
        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5412f, 0.0f)},
            {gr_complex(0.5412f, 0.0f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(0.5412f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.5412f, 0.0f)}
        },
        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.8408f, 0.0f)},
            {gr_complex(0.8408f, 0.0f), gr_complex(0.0f, 0.0f)}
        },



        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(0.0f, 0.5412f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.5412f)}
        },
        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.8408f)},
            {gr_complex(0.0f, 0.8408f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(0.0f, 0.8408f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, -0.8408f)}
        },
        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, -0.5412f)},
            {gr_complex(0.0f, 0.5412f), gr_complex(0.0f, 0.0f)}
        },



        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(-0.8408f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.8408f, 0.0f)}
        },
        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.5412f, 0.0f)},
            {gr_complex(-0.5412f, 0.0f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(-0.5412f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5412f, 0.0f)}
        },
        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8408f, 0.0f)},
            {gr_complex(-0.8408f, 0.0f), gr_complex(0.0f, 0.0f)}
        },



        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(0.0f, -0.5412f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, -0.5412f)}
        },
        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, -0.8408f)},
            {gr_complex(0.0f, -0.8408f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.5413f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.5413f, 0.0f)},
            {gr_complex(0.0f, -0.8408f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.8408f)}
        },
        {
            {gr_complex(0.8409f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8409f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.0f, 0.5412f)},
            {gr_complex(0.0f, -0.5412f), gr_complex(0.0f, 0.0f)}
        }};

    for (int k = 0; k < L; ++k)
        for (int t = 0; t < T; ++t)
            for (int m = 0; m < M; ++m)
                d_codebook[k * T * M + t * M + m] = raw_codebook[k][t][m];

    }else{
        L = 4;

        d_codebook.resize(L * T * M);

        const gr_complex raw_codebook[4][T][M] = {
        {
            {gr_complex(0.4598f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.4598f, 0.0f)},
            {gr_complex(0.8880f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8880f, 0.0f)}
        },
        {
            {gr_complex(0.8881f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8881f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.4596f, 0.0f)},
            {gr_complex(0.4596f, 0.0f), gr_complex(0.0f, 0.0f)}
        },
        {
            {gr_complex(0.4598f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.4598f, 0.0f)},
            {gr_complex(-0.8880f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(-0.8880f, 0.0f)}
        },
        {
            {gr_complex(0.8881f, 0.0f), gr_complex(0.0f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.8881f, 0.0f)},
            {gr_complex(0.0f, 0.0f), gr_complex(0.4596f, 0.0f)},
            {gr_complex(-0.4596f, 0.0f), gr_complex(0.0f, 0.0f)}
        }};

    for (int k = 0; k < L; ++k)
        for (int t = 0; t < T; ++t)
            for (int m = 0; m < M; ++m)
                d_codebook[k * T * M + t * M + m] = raw_codebook[k][t][m];

    }

}

/*
 * Our virtual destructor.
 */
grassc_rx_golay_impl::~grassc_rx_golay_impl() {}

void grassc_rx_golay_impl::forecast(int noutput_items,
                                    gr_vector_int& ninput_items_required)
{
    ninput_items_required[0] = d_golay_len + d_info_len;
    ninput_items_required[1] = d_golay_len + d_info_len;
}

int grassc_rx_golay_impl::general_work(int noutput_items,
                                       gr_vector_int& ninput_items,
                                       gr_vector_const_void_star& input_items,
                                       gr_vector_void_star& output_items)
{
    const gr_complex *in0 = static_cast<const gr_complex*>(input_items[0]);
    const gr_complex *in1 = static_cast<const gr_complex*>(input_items[1]);
    uint8_t *out = static_cast<uint8_t*>(output_items[0]);

    const int N = std::min(ninput_items[0], ninput_items[1]);

    if (d_state == WAIT_FOR_SYNC) {
    // Loop over possible alignment offsets in the input stream
    for (int i = 0; i <= N - d_golay_len; ++i) {
        gr_complex acc = 0;

        // Compute correlation between received samples at antenna 1 and Golay sequence
        for (int j = 0; j < d_golay_len; ++j) {
            acc += std::conj(d_golay_sequence[j]) * in0[i + j];
        }

        // Check if the correlation magnitude exceeds the detection threshold
        if (std::abs(acc) > d_sync_threshold) {
            // Sync found at index `i`
            d_info_consumed = 0;         // Reset symbol counter
            d_state = DECODING;          // Switch to decoding state

            // Consume up to the end of the Golay sequence
            consume_each(i + d_golay_len);

            return 0; // No output yet, just sync
        }
    }

    // If no sync found, consume input up to where a full Golay sequence might still fit
    consume_each(N - d_golay_len + 1);
    return 0;
    }   

    if (d_state == DECODING) {
        int remaining = d_info_len - d_info_consumed;
        int available_symbols = (N - d_info_consumed) / T;
        int symbols_to_process = std::min({available_symbols, remaining / T, noutput_items});

        for (int i = 0; i < symbols_to_process; ++i) {
            const gr_complex *x0 = &in0[d_info_consumed + i * T];
            const gr_complex *x1 = &in1[d_info_consumed + i * T];

            float best_score = -1e30f;
            int best_idx = 0;

            for (int k = 0; k < L; ++k) {
                gr_complex acc00 = 0, acc01 = 0, acc10 = 0, acc11 = 0;

                for (int t = 0; t < T; ++t) {
                    gr_complex y0 = x0[t];
                    gr_complex y1 = x1[t];
                    gr_complex c0 = codeword(k, t, 0);
                    gr_complex c1 = codeword(k, t, 1);

                    acc00 += std::conj(c0) * y0;
                    acc01 += std::conj(c0) * y1;
                    acc10 += std::conj(c1) * y0;
                    acc11 += std::conj(c1) * y1;
                }

                float score = std::norm(acc00) + std::norm(acc01) +
                              std::norm(acc10) + std::norm(acc11);

                if (score > best_score) {
                    best_score = score;
                    best_idx = k;
                }
            }

            out[i] = static_cast<uint8_t>(best_idx);
        }

        int consumed = symbols_to_process * T;
        d_info_consumed += consumed;

        consume_each(consumed);

        if (d_info_consumed >= d_info_len) {
            d_state = WAIT_FOR_SYNC;
        }

        return symbols_to_process;
    }

    return 0;
}

} /* namespace grass */
} /* namespace gr */
