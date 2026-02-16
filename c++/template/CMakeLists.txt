# CMake build : global project (kind of solution)

# At LEAST 3.9 but newer is better
cmake_minimum_required(VERSION 3.28.3)

# Assign a name to the global project
project(cmake_cpp_template)

# Set the version of C/C++
set(CMAKE_CXX_STANDARD 23)

# Indicate the subdirectories that are to be used
add_subdirectory(app)
