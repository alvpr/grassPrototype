
#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2025 gr-grass author.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

import numpy as np
from gnuradio import gr

class grass_tx(gr.basic_block):

    def __init__(self):
        """
        codebook: np.array of shape (T=4, M=2, K)
        """
        gr.basic_block.__init__(self,
            name="grass_tx",
            in_sig = [np.uint8],
            out_sig = [np.complex64, np.complex64])

        self.codebook = np.array(
            [[[ 0.4599013+0.j, 0.8880423+0.j, 0.4599013+0.j, 0.8880423+0.j],
              [ 0.+0.j, 0.+0.j, 0.+0.j, 0.+0.j]],
             [[ 0.+0.j, 0.+0.j, 0.+0.j, 0.+0.j],
              [ 0.4599013+0.j, 0.8880423+0.j, 0.4599013+0.j, 0.8880423+0.j]],
             [[ 0.62788963+0.62788963j, 0.+0.j, -0.62788963-0.62788963j, 0.+0.j],
              [ 0.+0.j, 0.3251007+0.3251007j, 0.+0.j, -0.3251007-0.3251007j]],
             [[ 0.+0.j, -0.3251007-0.3251007j, 0.+0.j, 0.3251007+0.3251007j],
              [ 0.62788963+0.62788963j, 0.+0.j, -0.62788963-0.62788963j, 0.+0.j]]],
            dtype=np.complex64
        )

        self.T, self.M, self.K = self.codebook.shape

        print(self.codebook)
        print(self.T, self.M, self.K)

    # forecast() removed as it's not appropriate for gr.basic_block

    def general_work(self, input_items, output_items):
        in0 = input_items[0]
        out0 = output_items[0]
        out1 = output_items[1]

        num_inputs = len(in0)
        max_outputs = min(len(out0), len(out1)) // self.T
        num_symbols = min(num_inputs, max_outputs)

        for i in range(num_symbols):
            sym_idx = int(in0[i])
            if sym_idx >= self.K:
                raise ValueError(f"Symbol index {sym_idx} out of bounds for K={self.K}")

            matrix = self.codebook[:, :, sym_idx]
            out0[i * self.T:(i + 1) * self.T] = matrix[:, 0]
            out1[i * self.T:(i + 1) * self.T] = matrix[:, 1]

        self.consume(0, num_symbols)
        return num_symbols * self.T