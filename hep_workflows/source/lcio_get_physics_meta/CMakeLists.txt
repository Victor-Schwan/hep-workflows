cmake_minimum_required(VERSION 3.16)
project(lcio_get_physics_meta LANGUAGES CXX)

find_package(LCIO REQUIRED)

add_executable(lcio_get_physics_meta src/lcio_get_physics_meta.cc)
target_link_libraries(lcio_get_physics_meta PRIVATE LCIO::lcio)

# installs into hep_workflows/bin, which setup.sh adds to PATH
if(CMAKE_INSTALL_PREFIX_INITIALIZED_TO_DEFAULT)
    set(CMAKE_INSTALL_PREFIX "${PROJECT_SOURCE_DIR}/../.." CACHE PATH "" FORCE)
endif()
install(TARGETS lcio_get_physics_meta DESTINATION bin)
