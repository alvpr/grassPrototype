#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Grass_Rayleigh_L16_Doppler
# GNU Radio version: 3.9.0.0

from distutils.version import StrictVersion

if __name__ == '__main__':
    import ctypes
    import sys
    if sys.platform.startswith('linux'):
        try:
            x11 = ctypes.cdll.LoadLibrary('libX11.so')
            x11.XInitThreads()
        except:
            print("Warning: failed to XInitThreads()")

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio.filter import firdes
import sip
from gnuradio import analog
from gnuradio import blocks
import numpy
from gnuradio import channels
from gnuradio import digital
from gnuradio import fft
from gnuradio.fft import window
from gnuradio import gr
import sys
import signal
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import uhd
import time
from gnuradio.digital.utils import tagged_streams
from gnuradio.qtgui import Range, RangeWidget
from PyQt5 import QtCore
import demonstrator
import grass
import numpy as np



from gnuradio import qtgui

class Grass_Rayleigh_L16_Doppler(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Grass_Rayleigh_L16_Doppler", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Grass_Rayleigh_L16_Doppler")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except:
            pass
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "Grass_Rayleigh_L16_Doppler")

        try:
            if StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
                self.restoreGeometry(self.settings.value("geometry").toByteArray())
            else:
                self.restoreGeometry(self.settings.value("geometry"))
        except:
            pass

        ##################################################
        # Variables
        ##################################################
        self.Lp = Lp = 212
        self.Nbytes = Nbytes = Lp+12
        self.R = R = 1
        self.Nbits = Nbits = Nbytes*8
        self.K = K = 56
        self.Csamp = Csamp = int(Nbits/R)
        self.snr = snr = 15
        self.ptx = ptx = 1
        self.NOFDM = NOFDM = Csamp/K
        self.sigma2 = sigma2 = ptx / (10 ** (snr / 10))
        self.pilot_symbols = pilot_symbols = ((),)
        self.pilot_carriers = pilot_carriers = ((),)
        self.payload_mod = payload_mod = digital.qam_constellation(16,True,digital.mod_codes.GRAY_CODE,True)
        self.packet_length_tag_key = packet_length_tag_key = "packet_len"
        self.occupied_carriers = occupied_carriers = ([-28, -27, -26, -25, -24, -23, -22, -21, -20, -19, -18, -17, -16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28],)
        self.length_tag_key = length_tag_key = "frame_len"
        self.header_mod = header_mod = digital.constellation_bpsk()
        self.fft_len = fft_len = 64
        self.T = T = 4
        self.NOFDMt = NOFDMt = NOFDM+1
        self.Kt = Kt = 64
        self.CP_len = CP_len = 20
        self.sync_word1 = sync_word1 = [0, 0, 0, 0, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, 1.4142135623730951, 0, -1.4142135623730951, 0, 1.4142135623730951, 0, 1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, 1.4142135623730951, 0, 1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, 1.4142135623730951, 0, 1.4142135623730951, 0, -1.4142135623730951, 0, 1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, 1.4142135623730951, 0, -1.4142135623730951, 0, -1.4142135623730951, 0, 1.4142135623730951, 0, 0, 0, 0]
        self.sigma = sigma = np.sqrt(sigma2)
        self.samp_rate = samp_rate = int(5e6)
        self.rolloff = rolloff = 0
        self.payload_equalizer2 = payload_equalizer2 = digital.ofdm_equalizer_static(fft_len, occupied_carriers, pilot_carriers, pilot_symbols)
        self.payload_equalizer = payload_equalizer = digital.ofdm_equalizer_simpledfe(fft_len, payload_mod.base(), occupied_carriers, pilot_carriers, pilot_symbols, 1,enable_soft_output = True)
        self.header_formatter = header_formatter = digital.packet_header_ofdm(occupied_carriers, n_syms=1, len_tag_key=packet_length_tag_key, frame_len_tag_key=length_tag_key, bits_per_header_sym=header_mod.bits_per_symbol(), bits_per_payload_sym=payload_mod.bits_per_symbol(), scramble_header=False)
        self.header_equalizer2 = header_equalizer2 = digital.ofdm_equalizer_static(fft_len, occupied_carriers, pilot_carriers, pilot_symbols)
        self.header_equalizer = header_equalizer = digital.ofdm_equalizer_simpledfe(fft_len, header_mod.base(), occupied_carriers, pilot_carriers, pilot_symbols)
        self.gain_tx = gain_tx = 30
        self.gain_rx = gain_rx = 30
        self.freqtx = freqtx = 3e9
        self.freqrx = freqrx = 3e9
        self.ds = ds = 5
        self.NGrass = NGrass = NOFDM*K/T
        self.Csampt_noCP = Csampt_noCP = NOFDM*(Kt)
        self.Csampt = Csampt = NOFDMt*(Kt+CP_len)

        ##################################################
        # Blocks
        ##################################################
        self.controls = Qt.QTabWidget()
        self.controls_widget_0 = Qt.QWidget()
        self.controls_layout_0 = Qt.QBoxLayout(Qt.QBoxLayout.TopToBottom, self.controls_widget_0)
        self.controls_grid_layout_0 = Qt.QGridLayout()
        self.controls_layout_0.addLayout(self.controls_grid_layout_0)
        self.controls.addTab(self.controls_widget_0, 'Control')
        self.top_grid_layout.addWidget(self.controls, 0, 0, 1, 2)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._gain_tx_range = Range(0, 70, 1, 30, 200)
        self._gain_tx_win = RangeWidget(self._gain_tx_range, self.set_gain_tx, 'gain_tx', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_tx_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._gain_rx_range = Range(0, 70, 1, 30, 200)
        self._gain_rx_win = RangeWidget(self._gain_rx_range, self.set_gain_rx, 'gain_rx', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_rx_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._ds_range = Range(0, 50, 1, 5, 200)
        self._ds_win = RangeWidget(self._ds_range, self.set_ds, 'ds', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._ds_win, 2, 0, 1, 1)
        for r in range(2, 3):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._snr_range = Range(0, 200, 1, 15, 200)
        self._snr_win = RangeWidget(self._snr_range, self.set_snr, 'SNR', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._snr_win, 2, 1, 1, 1)
        for r in range(2, 3):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self.qtgui_time_sink_x_3 = qtgui.time_sink_c(
            1024, #size
            samp_rate, #samp_rate
            "Tx Signal Antenna 1", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_x_3.set_update_time(0.10)
        self.qtgui_time_sink_x_3.set_y_axis(-1, 1)

        self.qtgui_time_sink_x_3.set_y_label('Amplitude', "")

        self.qtgui_time_sink_x_3.enable_tags(True)
        self.qtgui_time_sink_x_3.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_x_3.enable_autoscale(False)
        self.qtgui_time_sink_x_3.enable_grid(True)
        self.qtgui_time_sink_x_3.enable_axis_labels(True)
        self.qtgui_time_sink_x_3.enable_control_panel(False)
        self.qtgui_time_sink_x_3.enable_stem_plot(False)


        labels = ['Signal 1', 'Signal 2', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                if (i % 2 == 0):
                    self.qtgui_time_sink_x_3.set_line_label(i, "Re{{Data {0}}}".format(i/2))
                else:
                    self.qtgui_time_sink_x_3.set_line_label(i, "Im{{Data {0}}}".format(i/2))
            else:
                self.qtgui_time_sink_x_3.set_line_label(i, labels[i])
            self.qtgui_time_sink_x_3.set_line_width(i, widths[i])
            self.qtgui_time_sink_x_3.set_line_color(i, colors[i])
            self.qtgui_time_sink_x_3.set_line_style(i, styles[i])
            self.qtgui_time_sink_x_3.set_line_marker(i, markers[i])
            self.qtgui_time_sink_x_3.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_x_3_win = sip.wrapinstance(self.qtgui_time_sink_x_3.pyqwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_x_3_win, 1, 0, 1, 2)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.uhd_usrp_source_0 = uhd.usrp_source(
            ",".join(("addr0=192.168.10.2", '')),
            uhd.stream_args(
                cpu_format="fc32",
                args='',
                channels=[0,1],
            ),
        )
        self.uhd_usrp_source_0.set_clock_source('external', 0)
        self.uhd_usrp_source_0.set_time_source('external', 0)
        self.uhd_usrp_source_0.set_samp_rate(samp_rate)
        self.uhd_usrp_source_0.set_time_unknown_pps(uhd.time_spec(0))

        self.uhd_usrp_source_0.set_center_freq(freqrx, 0)
        self.uhd_usrp_source_0.set_antenna("RX2", 0)
        self.uhd_usrp_source_0.set_gain(gain_rx, 0)
        self.uhd_usrp_source_0.set_auto_dc_offset(True, 0)
        self.uhd_usrp_source_0.set_auto_iq_balance(True, 0)

        self.uhd_usrp_source_0.set_center_freq(freqrx, 1)
        self.uhd_usrp_source_0.set_antenna("RX2", 1)
        self.uhd_usrp_source_0.set_gain(gain_rx, 1)
        self.uhd_usrp_sink_0 = uhd.usrp_sink(
            ",".join(("addr0=192.168.10.3", '')),
            uhd.stream_args(
                cpu_format="fc32",
                args='peak=0.003906',
                channels=[0,1],
            ),
            "",
        )
        self.uhd_usrp_sink_0.set_clock_source('external', 0)
        self.uhd_usrp_sink_0.set_time_source('external', 0)
        self.uhd_usrp_sink_0.set_samp_rate(samp_rate)
        self.uhd_usrp_sink_0.set_time_unknown_pps(uhd.time_spec(0))

        self.uhd_usrp_sink_0.set_center_freq(freqtx, 0)
        self.uhd_usrp_sink_0.set_antenna("TX/RX", 0)
        self.uhd_usrp_sink_0.set_gain(gain_tx, 0)

        self.uhd_usrp_sink_0.set_center_freq(freqtx, 1)
        self.uhd_usrp_sink_0.set_antenna("TX/RX", 1)
        self.uhd_usrp_sink_0.set_gain(gain_tx, 1)
        self.qtgui_time_sink_x_4 = qtgui.time_sink_f(
            1024*10, #size
            samp_rate, #samp_rate
            "Packet Threshold Rx", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_x_4.set_update_time(0.10)
        self.qtgui_time_sink_x_4.set_y_axis(-1, 1)

        self.qtgui_time_sink_x_4.set_y_label('Amplitude', "")

        self.qtgui_time_sink_x_4.enable_tags(True)
        self.qtgui_time_sink_x_4.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_x_4.enable_autoscale(False)
        self.qtgui_time_sink_x_4.enable_grid(False)
        self.qtgui_time_sink_x_4.enable_axis_labels(True)
        self.qtgui_time_sink_x_4.enable_control_panel(False)
        self.qtgui_time_sink_x_4.enable_stem_plot(False)


        labels = ['Signal 1', 'Signal 2', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_time_sink_x_4.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_time_sink_x_4.set_line_label(i, labels[i])
            self.qtgui_time_sink_x_4.set_line_width(i, widths[i])
            self.qtgui_time_sink_x_4.set_line_color(i, colors[i])
            self.qtgui_time_sink_x_4.set_line_style(i, styles[i])
            self.qtgui_time_sink_x_4.set_line_marker(i, markers[i])
            self.qtgui_time_sink_x_4.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_x_4_win = sip.wrapinstance(self.qtgui_time_sink_x_4.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_time_sink_x_4_win)
        self.qtgui_sink_x_0_0 = qtgui.sink_c(
            1024, #fftsize
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "Rx Signal Antenna 2", #name
            True, #plotfreq
            True, #plotwaterfall
            True, #plottime
            True, #plotconst
            None # parent
        )
        self.qtgui_sink_x_0_0.set_update_time(1.0/10)
        self._qtgui_sink_x_0_0_win = sip.wrapinstance(self.qtgui_sink_x_0_0.pyqwidget(), Qt.QWidget)

        self.qtgui_sink_x_0_0.enable_rf_freq(False)

        self.top_layout.addWidget(self._qtgui_sink_x_0_0_win)
        self.qtgui_sink_x_0 = qtgui.sink_c(
            1024, #fftsize
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "Rx Signal Antenna 1", #name
            True, #plotfreq
            True, #plotwaterfall
            True, #plottime
            True, #plotconst
            None # parent
        )
        self.qtgui_sink_x_0.set_update_time(1.0/10)
        self._qtgui_sink_x_0_win = sip.wrapinstance(self.qtgui_sink_x_0.pyqwidget(), Qt.QWidget)

        self.qtgui_sink_x_0.enable_rf_freq(False)

        self.top_layout.addWidget(self._qtgui_sink_x_0_win)
        self.qtgui_const_sink_x_0 = qtgui.const_sink_c(
            1024, #size
            "Constellation Rx Input 1", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_0.set_update_time(0.10)
        self.qtgui_const_sink_x_0.set_y_axis(-1, 1)
        self.qtgui_const_sink_x_0.set_x_axis(-1, 1)
        self.qtgui_const_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_0.enable_autoscale(False)
        self.qtgui_const_sink_x_0.enable_grid(True)
        self.qtgui_const_sink_x_0.enable_axis_labels(True)


        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "red", "red", "red",
            "red", "red", "red", "red", "red"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_0.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_0.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_0_win = sip.wrapinstance(self.qtgui_const_sink_x_0.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_const_sink_x_0_win)
        self.grass_samp_sync_0 = grass.samp_sync(int(Csampt))
        self.grass_grassc_tx_1 = grass.grassc_tx(16)
        self.grass_grassc_rx_0 = grass.grassc_rx(16)
        self.fft_vxx_0_1 = fft.fft_vcc(fft_len, True, (), True, 1)
        self.fft_vxx_0_0_0 = fft.fft_vcc(fft_len, False, (), True, 1)
        self.fft_vxx_0_0 = fft.fft_vcc(fft_len, False, (), True, 1)
        self.fft_vxx_0 = fft.fft_vcc(fft_len, True, (), True, 1)
        self.digital_ofdm_sync_sc_cfb_0 = digital.ofdm_sync_sc_cfb(fft_len, CP_len, False, 0.8)
        self.digital_ofdm_serializer_vcc_payload_0 = digital.ofdm_serializer_vcc(fft_len, occupied_carriers, '', '', 0, '', True)
        self.digital_ofdm_serializer_vcc_payload = digital.ofdm_serializer_vcc(fft_len, occupied_carriers, '', '', 0, '', True)
        self.digital_ofdm_cyclic_prefixer_0_0 = digital.ofdm_cyclic_prefixer(
            fft_len,
            fft_len + CP_len,
            rolloff,
            length_tag_key)
        self.digital_ofdm_cyclic_prefixer_0 = digital.ofdm_cyclic_prefixer(
            fft_len,
            fft_len + CP_len,
            rolloff,
            length_tag_key)
        self.digital_ofdm_carrier_allocator_cvc_0_0 = digital.ofdm_carrier_allocator_cvc( fft_len, occupied_carriers, pilot_carriers, pilot_symbols, (sync_word1,), length_tag_key, True)
        self.digital_ofdm_carrier_allocator_cvc_0 = digital.ofdm_carrier_allocator_cvc( fft_len, occupied_carriers, pilot_carriers, pilot_symbols, (sync_word1,), length_tag_key, True)
        self.digital_crc32_bb_0_0 = digital.crc32_bb(False, "tag1", True)
        self.digital_correlate_access_code_xx_ts_0 = digital.correlate_access_code_bb_ts('11100001010110101110100010010011',
          0, 'payload_len')
        self.demonstrator_crc32_check_0_0_0 = demonstrator.crc32_check(1000, (Lp+4)*2, 1)
        self.channels_channel_model_0_0 = channels.channel_model(
            noise_voltage=0.0,
            frequency_offset=0.015,
            epsilon=1.0,
            taps=[1],
            noise_seed=0,
            block_tags=False)
        self.channels_channel_model_0 = channels.channel_model(
            noise_voltage=0.0,
            frequency_offset=0.015,
            epsilon=1.0,
            taps=[1],
            noise_seed=0,
            block_tags=False)
        self.blocks_vector_to_streams_0_0 = blocks.vector_to_streams(gr.sizeof_gr_complex*1, T)
        self.blocks_vector_to_streams_0 = blocks.vector_to_streams(gr.sizeof_gr_complex*1, T)
        self.blocks_vector_to_stream_2_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_2 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_3 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_2_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_2 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_1_1 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_1_0_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_1_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_1 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_to_stream_1_0_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, T)
        self.blocks_vector_to_stream_1_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, T)
        self.blocks_vector_to_stream_1 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_vector_source_x_1 = blocks.vector_source_b([225,90,232,147,0,Lp+4,0,Lp+4], True, 1, [])
        self.blocks_unpack_k_bits_bb_0 = blocks.unpack_k_bits_bb(4)
        self.blocks_tagged_stream_to_pdu_0_0 = blocks.tagged_stream_to_pdu(blocks.byte_t, 'payload_len')
        self.blocks_tag_gate_1_0 = blocks.tag_gate(gr.sizeof_gr_complex * 1, False)
        self.blocks_tag_gate_1_0.set_single_key("")
        self.blocks_tag_gate_1 = blocks.tag_gate(gr.sizeof_gr_complex * 1, False)
        self.blocks_tag_gate_1.set_single_key("")
        self.blocks_tag_gate_0_0 = blocks.tag_gate(gr.sizeof_char * 1, False)
        self.blocks_tag_gate_0_0.set_single_key('')
        self.blocks_tag_gate_0 = blocks.tag_gate(gr.sizeof_char * 1, False)
        self.blocks_tag_gate_0.set_single_key("")
        self.blocks_streams_to_vector_0_0 = blocks.streams_to_vector(gr.sizeof_gr_complex*1, 4)
        self.blocks_streams_to_vector_0 = blocks.streams_to_vector(gr.sizeof_gr_complex*1, 4)
        self.blocks_stream_to_vector_2_1_2 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, fft_len)
        self.blocks_stream_to_vector_2_1_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, fft_len)
        self.blocks_stream_to_vector_2_1_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, fft_len)
        self.blocks_stream_to_vector_2_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, fft_len)
        self.blocks_stream_to_vector_1_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_2 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, T)
        self.blocks_stream_to_vector_0_1_2 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_1_1_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_1_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_1_0_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_1_0_0_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_1_0_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_1_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, len(occupied_carriers[0]))
        self.blocks_stream_to_vector_0_0_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, fft_len)
        self.blocks_stream_to_vector_0_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, fft_len)
        self.blocks_stream_to_vector_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, T)
        self.blocks_stream_to_tagged_stream_1_0 = blocks.stream_to_tagged_stream(gr.sizeof_gr_complex, 1, Csamp, length_tag_key)
        self.blocks_stream_to_tagged_stream_1 = blocks.stream_to_tagged_stream(gr.sizeof_gr_complex, 1, Csamp, length_tag_key)
        self.blocks_stream_to_tagged_stream_0_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, Lp, "tag1")
        self.blocks_stream_mux_2_0 = blocks.stream_mux(gr.sizeof_gr_complex*len(occupied_carriers[0]), (1, 1,1,1))
        self.blocks_stream_mux_2 = blocks.stream_mux(gr.sizeof_gr_complex*len(occupied_carriers[0]), (1, 1,1,1))
        self.blocks_stream_mux_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_stream_demux_0_1 = blocks.stream_demux(gr.sizeof_gr_complex*len(occupied_carriers[0]), (1, 1,1,1))
        self.blocks_stream_demux_0_0_0_0_0 = blocks.stream_demux(gr.sizeof_gr_complex*1, (fft_len, int(Csampt_noCP)))
        self.blocks_stream_demux_0_0_0_0 = blocks.stream_demux(gr.sizeof_gr_complex*1, (fft_len, int(Csampt_noCP)))
        self.blocks_stream_demux_0_0_0 = blocks.stream_demux(gr.sizeof_gr_complex*1, (CP_len, fft_len))
        self.blocks_stream_demux_0_0 = blocks.stream_demux(gr.sizeof_gr_complex*1, (CP_len, fft_len))
        self.blocks_stream_demux_0 = blocks.stream_demux(gr.sizeof_gr_complex*len(occupied_carriers[0]), (1, 1,1,1))
        self.blocks_repeat_0_2 = blocks.repeat(gr.sizeof_gr_complex*fft_len, T)
        self.blocks_repeat_0_1 = blocks.repeat(gr.sizeof_gr_complex*fft_len, T)
        self.blocks_repeat_0_0 = blocks.repeat(gr.sizeof_gr_complex*fft_len, T)
        self.blocks_repeat_0 = blocks.repeat(gr.sizeof_gr_complex*fft_len, T)
        self.blocks_repack_bits_bb_0_1_0 = blocks.repack_bits_bb(1, 8, 'payload_len', False, gr.GR_MSB_FIRST)
        self.blocks_packed_to_unpacked_xx_0 = blocks.packed_to_unpacked_bb(4, gr.GR_MSB_FIRST)
        self.blocks_null_sink_0_1_0 = blocks.null_sink(gr.sizeof_gr_complex*1)
        self.blocks_null_sink_0_1 = blocks.null_sink(gr.sizeof_gr_complex*1)
        self.blocks_null_sink_0_0 = blocks.null_sink(gr.sizeof_gr_complex*1)
        self.blocks_null_sink_0 = blocks.null_sink(gr.sizeof_gr_complex*1)
        self.blocks_multiply_xx_1_1 = blocks.multiply_vcc(fft_len)
        self.blocks_multiply_xx_1_0_0 = blocks.multiply_vcc(fft_len)
        self.blocks_multiply_xx_1_0 = blocks.multiply_vcc(fft_len)
        self.blocks_multiply_xx_1 = blocks.multiply_vcc(fft_len)
        self.blocks_multiply_xx_0_0 = blocks.multiply_vcc(1)
        self.blocks_multiply_xx_0 = blocks.multiply_vcc(1)
        self.blocks_multiply_const_vxx_0_1_1 = blocks.multiply_const_cc(1/fft_len)
        self.blocks_multiply_const_vxx_0_1_0 = blocks.multiply_const_cc(1/10)
        self.blocks_multiply_const_vxx_0_1 = blocks.multiply_const_cc(1/10)
        self.blocks_multiply_const_vxx_0_0_0 = blocks.multiply_const_cc(1/fft_len)
        self.blocks_multiply_const_vxx_0_0 = blocks.multiply_const_cc(np.sqrt(2/fft_len))
        self.blocks_multiply_const_vxx_0 = blocks.multiply_const_cc(np.sqrt(2/fft_len))
        self.blocks_delay_1_0_0_0 = blocks.delay(gr.sizeof_gr_complex*1, fft_len+CP_len)
        self.blocks_delay_1_0_0 = blocks.delay(gr.sizeof_gr_complex*1, fft_len+CP_len)
        self.blocks_delay_0 = blocks.delay(gr.sizeof_char*1, int(ds))
        self.blocks_char_to_float_1 = blocks.char_to_float(1, 1)
        self.blocks_add_xx_1_0_0_0 = blocks.add_vcc(1)
        self.blocks_add_xx_1_0_0 = blocks.add_vcc(1)
        self.blocks_add_xx_1 = blocks.add_vcc(1)
        self.blocks_add_xx_0_0 = blocks.add_vcc(fft_len)
        self.blocks_add_xx_0 = blocks.add_vcc(fft_len)
        self.analog_random_source_x_0_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 255, 1000000))), True)
        self.analog_noise_source_x_0_3_0_0_0 = analog.noise_source_c(analog.GR_GAUSSIAN, sigma, 0)
        self.analog_noise_source_x_0_3_0_0 = analog.noise_source_c(analog.GR_GAUSSIAN, sigma, 0)
        self.analog_noise_source_x_0_2 = analog.noise_source_c(analog.GR_GAUSSIAN, 1, 0)
        self.analog_noise_source_x_0_1 = analog.noise_source_c(analog.GR_GAUSSIAN, 1, 0)
        self.analog_noise_source_x_0_0 = analog.noise_source_c(analog.GR_GAUSSIAN, 1, 0)
        self.analog_noise_source_x_0 = analog.noise_source_c(analog.GR_GAUSSIAN, 1, 0)
        self.analog_frequency_modulator_fc_0 = analog.frequency_modulator_fc(-2.0/fft_len)
        self.analog_agc_xx_0_0_0_0 = analog.agc_cc(1e-3, 1, 1.0)
        self.analog_agc_xx_0_0_0_0.set_max_gain(65536)
        self.analog_agc_xx_0_0_0 = analog.agc_cc(1e-3, 1, 1.0)
        self.analog_agc_xx_0_0_0.set_max_gain(65536)



        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.blocks_tagged_stream_to_pdu_0_0, 'pdus'), (self.demonstrator_crc32_check_0_0_0, 'in'))
        self.connect((self.analog_agc_xx_0_0_0, 0), (self.blocks_add_xx_1, 0))
        self.connect((self.analog_agc_xx_0_0_0, 0), (self.blocks_delay_1_0_0, 0))
        self.connect((self.analog_agc_xx_0_0_0_0, 0), (self.blocks_add_xx_1, 1))
        self.connect((self.analog_agc_xx_0_0_0_0, 0), (self.blocks_delay_1_0_0_0, 0))
        self.connect((self.analog_frequency_modulator_fc_0, 0), (self.blocks_multiply_xx_0, 0))
        self.connect((self.analog_frequency_modulator_fc_0, 0), (self.blocks_multiply_xx_0_0, 0))
        self.connect((self.analog_noise_source_x_0, 0), (self.blocks_stream_to_vector_2_1, 0))
        self.connect((self.analog_noise_source_x_0_0, 0), (self.blocks_stream_to_vector_2_1_0, 0))
        self.connect((self.analog_noise_source_x_0_1, 0), (self.blocks_stream_to_vector_2_1_1, 0))
        self.connect((self.analog_noise_source_x_0_2, 0), (self.blocks_stream_to_vector_2_1_2, 0))
        self.connect((self.analog_noise_source_x_0_3_0_0, 0), (self.blocks_add_xx_1_0_0, 0))
        self.connect((self.analog_noise_source_x_0_3_0_0_0, 0), (self.blocks_add_xx_1_0_0_0, 0))
        self.connect((self.analog_random_source_x_0_0, 0), (self.blocks_stream_to_tagged_stream_0_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.fft_vxx_0_0, 0))
        self.connect((self.blocks_add_xx_0_0, 0), (self.fft_vxx_0_0_0, 0))
        self.connect((self.blocks_add_xx_1, 0), (self.digital_ofdm_sync_sc_cfb_0, 0))
        self.connect((self.blocks_add_xx_1_0_0, 0), (self.blocks_multiply_const_vxx_0_1, 0))
        self.connect((self.blocks_add_xx_1_0_0_0, 0), (self.blocks_multiply_const_vxx_0_1_0, 0))
        self.connect((self.blocks_char_to_float_1, 0), (self.qtgui_time_sink_x_4, 0))
        self.connect((self.blocks_delay_0, 0), (self.grass_samp_sync_0, 0))
        self.connect((self.blocks_delay_1_0_0, 0), (self.blocks_multiply_xx_0, 1))
        self.connect((self.blocks_delay_1_0_0_0, 0), (self.blocks_multiply_xx_0_0, 1))
        self.connect((self.blocks_multiply_const_vxx_0, 0), (self.blocks_add_xx_1_0_0, 1))
        self.connect((self.blocks_multiply_const_vxx_0_0, 0), (self.blocks_add_xx_1_0_0_0, 1))
        self.connect((self.blocks_multiply_const_vxx_0_0_0, 0), (self.grass_grassc_rx_0, 1))
        self.connect((self.blocks_multiply_const_vxx_0_1, 0), (self.channels_channel_model_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0_1, 0), (self.qtgui_time_sink_x_3, 0))
        self.connect((self.blocks_multiply_const_vxx_0_1_0, 0), (self.channels_channel_model_0_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0_1_1, 0), (self.grass_grassc_rx_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0_1_1, 0), (self.qtgui_const_sink_x_0, 0))
        self.connect((self.blocks_multiply_xx_0, 0), (self.grass_samp_sync_0, 1))
        self.connect((self.blocks_multiply_xx_0_0, 0), (self.grass_samp_sync_0, 2))
        self.connect((self.blocks_multiply_xx_1, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.blocks_multiply_xx_1_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.blocks_multiply_xx_1_0_0, 0), (self.blocks_add_xx_0_0, 0))
        self.connect((self.blocks_multiply_xx_1_1, 0), (self.blocks_add_xx_0_0, 1))
        self.connect((self.blocks_packed_to_unpacked_xx_0, 0), (self.grass_grassc_tx_1, 0))
        self.connect((self.blocks_repack_bits_bb_0_1_0, 0), (self.blocks_tagged_stream_to_pdu_0_0, 0))
        self.connect((self.blocks_repeat_0, 0), (self.blocks_multiply_xx_1_0, 0))
        self.connect((self.blocks_repeat_0_0, 0), (self.blocks_multiply_xx_1_1, 1))
        self.connect((self.blocks_repeat_0_1, 0), (self.blocks_multiply_xx_1, 0))
        self.connect((self.blocks_repeat_0_2, 0), (self.blocks_multiply_xx_1_0_0, 0))
        self.connect((self.blocks_stream_demux_0, 0), (self.blocks_vector_to_stream_1, 0))
        self.connect((self.blocks_stream_demux_0, 1), (self.blocks_vector_to_stream_1_1, 0))
        self.connect((self.blocks_stream_demux_0, 3), (self.blocks_vector_to_stream_1_1_0, 0))
        self.connect((self.blocks_stream_demux_0, 2), (self.blocks_vector_to_stream_1_2, 0))
        self.connect((self.blocks_stream_demux_0_0, 0), (self.blocks_null_sink_0, 0))
        self.connect((self.blocks_stream_demux_0_0, 1), (self.blocks_stream_demux_0_0_0_0, 0))
        self.connect((self.blocks_stream_demux_0_0_0, 0), (self.blocks_null_sink_0_0, 0))
        self.connect((self.blocks_stream_demux_0_0_0, 1), (self.blocks_stream_demux_0_0_0_0_0, 0))
        self.connect((self.blocks_stream_demux_0_0_0_0, 0), (self.blocks_null_sink_0_1, 0))
        self.connect((self.blocks_stream_demux_0_0_0_0, 1), (self.blocks_stream_to_vector_0_0, 0))
        self.connect((self.blocks_stream_demux_0_0_0_0_0, 0), (self.blocks_null_sink_0_1_0, 0))
        self.connect((self.blocks_stream_demux_0_0_0_0_0, 1), (self.blocks_stream_to_vector_0_0_0, 0))
        self.connect((self.blocks_stream_demux_0_1, 3), (self.blocks_vector_to_stream_1_1_0_0, 0))
        self.connect((self.blocks_stream_demux_0_1, 1), (self.blocks_vector_to_stream_1_1_1, 0))
        self.connect((self.blocks_stream_demux_0_1, 2), (self.blocks_vector_to_stream_1_2_0, 0))
        self.connect((self.blocks_stream_demux_0_1, 0), (self.blocks_vector_to_stream_1_3, 0))
        self.connect((self.blocks_stream_mux_0, 0), (self.blocks_packed_to_unpacked_xx_0, 0))
        self.connect((self.blocks_stream_mux_2, 0), (self.blocks_vector_to_stream_2, 0))
        self.connect((self.blocks_stream_mux_2_0, 0), (self.blocks_vector_to_stream_2_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0_0, 0), (self.digital_crc32_bb_0_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_1, 0), (self.digital_ofdm_carrier_allocator_cvc_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_1_0, 0), (self.digital_ofdm_carrier_allocator_cvc_0_0, 0))
        self.connect((self.blocks_stream_to_vector_0, 0), (self.blocks_vector_to_streams_0, 0))
        self.connect((self.blocks_stream_to_vector_0_0, 0), (self.fft_vxx_0, 0))
        self.connect((self.blocks_stream_to_vector_0_0_0, 0), (self.fft_vxx_0_1, 0))
        self.connect((self.blocks_stream_to_vector_0_1, 0), (self.blocks_stream_mux_2, 0))
        self.connect((self.blocks_stream_to_vector_0_1_0, 0), (self.blocks_stream_mux_2, 1))
        self.connect((self.blocks_stream_to_vector_0_1_0_0, 0), (self.blocks_stream_mux_2, 3))
        self.connect((self.blocks_stream_to_vector_0_1_0_0_0, 0), (self.blocks_stream_mux_2_0, 3))
        self.connect((self.blocks_stream_to_vector_0_1_0_1, 0), (self.blocks_stream_mux_2_0, 1))
        self.connect((self.blocks_stream_to_vector_0_1_1, 0), (self.blocks_stream_mux_2, 2))
        self.connect((self.blocks_stream_to_vector_0_1_1_0, 0), (self.blocks_stream_mux_2_0, 2))
        self.connect((self.blocks_stream_to_vector_0_1_2, 0), (self.blocks_stream_mux_2_0, 0))
        self.connect((self.blocks_stream_to_vector_0_2, 0), (self.blocks_vector_to_streams_0_0, 0))
        self.connect((self.blocks_stream_to_vector_1, 0), (self.blocks_stream_demux_0, 0))
        self.connect((self.blocks_stream_to_vector_1_0, 0), (self.blocks_stream_demux_0_1, 0))
        self.connect((self.blocks_stream_to_vector_2_1, 0), (self.blocks_repeat_0, 0))
        self.connect((self.blocks_stream_to_vector_2_1_0, 0), (self.blocks_repeat_0_0, 0))
        self.connect((self.blocks_stream_to_vector_2_1_1, 0), (self.blocks_repeat_0_1, 0))
        self.connect((self.blocks_stream_to_vector_2_1_2, 0), (self.blocks_repeat_0_2, 0))
        self.connect((self.blocks_streams_to_vector_0, 0), (self.blocks_vector_to_stream_1_0, 0))
        self.connect((self.blocks_streams_to_vector_0_0, 0), (self.blocks_vector_to_stream_1_0_0, 0))
        self.connect((self.blocks_tag_gate_0, 0), (self.blocks_stream_mux_0, 1))
        self.connect((self.blocks_tag_gate_0_0, 0), (self.blocks_unpack_k_bits_bb_0, 0))
        self.connect((self.blocks_tag_gate_1, 0), (self.blocks_multiply_const_vxx_0, 0))
        self.connect((self.blocks_tag_gate_1_0, 0), (self.blocks_multiply_const_vxx_0_0, 0))
        self.connect((self.blocks_unpack_k_bits_bb_0, 0), (self.digital_correlate_access_code_xx_ts_0, 0))
        self.connect((self.blocks_vector_source_x_1, 0), (self.blocks_stream_mux_0, 0))
        self.connect((self.blocks_vector_to_stream_1, 0), (self.blocks_streams_to_vector_0, 0))
        self.connect((self.blocks_vector_to_stream_1_0, 0), (self.blocks_multiply_const_vxx_0_1_1, 0))
        self.connect((self.blocks_vector_to_stream_1_0_0, 0), (self.blocks_multiply_const_vxx_0_0_0, 0))
        self.connect((self.blocks_vector_to_stream_1_1, 0), (self.blocks_streams_to_vector_0, 1))
        self.connect((self.blocks_vector_to_stream_1_1_0, 0), (self.blocks_streams_to_vector_0, 3))
        self.connect((self.blocks_vector_to_stream_1_1_0_0, 0), (self.blocks_streams_to_vector_0_0, 3))
        self.connect((self.blocks_vector_to_stream_1_1_1, 0), (self.blocks_streams_to_vector_0_0, 1))
        self.connect((self.blocks_vector_to_stream_1_2, 0), (self.blocks_streams_to_vector_0, 2))
        self.connect((self.blocks_vector_to_stream_1_2_0, 0), (self.blocks_streams_to_vector_0_0, 2))
        self.connect((self.blocks_vector_to_stream_1_3, 0), (self.blocks_streams_to_vector_0_0, 0))
        self.connect((self.blocks_vector_to_stream_2, 0), (self.blocks_stream_to_tagged_stream_1, 0))
        self.connect((self.blocks_vector_to_stream_2_0, 0), (self.blocks_stream_to_tagged_stream_1_0, 0))
        self.connect((self.blocks_vector_to_streams_0, 0), (self.blocks_stream_to_vector_0_1, 0))
        self.connect((self.blocks_vector_to_streams_0, 1), (self.blocks_stream_to_vector_0_1_0, 0))
        self.connect((self.blocks_vector_to_streams_0, 3), (self.blocks_stream_to_vector_0_1_0_0, 0))
        self.connect((self.blocks_vector_to_streams_0, 2), (self.blocks_stream_to_vector_0_1_1, 0))
        self.connect((self.blocks_vector_to_streams_0_0, 3), (self.blocks_stream_to_vector_0_1_0_0_0, 0))
        self.connect((self.blocks_vector_to_streams_0_0, 1), (self.blocks_stream_to_vector_0_1_0_1, 0))
        self.connect((self.blocks_vector_to_streams_0_0, 2), (self.blocks_stream_to_vector_0_1_1_0, 0))
        self.connect((self.blocks_vector_to_streams_0_0, 0), (self.blocks_stream_to_vector_0_1_2, 0))
        self.connect((self.channels_channel_model_0, 0), (self.uhd_usrp_sink_0, 0))
        self.connect((self.channels_channel_model_0_0, 0), (self.uhd_usrp_sink_0, 1))
        self.connect((self.digital_correlate_access_code_xx_ts_0, 0), (self.blocks_repack_bits_bb_0_1_0, 0))
        self.connect((self.digital_crc32_bb_0_0, 0), (self.blocks_tag_gate_0, 0))
        self.connect((self.digital_ofdm_carrier_allocator_cvc_0, 0), (self.blocks_multiply_xx_1_0, 1))
        self.connect((self.digital_ofdm_carrier_allocator_cvc_0, 0), (self.blocks_multiply_xx_1_0_0, 1))
        self.connect((self.digital_ofdm_carrier_allocator_cvc_0_0, 0), (self.blocks_multiply_xx_1, 1))
        self.connect((self.digital_ofdm_carrier_allocator_cvc_0_0, 0), (self.blocks_multiply_xx_1_1, 0))
        self.connect((self.digital_ofdm_cyclic_prefixer_0, 0), (self.blocks_tag_gate_1, 0))
        self.connect((self.digital_ofdm_cyclic_prefixer_0_0, 0), (self.blocks_tag_gate_1_0, 0))
        self.connect((self.digital_ofdm_serializer_vcc_payload, 0), (self.blocks_stream_to_vector_1, 0))
        self.connect((self.digital_ofdm_serializer_vcc_payload_0, 0), (self.blocks_stream_to_vector_1_0, 0))
        self.connect((self.digital_ofdm_sync_sc_cfb_0, 0), (self.analog_frequency_modulator_fc_0, 0))
        self.connect((self.digital_ofdm_sync_sc_cfb_0, 1), (self.blocks_char_to_float_1, 0))
        self.connect((self.digital_ofdm_sync_sc_cfb_0, 1), (self.blocks_delay_0, 0))
        self.connect((self.fft_vxx_0, 0), (self.digital_ofdm_serializer_vcc_payload, 0))
        self.connect((self.fft_vxx_0_0, 0), (self.digital_ofdm_cyclic_prefixer_0, 0))
        self.connect((self.fft_vxx_0_0_0, 0), (self.digital_ofdm_cyclic_prefixer_0_0, 0))
        self.connect((self.fft_vxx_0_1, 0), (self.digital_ofdm_serializer_vcc_payload_0, 0))
        self.connect((self.grass_grassc_rx_0, 0), (self.blocks_tag_gate_0_0, 0))
        self.connect((self.grass_grassc_tx_1, 0), (self.blocks_stream_to_vector_0, 0))
        self.connect((self.grass_grassc_tx_1, 1), (self.blocks_stream_to_vector_0_2, 0))
        self.connect((self.grass_samp_sync_0, 0), (self.blocks_stream_demux_0_0, 0))
        self.connect((self.grass_samp_sync_0, 1), (self.blocks_stream_demux_0_0_0, 0))
        self.connect((self.uhd_usrp_source_0, 0), (self.analog_agc_xx_0_0_0, 0))
        self.connect((self.uhd_usrp_source_0, 1), (self.analog_agc_xx_0_0_0_0, 0))
        self.connect((self.uhd_usrp_source_0, 0), (self.qtgui_sink_x_0, 0))
        self.connect((self.uhd_usrp_source_0, 1), (self.qtgui_sink_x_0_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "Grass_Rayleigh_L16_Doppler")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_Lp(self):
        return self.Lp

    def set_Lp(self, Lp):
        self.Lp = Lp
        self.set_Nbytes(self.Lp+12)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len(self.Lp)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len_pmt(self.Lp)
        self.blocks_vector_source_x_1.set_data([225,90,232,147,0,self.Lp+4,0,self.Lp+4], [])

    def get_Nbytes(self):
        return self.Nbytes

    def set_Nbytes(self, Nbytes):
        self.Nbytes = Nbytes
        self.set_Nbits(self.Nbytes*8)

    def get_R(self):
        return self.R

    def set_R(self, R):
        self.R = R
        self.set_Csamp(int(self.Nbits/self.R))

    def get_Nbits(self):
        return self.Nbits

    def set_Nbits(self, Nbits):
        self.Nbits = Nbits
        self.set_Csamp(int(self.Nbits/self.R))

    def get_K(self):
        return self.K

    def set_K(self, K):
        self.K = K
        self.set_NGrass(self.NOFDM*self.K/self.T)
        self.set_NOFDM(self.Csamp/self.K)

    def get_Csamp(self):
        return self.Csamp

    def set_Csamp(self, Csamp):
        self.Csamp = Csamp
        self.set_NOFDM(self.Csamp/self.K)
        self.blocks_stream_to_tagged_stream_1.set_packet_len(self.Csamp)
        self.blocks_stream_to_tagged_stream_1.set_packet_len_pmt(self.Csamp)
        self.blocks_stream_to_tagged_stream_1_0.set_packet_len(self.Csamp)
        self.blocks_stream_to_tagged_stream_1_0.set_packet_len_pmt(self.Csamp)

    def get_snr(self):
        return self.snr

    def set_snr(self, snr):
        self.snr = snr
        self.set_sigma2(self.ptx / (10 ** (self.snr / 10)))

    def get_ptx(self):
        return self.ptx

    def set_ptx(self, ptx):
        self.ptx = ptx
        self.set_sigma2(self.ptx / (10 ** (self.snr / 10)))

    def get_NOFDM(self):
        return self.NOFDM

    def set_NOFDM(self, NOFDM):
        self.NOFDM = NOFDM
        self.set_Csampt_noCP(self.NOFDM*(self.Kt))
        self.set_NGrass(self.NOFDM*self.K/self.T)
        self.set_NOFDMt(self.NOFDM+1)

    def get_sigma2(self):
        return self.sigma2

    def set_sigma2(self, sigma2):
        self.sigma2 = sigma2
        self.set_sigma(np.sqrt(self.sigma2))

    def get_pilot_symbols(self):
        return self.pilot_symbols

    def set_pilot_symbols(self, pilot_symbols):
        self.pilot_symbols = pilot_symbols
        self.set_header_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, header_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_header_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_payload_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, payload_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols, 1,enable_soft_output = True))
        self.set_payload_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))

    def get_pilot_carriers(self):
        return self.pilot_carriers

    def set_pilot_carriers(self, pilot_carriers):
        self.pilot_carriers = pilot_carriers
        self.set_header_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, header_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_header_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_payload_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, payload_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols, 1,enable_soft_output = True))
        self.set_payload_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))

    def get_payload_mod(self):
        return self.payload_mod

    def set_payload_mod(self, payload_mod):
        self.payload_mod = payload_mod

    def get_packet_length_tag_key(self):
        return self.packet_length_tag_key

    def set_packet_length_tag_key(self, packet_length_tag_key):
        self.packet_length_tag_key = packet_length_tag_key
        self.set_header_formatter(digital.packet_header_ofdm(self.occupied_carriers, n_syms=1, len_tag_key=self.packet_length_tag_key, frame_len_tag_key=self.length_tag_key, bits_per_header_sym=header_mod.bits_per_symbol(), bits_per_payload_sym=payload_mod.bits_per_symbol(), scramble_header=False))

    def get_occupied_carriers(self):
        return self.occupied_carriers

    def set_occupied_carriers(self, occupied_carriers):
        self.occupied_carriers = occupied_carriers
        self.set_header_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, header_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_header_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_header_formatter(digital.packet_header_ofdm(self.occupied_carriers, n_syms=1, len_tag_key=self.packet_length_tag_key, frame_len_tag_key=self.length_tag_key, bits_per_header_sym=header_mod.bits_per_symbol(), bits_per_payload_sym=payload_mod.bits_per_symbol(), scramble_header=False))
        self.set_payload_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, payload_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols, 1,enable_soft_output = True))
        self.set_payload_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))

    def get_length_tag_key(self):
        return self.length_tag_key

    def set_length_tag_key(self, length_tag_key):
        self.length_tag_key = length_tag_key
        self.set_header_formatter(digital.packet_header_ofdm(self.occupied_carriers, n_syms=1, len_tag_key=self.packet_length_tag_key, frame_len_tag_key=self.length_tag_key, bits_per_header_sym=header_mod.bits_per_symbol(), bits_per_payload_sym=payload_mod.bits_per_symbol(), scramble_header=False))

    def get_header_mod(self):
        return self.header_mod

    def set_header_mod(self, header_mod):
        self.header_mod = header_mod

    def get_fft_len(self):
        return self.fft_len

    def set_fft_len(self, fft_len):
        self.fft_len = fft_len
        self.set_header_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, header_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_header_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.set_payload_equalizer(digital.ofdm_equalizer_simpledfe(self.fft_len, payload_mod.base(), self.occupied_carriers, self.pilot_carriers, self.pilot_symbols, 1,enable_soft_output = True))
        self.set_payload_equalizer2(digital.ofdm_equalizer_static(self.fft_len, self.occupied_carriers, self.pilot_carriers, self.pilot_symbols))
        self.analog_frequency_modulator_fc_0.set_sensitivity(-2.0/self.fft_len)
        self.blocks_delay_1_0_0.set_dly(self.fft_len+self.CP_len)
        self.blocks_delay_1_0_0_0.set_dly(self.fft_len+self.CP_len)
        self.blocks_multiply_const_vxx_0.set_k(np.sqrt(2/self.fft_len))
        self.blocks_multiply_const_vxx_0_0.set_k(np.sqrt(2/self.fft_len))
        self.blocks_multiply_const_vxx_0_0_0.set_k(1/self.fft_len)
        self.blocks_multiply_const_vxx_0_1_1.set_k(1/self.fft_len)

    def get_T(self):
        return self.T

    def set_T(self, T):
        self.T = T
        self.set_NGrass(self.NOFDM*self.K/self.T)
        self.blocks_repeat_0.set_interpolation(self.T)
        self.blocks_repeat_0_0.set_interpolation(self.T)
        self.blocks_repeat_0_1.set_interpolation(self.T)
        self.blocks_repeat_0_2.set_interpolation(self.T)

    def get_NOFDMt(self):
        return self.NOFDMt

    def set_NOFDMt(self, NOFDMt):
        self.NOFDMt = NOFDMt
        self.set_Csampt(self.NOFDMt*(self.Kt+self.CP_len))

    def get_Kt(self):
        return self.Kt

    def set_Kt(self, Kt):
        self.Kt = Kt
        self.set_Csampt(self.NOFDMt*(self.Kt+self.CP_len))
        self.set_Csampt_noCP(self.NOFDM*(self.Kt))

    def get_CP_len(self):
        return self.CP_len

    def set_CP_len(self, CP_len):
        self.CP_len = CP_len
        self.set_Csampt(self.NOFDMt*(self.Kt+self.CP_len))
        self.blocks_delay_1_0_0.set_dly(self.fft_len+self.CP_len)
        self.blocks_delay_1_0_0_0.set_dly(self.fft_len+self.CP_len)

    def get_sync_word1(self):
        return self.sync_word1

    def set_sync_word1(self, sync_word1):
        self.sync_word1 = sync_word1

    def get_sigma(self):
        return self.sigma

    def set_sigma(self, sigma):
        self.sigma = sigma
        self.analog_noise_source_x_0_3_0_0.set_amplitude(self.sigma)
        self.analog_noise_source_x_0_3_0_0_0.set_amplitude(self.sigma)

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.qtgui_sink_x_0.set_frequency_range(0, self.samp_rate)
        self.qtgui_sink_x_0_0.set_frequency_range(0, self.samp_rate)
        self.qtgui_time_sink_x_3.set_samp_rate(self.samp_rate)
        self.qtgui_time_sink_x_4.set_samp_rate(self.samp_rate)
        self.uhd_usrp_sink_0.set_samp_rate(self.samp_rate)
        self.uhd_usrp_source_0.set_samp_rate(self.samp_rate)

    def get_rolloff(self):
        return self.rolloff

    def set_rolloff(self, rolloff):
        self.rolloff = rolloff

    def get_payload_equalizer2(self):
        return self.payload_equalizer2

    def set_payload_equalizer2(self, payload_equalizer2):
        self.payload_equalizer2 = payload_equalizer2

    def get_payload_equalizer(self):
        return self.payload_equalizer

    def set_payload_equalizer(self, payload_equalizer):
        self.payload_equalizer = payload_equalizer

    def get_header_formatter(self):
        return self.header_formatter

    def set_header_formatter(self, header_formatter):
        self.header_formatter = header_formatter

    def get_header_equalizer2(self):
        return self.header_equalizer2

    def set_header_equalizer2(self, header_equalizer2):
        self.header_equalizer2 = header_equalizer2

    def get_header_equalizer(self):
        return self.header_equalizer

    def set_header_equalizer(self, header_equalizer):
        self.header_equalizer = header_equalizer

    def get_gain_tx(self):
        return self.gain_tx

    def set_gain_tx(self, gain_tx):
        self.gain_tx = gain_tx
        self.uhd_usrp_sink_0.set_gain(self.gain_tx, 0)
        self.uhd_usrp_sink_0.set_gain(self.gain_tx, 1)

    def get_gain_rx(self):
        return self.gain_rx

    def set_gain_rx(self, gain_rx):
        self.gain_rx = gain_rx
        self.uhd_usrp_source_0.set_gain(self.gain_rx, 0)
        self.uhd_usrp_source_0.set_gain(self.gain_rx, 1)

    def get_freqtx(self):
        return self.freqtx

    def set_freqtx(self, freqtx):
        self.freqtx = freqtx
        self.uhd_usrp_sink_0.set_center_freq(self.freqtx, 0)
        self.uhd_usrp_sink_0.set_center_freq(self.freqtx, 1)

    def get_freqrx(self):
        return self.freqrx

    def set_freqrx(self, freqrx):
        self.freqrx = freqrx
        self.uhd_usrp_source_0.set_center_freq(self.freqrx, 0)
        self.uhd_usrp_source_0.set_center_freq(self.freqrx, 1)

    def get_ds(self):
        return self.ds

    def set_ds(self, ds):
        self.ds = ds
        self.blocks_delay_0.set_dly(int(self.ds))

    def get_NGrass(self):
        return self.NGrass

    def set_NGrass(self, NGrass):
        self.NGrass = NGrass

    def get_Csampt_noCP(self):
        return self.Csampt_noCP

    def set_Csampt_noCP(self, Csampt_noCP):
        self.Csampt_noCP = Csampt_noCP

    def get_Csampt(self):
        return self.Csampt

    def set_Csampt(self, Csampt):
        self.Csampt = Csampt




def main(top_block_cls=Grass_Rayleigh_L16_Doppler, options=None):

    if StrictVersion("4.5.0") <= StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
        style = gr.prefs().get_string('qtgui', 'style', 'raster')
        Qt.QApplication.setGraphicsSystem(style)
    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
