cmake_minimum_required(VERSION 3.10)
project(Lab6_OpenCV)

set(CMAKE_CXX_STANDARD 17)

find_package(OpenCV REQUIRED)
include_directories(include ${OpenCV_INCLUDE_DIRS})

add_executable(lab6_app 
    src/main.cpp 
    src/CameraProvider.cpp 
    src/FrameProcessor.cpp 
    src/KeyProcessor.cpp
)

target_link_libraries(lab6_app ${OpenCV_LIBS})
