payments = {}
def make_payment(order_id, amount, idempotency_key):
    # Check whether this payment was already processed
    if idempotency_key in payments:
        print("Existing payment found")
        return payments[idempotency_key]
 
    # Simulate payment processing
    result = {
        "order_id": order_id,
        "amount": amount,
        "status": "SUCCESS"
    }
 
    # Store payment result
    payments[idempotency_key] = result
 
    return result
 
key = "ORDER123_PAYMENT"
 
print(make_payment("ORDER123", 5000, key))
 
# Retry with the same key
print(make_payment("ORDER123", 5000, key))
