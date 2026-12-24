cmake_minimum_required(VERSION 3.24)
project(x3gps VERSION 0.3.2.1 LANGUAGES CXX) # the release workflow checks a release branch against this

add_library(x3gps SHARED src/x3gps.cpp src/menu.cpp)
target_include_directories(x3gps PRIVATE vendor)
target_compile_features(x3gps PRIVATE cxx_std_20)
target_compile_options(x3gps PRIVATE /W4 /permissive- /utf-8)
target_compile_definitions(x3gps PRIVATE _CRT_SECURE_NO_WARNINGS UNICODE _UNICODE X3GPS_VERSION="${PROJECT_VERSION}")
target_link_libraries(x3gps PRIVATE psapi user32 gdi32)
# Static runtime: the DLL is dropped into larp's mods folder on its own.
set_target_properties(x3gps PROPERTIES PREFIX "" OUTPUT_NAME "x3GPS" SUFFIX ".dll"
    MSVC_RUNTIME_LIBRARY "MultiThreaded$<$<CONFIG:Debug>:Debug>")

# The arrows' line geometry, checked without the game: ctest -C Release in the build folder.
enable_testing()
add_executable(arrows_test tests/arrows_test.cpp)
target_include_directories(arrows_test PRIVATE src)
target_compile_features(arrows_test PRIVATE cxx_std_20)
target_compile_options(arrows_test PRIVATE /W4 /permissive- /utf-8 /wd4505) # 4505: the parts of arrows.inc it does not call
target_compile_definitions(arrows_test PRIVATE _CRT_SECURE_NO_WARNINGS UNICODE _UNICODE)
add_test(NAME arrows COMMAND arrows_test)
