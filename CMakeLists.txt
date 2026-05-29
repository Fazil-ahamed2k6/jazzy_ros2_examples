cmake_minimum_required(VERSION 3.8)
project(ros2_examples)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)

set(dependencies
  rclcpp
  rclpy
  std_msgs
)

include_directories(
  include
)

# Add executable (C++ publisher)
# add_executable(minimal_cpp_publisher src/minimal_cpp_publisher.cpp)
# ament_target_dependencies(minimal_cpp_publisher ${dependencies})

# Add executable (C++ subscriber)
# add_executable(minimal_cpp_subscriber src/minimal_cpp_subscriber.cpp)
# ament_target_dependencies(minimal_cpp_subscriber ${dependencies})

install(
  DIRECTORY ros2_examples script
  DESTINATION share/${PROJECT_NAME}
)

install(
  DIRECTORY include/
  DESTINATION include
)

# Install C++ executables
# install(
#   TARGETS
#   minimal_cpp_publisher
#   minimal_cpp_subscriber
#   DESTINATION lib/${PROJECT_NAME}
# )

# Install Python modules for import
ament_python_install_package(${PROJECT_NAME})

# Add this section to install Python scripts
install(
  PROGRAMS
  ros2_examples/py_minimal_publisher.py
  ros2_examples/py_minimal_subscriber.py
  DESTINATION lib/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)

  # The following line skips the linter which checks for copyrights
  # Comment the line when a copyright and license is added
  # to all source files
  set(ament_cmake_copyright_FOUND TRUE)

  # The following line skips cpplint
  # Comment the line when this package is in a git repo and
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)

  ament_lint_auto_find_test_dependencies()
endif()

ament_export_include_directories(include)

ament_package()