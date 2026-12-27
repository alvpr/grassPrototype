#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2025 gr-grass author.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2025 gr-grass author.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

import numpy as np
from gnuradio import gr

class grass_rx(gr.basic_block):

    def __init__(self):
        """
        codebook: np.array of shape (T=4, M=2, K)
        """
        gr.basic_block.__init__(self,
            name="grass_rx",
            in_sig=[np.complex64, np.complex64],
            out_sig=[np.uint8])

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

    def general_work(self, input_items, output_items):
        in0 = input_items[0]
        in1 = input_items[1]
        out = output_items[0]

        num_available = min(len(in0), len(in1))
        num_blocks = num_available // self.T
        max_output = len(out)
        num_decode = min(num_blocks, max_output)

        for i in range(num_decode):
            start = i * self.T
            Y = np.stack((in0[start:start+self.T], in1[start:start+self.T]), axis=1)  # Shape: (T, 2)
            Y_H = Y.conj().T

            best_idx = 0
            best_score = -np.inf

            for n in range(self.K):
                Cn = self.codebook[:, :, n]   # Shape (T, 2)
                CnH = Cn.conj().T
                score = np.real(np.trace(Y_H @ Cn @ CnH @ Y))
                if score > best_score:
                    best_score = score
                    best_idx = n

            out[i] = best_idx

        self.consume(0, num_decode * self.T)
        self.consume(1, num_decode * self.T)
        return num_decode

    