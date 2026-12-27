#pragma once

#include <gnuradio/digital/ofdm_equalizer_base.h>
#include <gnuradio/gr_complex.h>
#include <gnuradio/tags.h>
#include <grass/api.h>

#include <memory>
#include <vector>

namespace gr {
namespace grass {

class GRASS_API ofdm_equalizer_pass : public gr::digital::ofdm_equalizer_base
{
public:
    typedef std::shared_ptr<ofdm_equalizer_pass> sptr;

    static sptr make(int fft_len);

    explicit ofdm_equalizer_pass(int fft_len);
    ~ofdm_equalizer_pass() override;

    void reset() override;

    void equalize(gr_complex* frame,
                  int n_sym,
                  const std::vector<gr_complex>& initial_taps = std::vector<gr_complex>(),
                  const std::vector<gr::tag_t>& tags = std::vector<gr::tag_t>()) override;

    void get_channel_state(std::vector<gr_complex>& taps) override;

private:
    std::vector<gr_complex> d_channel_state;
};

} // namespace grass
} // namespace gr