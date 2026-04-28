"""
Basic tests for Streamlit app
"""
import pytest


def test_import():
    """Test that main modules can be imported"""
    try:
        import streamlit
        import yfinance
        import pandas
        import requests
    except ImportError as e:
        pytest.fail(f"Failed to import required module: {e}")


def test_trading_strategy():
    """Test trading strategy calculations"""
    price = 100
    buy = round(price * 0.97, 2)
    tp = round(price * 1.08, 2)
    sl = round(price * 0.93, 2)
    
    assert buy == 97.0, f"Buy price calculation failed: {buy}"
    assert tp == 108.0, f"Take profit calculation failed: {tp}"
    assert sl == 93.0, f"Stop loss calculation failed: {sl}"
    assert sl < buy < price < tp, "Price levels not in correct order"


if __name__ == "__main__":
    test_import()
    test_trading_strategy()
    print("✅ All tests passed!")
