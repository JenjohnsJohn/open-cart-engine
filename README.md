# open-cart-engine

Set cart quantities without double-counting retried updates.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `set_quantity({}, "tea", 2)` from app.py. Reapplying the same update gives the same cart. Set the quantity to zero to remove the item.

## Limitations

Returns a new dictionary for a single cart. Prices, stock and concurrent updates are separate concerns.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
