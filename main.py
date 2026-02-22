import pandas as pd
from solution import add_virtual_column


def main():
    fruits_sales = pd.DataFrame({
        "name": ["banana", "apple"],
        "quantity": [10, 3],
        "price": [10, 1]
    })

    print("Original DataFrame:")
    print(fruits_sales)

    sales_total = add_virtual_column(
        fruits_sales,
        "quantity * price",
        "price_total"
        )

    print("\nAfter adding virtual column 'quantity * price':")
    print(sales_total)


if __name__ == "__main__":
    main()
