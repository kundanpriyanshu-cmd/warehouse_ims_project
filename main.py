
print("Name - Priyanshu kundan")
print("GUID - 26SSSE3020044")
print("Student-mail - Priyanshu.26SSSE3020044@galgotiasuniversity.ac.in")


from warehouse_core import TechItem, FreshItem, sanitize_int, get_warehouse_api_key


def main():
    print("=== Warehouse Inventory Management System ===")
    print("API Key Status:", get_warehouse_api_key())

    item1 = TechItem(sku="TECH-101", name="Wireless Router", price=2500.0, rack="A1-R2", stock=10)
    item2 = TechItem(sku="tech-101", name="Wireless Router (Batch 2)", price=2500.0, rack="A1-R3", stock=5)
    item3 = FreshItem(sku="FRSH-205", name="Organic Apples Crate", price=800.0, rack="C2-R1", stock=20)

    inventory = [item1, item3]

    # Polymorphic storage fee calculation
    print("\n--- 3-Day Storage Fees ---")
    for item in inventory:
        print(f"{item.sku} | {item.name} | Rack: {item.loc} | Fee: Rs. {item.calc_fee(days=3):.2f}")

    # Equality check (__eq__ by SKU)
    print("\n--- SKU Equality Check ---")
    print("item1 == item2 (same SKU):", item1 == item2)
    print("item1 == item3 (different SKU):", item1 == item3)

    # Dispatch & invariant validation test
    print("\n--- Dispatch Test ---")
    qty = sanitize_int("3", "dispatch quantity")
    item1.dispatch(qty)
    print(f"Dispatched {qty} units of {item1.sku}. Remaining stock: {item1.stock}")

    try:
        item1.dispatch(50)
    except ValueError as err:
        print("Blocked invalid dispatch:", err)


if __name__ == "__main__":
    main()