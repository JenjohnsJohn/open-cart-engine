def set_quantity(cart, sku, quantity):
    if not sku or type(quantity) is not int or not 0 <= quantity <= 99:
        raise ValueError("invalid line")
    result = dict(cart)
    if quantity:
        result[sku] = quantity
    else:
        result.pop(sku, None)
    return result
