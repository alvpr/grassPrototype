if(NOT PKG_CONFIG_FOUND)
    INCLUDE(FindPkgConfig)
endif()
PKG_CHECK_MODULES(PC_GRASS grass)

FIND_PATH(
    GRASS_INCLUDE_DIRS
    NAMES grass/api.h
    HINTS $ENV{GRASS_DIR}/include
        ${PC_GRASS_INCLUDEDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/include
          /usr/local/include
          /usr/include
)

FIND_LIBRARY(
    GRASS_LIBRARIES
    NAMES gnuradio-grass
    HINTS $ENV{GRASS_DIR}/lib
        ${PC_GRASS_LIBDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/lib
          ${CMAKE_INSTALL_PREFIX}/lib64
          /usr/local/lib
          /usr/local/lib64
          /usr/lib
          /usr/lib64
          )

include("${CMAKE_CURRENT_LIST_DIR}/grassTarget.cmake")

INCLUDE(FindPackageHandleStandardArgs)
FIND_PACKAGE_HANDLE_STANDARD_ARGS(GRASS DEFAULT_MSG GRASS_LIBRARIES GRASS_INCLUDE_DIRS)
MARK_AS_ADVANCED(GRASS_LIBRARIES GRASS_INCLUDE_DIRS)
