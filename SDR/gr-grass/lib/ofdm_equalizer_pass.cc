#include <grass/ofdm_equalizer_pass.h>

#include <algorithm>
#include <stdexcept>

namespace gr {
namespace grass {

ofdm_equalizer_pass::sptr ofdm_equalizer_pass::make(int fft_len)
{
    return std::make_shared<ofdm_equalizer_pass>(fft_len);
}

ofdm_equalizer_pass::ofdm_equalizer_pass(int fft_len)
    : gr::digital::ofdm_equalizer_base(fft_len),
      d_channel_state(fft_len, gr_complex(1.0f, 0.0f))
{
    if (fft_len <= 0) {
        throw std::invalid_argument("ofdm_equalizer_pass: fft_len must be > 0");
    }
}

ofdm_equalizer_pass::~ofdm_equalizer_pass() {}

void ofdm_equalizer_pass::reset()
{
    std::fill(d_channel_state.begin(),
              d_channel_state.end(),
              gr_complex(1.0f, 0.0f));
}

void ofdm_equalizer_pass::equalize(gr_complex* frame,
                                   int n_sym,
                                   const std::vector<gr_complex>& initial_taps,
                                   const std::vector<gr::tag_t>& tags)
{
    (void)frame;
    (void)n_sym;
    (void)tags;

    // Intentionally do nothing to the frame.
    // The frame remains as produced by ofdm_frame_equalizer_vcvc
    // after its own coarse carrier-offset correction.

    // Keep channel-state propagation sane.
    if (!initial_taps.empty()) {
        if ((int)initial_taps.size() == d_fft_len) {
            d_channel_state = initial_taps;
        } else {
            // If the upstream taps size is wrong, fall back to identity.
            std::fill(d_channel_state.begin(),
                      d_channel_state.end(),
                      gr_complex(1.0f, 0.0f));
        }
    }
}

void ofdm_equalizer_pass::get_channel_state(std::vector<gr_complex>& taps)
{
    taps = d_channel_state;
}

} // namespace grass
} // namespace gr