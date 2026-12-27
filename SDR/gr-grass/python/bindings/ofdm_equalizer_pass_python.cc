#include <pybind11/pybind11.h>
#include <grass/ofdm_equalizer_pass.h>
#include <gnuradio/digital/ofdm_equalizer_base.h>
#include <memory>

namespace py = pybind11;

void bind_ofdm_equalizer_pass(py::module& m)
{
    m.def("ofdm_equalizer_pass",
          [](int fft_len) -> gr::digital::ofdm_equalizer_base::sptr {
              return std::static_pointer_cast<gr::digital::ofdm_equalizer_base>(
                  gr::grass::ofdm_equalizer_pass::make(fft_len));
          },
          py::arg("fft_len"));
}








