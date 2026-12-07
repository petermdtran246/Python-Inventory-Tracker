from collections import UserDict


class Inventory(UserDict):
    def __init__(self):
        super().__init__()

    def __setitem__(self, item, qty):
        if qty < 0:
            raise ValueError("Quantity cannot be negative.")
        item = item.strip().lower()
        self.data[item] = qty

    def __getitem__(self, item):
        item = item.strip().lower()
        return self.data.get(item, 0)

    def __delitem__(self, item):
        item = item.strip().lower()
        if item in self.data:
            del self.data[item]
        else:
            raise KeyError(f"Item '{item}' is not found.")

    def __contains__(self, item):
        item = item.strip().lower()
        return item in self.data and self.data[item] > 0

    def update_stock(self, item, qty):
        current_qty = self[item]
        new_qty = current_qty + qty
        self[item] = new_qty


if __name__ == "__main__":
    inv = Inventory()

    # 1. Test __setitem__
    inv["Apple"] = 1000
    inv["Orange"] = 2000
    inv["Banana"] = 3000
    inv["Grapes"] = 500
    assert inv.data["apple"] == 1000

    try:
        inv["Kiwi"] = -10
        assert False, "Expected ValueError for negative quantity"
    except ValueError:
        pass
    print("Test __setitem__ passed!")

    # 2. Test __getitem__
    assert inv["  APPLE  "] == 1000
    assert inv["mango"] == 0
    print("Test __getitem__ passed!")

    # 3. Test __contains__
    assert "  APPLE  " in inv
    assert "mango" not in inv
    inv["Peach"] = 0
    assert "peach" not in inv
    print("Test __contains__ passed!")

    # 4. Test __delitem__
    del inv["  APPLE  "]
    assert "apple" not in inv
    assert inv["apple"] == 0

    try:
        del inv["mango"]
        assert False, "Expected KeyError when deleting missing item"
    except KeyError:
        pass
    print("Test __delitem__ passed!")

    # 5. Test update_stock
    inv.update_stock("  ORANGE  ", 500)      # Add to existing item
    assert inv["orange"] == 2500

    inv.update_stock("orange", -300)         # Deduct from existing item
    assert inv["orange"] == 2200

    inv.update_stock("Watermelon", 150)      # Add brand-new item
    assert inv["watermelon"] == 150

    try:
        inv.update_stock("watermelon", -200) # Exceed available stock
        assert False, "Expected ValueError when stock drops below zero"
    except ValueError:
        pass
    print("Test update_stock passed! All tests succeeded.")