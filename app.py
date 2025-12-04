import streamlit as st
from product import Electronics, Grocery, Clothing
from inventory_manager import InventoryManager
from datetime import datetime

# Initialize InventoryManager
inventory_manager = InventoryManager("inventory.json")

# Add some demo products if inventory is empty
if not inventory_manager.list_all_products():
    try:
        inventory_manager.add_product(Electronics("E001", "Laptop", 1200.00, 10, "Dell", 12))
        inventory_manager.add_product(Electronics("E002", "Mouse", 25.00, 50, "Logitech", 6))
        inventory_manager.add_product(Grocery("G001", "Milk", 3.50, 20, "2025-12-31"))
        inventory_manager.add_product(Grocery("G002", "Bread", 2.00, 15, "2025-12-10"))
        inventory_manager.add_product(Clothing("C001", "T-Shirt", 20.00, 30, "M", "Cotton"))
        inventory_manager.add_product(Clothing("C002", "Jeans", 50.00, 25, "L", "Denim"))
        st.sidebar.success("Demo products added to empty inventory!")
    except ValueError as e:
        st.sidebar.error(f"Error adding demo products: {e}")

st.set_page_config(layout="wide")

def display_inventory():
    st.header("Current Inventory")
    products = inventory_manager.list_all_products()
    if not products:
        st.info("Inventory is empty. Add some products!")
        return

    product_data = [product.to_dict() for product in products]
    
    # Display products in a DataFrame
    st.dataframe(product_data, use_container_width=True)

    st.subheader("Inventory Summary")
    total_value = inventory_manager.calculate_total_value()
    st.metric("Total Inventory Value", f"${total_value:,.2f}")

    low_stock_products = inventory_manager.get_low_stock_products()
    if low_stock_products:
        st.warning("🚨 Low Stock Alerts 🚨")
        for product in low_stock_products:
            st.write(f"- {product.name} (ID: {product.product_id}) - Quantity: {product.quantity}")
    else:
        st.success("All products are well-stocked!")

def add_product():
    st.header("Add New Product")

    product_type = st.radio("Select Product Type", ("Electronics", "Grocery", "Clothing"))

    with st.form("add_product_form"):
        product_id = st.text_input("Product ID")
        name = st.text_input("Name")
        price = st.number_input("Price", min_value=0.01, format="%.2f")
        quantity = st.number_input("Quantity", min_value=1, format="%d")

        if product_type == "Electronics":
            brand = st.text_input("Brand")
            warranty_period = st.number_input("Warranty Period (months)", min_value=1, format="%d")
        elif product_type == "Grocery":
            expiry_date_str = st.date_input("Expiry Date", min_value=datetime.today()).strftime('%Y-%m-%d')
        elif product_type == "Clothing":
            size = st.text_input("Size (e.g., S, M, L, XL)")
            material = st.text_input("Material (e.g., Cotton, Polyester)")
        
        submitted = st.form_submit_button("Add Product")

        if submitted:
            try:
                if product_type == "Electronics":
                    product = Electronics(product_id, name, price, quantity, brand, warranty_period)
                elif product_type == "Grocery":
                    product = Grocery(product_id, name, price, quantity, expiry_date_str)
                elif product_type == "Clothing":
                    product = Clothing(product_id, name, price, quantity, size, material)
                
                inventory_manager.add_product(product)
                st.success(f"Added {name} to inventory!")
            except ValueError as e:
                st.error(f"Error adding product: {e}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")

def sell_product():
    st.header("Sell Product")
    with st.form("sell_product_form"):
        product_id = st.text_input("Product ID to Sell")
        quantity_to_sell = st.number_input("Quantity to Sell", min_value=1, format="%d")
        submitted = st.form_submit_button("Sell")

        if submitted:
            try:
                inventory_manager.sell_product(product_id, quantity_to_sell)
                st.success(f"Sold {quantity_to_sell} units of product ID {product_id}.")
            except ValueError as e:
                st.error(f"Error selling product: {e}")

def restock_product():
    st.header("Restock Product")
    with st.form("restock_product_form"):
        product_id = st.text_input("Product ID to Restock")
        quantity_to_restock = st.number_input("Quantity to Restock", min_value=1, format="%d")
        submitted = st.form_submit_button("Restock")

        if submitted:
            try:
                inventory_manager.restock_product(product_id, quantity_to_restock)
                st.success(f"Restocked {quantity_to_restock} units of product ID {product_id}.")
            except ValueError as e:
                st.error(f"Error restocking product: {e}")

def search_products():
    st.header("Search Products")
    search_term = st.text_input("Enter product name or ID to search")
    product_type_filter = st.selectbox("Filter by Type", ["All", "Electronics", "Grocery", "Clothing"])

    if search_term or product_type_filter != "All":
        found_products = []
        for product in inventory_manager.list_all_products():
            matches_search = search_term.lower() in product.name.lower() or search_term.lower() == product.product_id.lower()
            matches_type = (product_type_filter == "All") or (product.to_dict()["type"] == product_type_filter)
            
            if matches_search and matches_type:
                found_products.append(product.to_dict())
        
        if found_products:
            st.dataframe(found_products, use_container_width=True)
        else:
            st.info("No products found matching your criteria.")
    else:
        st.info("Enter a search term or select a filter to find products.")


def remove_expired_products_ui():
    st.header("Remove Expired Products")
    st.warning("This action will permanently remove all expired grocery items.")
    if st.button("Remove Expired Items"):
        try:
            removed_ids = inventory_manager.remove_expired_products()
            if removed_ids:
                st.success(f"Removed {len(removed_ids)} expired product(s): {', '.join(removed_ids)}")
            else:
                st.info("No expired grocery products found.")
        except Exception as e:
            st.error(f"Error removing expired products: {e}")

def save_inventory_ui():
    st.header("Save Inventory")
    st.info("Inventory is automatically saved after every modification. You can manually trigger a save here if needed.")
    if st.button("Manually Save Inventory"):
        try:
            inventory_manager.save_inventory()
            st.success("Inventory manually saved!")
        except Exception as e:
            st.error(f"Error saving inventory: {e}")


# Sidebar navigation
st.sidebar.title("Navigation")
menu_selection = st.sidebar.radio(
    "Go to",
    ["View Inventory", "Add Product", "Sell Product", "Restock Product", "Search Products", "Remove Expired Products", "Save Inventory"]
)

# Display selected page
if menu_selection == "View Inventory":
    display_inventory()
elif menu_selection == "Add Product":
    add_product()
elif menu_selection == "Sell Product":
    sell_product()
elif menu_selection == "Restock Product":
    restock_product()
elif menu_selection == "Search Products":
    search_products()
elif menu_selection == "Remove Expired Products":
    remove_expired_products_ui()
elif menu_selection == "Save Inventory":
    save_inventory_ui()