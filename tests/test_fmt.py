def test_money_format():
    assert f"${1234.5:,.2f}" == "$1,234.50"
