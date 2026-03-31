def calculate_summary(entries):
    # Handle empty case
    if not entries:
        return {
            "total_earnings": 0,
            "total_orders": 0,
            "average_order": 0
        }

    # Calculate total
    total = sum(entry.get("amount", 0) for entry in entries)

    # Count orders
    count = len(entries)

    # Average
    avg = total / count if count > 0 else 0

    return {
        "total_earnings": round(total, 2),
        "total_orders": count,
        "average_order": round(avg, 2)
    }