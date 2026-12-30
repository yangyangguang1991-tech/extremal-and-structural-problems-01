// Common C++17 headers and binary streaming support for the catalogue searches.
#pragma once
#ifdef NDEBUG
#error These searches require assertions.
#endif
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <chrono>
#include <climits>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <sstream>
#include <string>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
inline void binary_output() {
#ifdef _WIN32
  if (_setmode(_fileno(stdout), _O_BINARY) < 0)
    std::abort();
  if (_setmode(_fileno(stdin), _O_BINARY) < 0)
    std::abort();
#endif
}
