# Roadtrip

Estimate fuel use and split the cost of a drive. Both versions work offline without installing extra packages.

## Run in VS Code

Open the RoadTrip folder and press Ctrl+Shift+D. Choose **Run Python calculator** or **Open website in Chrome** from the dropdown and press F5.

## Try a different trip

On the website, change the distance, fuel economy, fuel price or number of travellers. Choose **Reset example** to restore the original values.

From the RoadTrip folder, run the equivalent Python example with custom values.

```sh
python python/trip.py --distance 150 --mileage 12 --price 99.5 --people 2
```

To run all four tests, use `python -m unittest discover -s python -v`.

The calculator divides kilometres by kilometres per litre, multiplies by the price per litre, then splits the total equally. It excludes tolls and parking.

Both versions reject missing, zero, negative, non-finite and, for travellers, non-whole-number values.
