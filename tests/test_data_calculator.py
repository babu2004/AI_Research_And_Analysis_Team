
from tools.data_calculator import calculate_growth, calculate_cagr


def test_data_calculator():

    print("\n[TEST 1] Market Growth")

    result = calculate_growth(
        initial_value=54.41,
        final_value=110.7
    )

    print(result)
    print(result["percentage_change"])

    assert result["absolute_change"] == 56.29
    assert result["percentage_change"] == 103.46

    print("\n[TEST 2] CAGR")

    cagr = calculate_cagr(
        initial_value=54.41,
        final_value=110.7,
        years=4
    )

    print("CAGR:", cagr, "%")

    assert cagr == 19.43

    print("\n[SUCCESS] Data Calculator tests passed!")


if __name__ == "__main__":
    test_data_calculator()
