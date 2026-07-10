import sys
import os

from data.starter.pricing import member_price, add_gst, delivery_fee, loyalty_points

# member_price tests
def test_member_price_basic():
    assert member_price(1000,10) == 900.0  # 1000, 10 → 900.0

def test_member_price_zero_discount():
    assert member_price(1000,0) == 1000.0  # 1000, 0 → 1000.0

def test_member_price_full_discount():
    assert member_price(1000,100) ==0.0  # 1000, 100 → 0.0

# add_gst tests
def test_add_gst_default_rate():
    assert add_gst(1000) == 1050.0               # 1000 → 1050.0

def test_add_gst_custom_rate():
    assert add_gst(1000,18) == 1180.0       # 1000, 18 → 1180.0

# delivery_fee tests
def test_delivery_fee_above_threshold():
    assert delivery_fee(600) == 0            # 600 → 0

def test_delivery_fee_below_threshold():
    assert delivery_fee(300) == 40          # 300 → 40

def test_delivery_fee_exactly_threshold():
    assert delivery_fee(500) == 0            # 500 → 0 

#loyalty_points tests
def test_loyalty_points_basic():
    assert loyalty_points(950) == 9         # 950 → 9

def test_loyalty_points_exact_hundred():
    assert loyalty_points(100) == 1         # 100 → 1

def test_loyalty_points_below_hundred():
    assert loyalty_points(50) == 0         # 50 → 0


# Output-

# (.venv) PS D:\BookNest> $env:PYTHONPATH="." ; pytest .venv/data/starter/
# ============================================================ test session starts =============================================================
# platform win32 -- Python 3.13.1, pytest-9.1.1, pluggy-1.6.0
# rootdir: D:\BookNest
# plugins: anyio-4.14.1
# collected 11 items                                                                                                                            

# .venv\data\starter\test_pricing.py ...........                                                                                          [100%]

# ============================================================= 11 passed in 0.05s =============================================================




