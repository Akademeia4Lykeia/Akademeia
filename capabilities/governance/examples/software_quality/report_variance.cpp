#include <initializer_list>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>

namespace {
enum class Use { deviation, variance };

/**
 * @brief Format one requested quantity from a supplied variance.
 * @param variance Small finite nonnegative population variance in u².
 * @param use Select standard deviation or unchanged variance.
 * @return An owned label and value in u or u² respectively.
 * @throws std::domain_error For nonfinite or negative input in either use.
 * @note No external I/O. Uses double precision under normal IEEE semantics.
 */
std::string report(double variance, Use use) {
    if (!std::isfinite(variance)) {
        throw std::domain_error("nonfinite variance");
    }
    if (variance < 0) {
        throw std::domain_error("negative variance");
    }
    std::ostringstream output;
    output << std::setprecision(std::numeric_limits<double>::max_digits10);
    if (use == Use::deviation) {
        output << "standard deviation " << std::sqrt(variance) << " u";
    } else {
        output << "variance " << variance << " u²";
    }
    return output.str();
}
}  // namespace

/**
 * @brief Check both uses of each embedded variance in u².
 * @return Zero on agreement, one on disagreement or output failure.
 * @note Writes predictions and observations to stdout. Unexpected exceptions
 *       terminate the demonstration. Requires infinity and quiet NaN.
 */
int main() {
    struct Case {
        double input;
        const char* deviation;
        const char* variance;
    };
    constexpr auto invalid = "rejected (nonfinite variance)";
    constexpr auto negative = "rejected (negative variance)";
    constexpr Case cases[] = {
        {9, "standard deviation 3 u", "variance 9 u²"},
        {16, "standard deviation 4 u", "variance 16 u²"},
        {0, "standard deviation 0 u", "variance 0 u²"},
        {1, "standard deviation 1 u", "variance 1 u²"},
        {-1, negative, negative},
        {std::numeric_limits<double>::quiet_NaN(), invalid, invalid},
        {std::numeric_limits<double>::infinity(), invalid, invalid}
    };
    for (const auto& item : cases) {
        for (const auto use : {Use::deviation, Use::variance}) {
            const bool convert = use == Use::deviation;
            const auto expected = convert ? item.deviation : item.variance;
            std::string actual;
            try {
                actual = report(item.input, use);
            } catch (const std::domain_error& error) {
                actual = std::string("rejected (") + error.what() + ")";
            }
            std::cout << item.input << " u² | request "
                      << (convert ? "standard deviation" : "variance")
                      << " | expected " << expected << " | actual " << actual
                      << std::endl;
            if (!std::cout || actual != expected) {
                return 1;
            }
        }
    }
    return 0;
}
