# Copyright 2020 Free Software Foundation, Inc.
#
# This file is part of GNU Radio
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

########################################################################
# Check if there is C++ code at all
########################################################################
if(NOT grass_sources)
    MESSAGE(STATUS "No C++ sources... skipping python bindings")
    return()
endif(NOT grass_sources)

########################################################################
# Check for pygccxml
########################################################################
GR_PYTHON_CHECK_MODULE_RAW(
    "pygccxml"
    "import pygccxml"
    PYGCCXML_FOUND
    )

include(GrPybind)

########################################################################
# Python Bindings
########################################################################

list(APPEND grass_python_files
    grassc_tx_python.cc
    grassc_rx_python.cc
    grassc_rx_golay_python.cc
    samp_sync_python.cc
    ofdm_equalizer_pass_python.cc
    header_message_python.cc python_bindings.cc)

GR_PYBIND_MAKE_OOT(grass 
   ../..
   gr::grass
   "${grass_python_files}")

install(TARGETS grass_python DESTINATION ${GR_PYTHON_DIR}/grass COMPONENT pythonapi)
