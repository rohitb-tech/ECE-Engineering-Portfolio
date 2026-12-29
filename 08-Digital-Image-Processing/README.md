[Portfolio](../README.md) · [Source](median.py) · [Run log](../13-Technical-Documentation/results.txt)

# Impulse noise removal

A seeded generator corrupts a 64×64 step edge with salt-and-pepper noise. A 3×3 mean and a 3×3 median operate on the same input. Border pixels are copied unchanged.



## Run from this folder

```sh
python median.py
```

## Verification

![Noisy edge, mean filter and median filter](comparison.png)

*Left to right — noisy input, mean filter, median filter.*

Mean absolute error was 15.287 for the noisy input, 14.928 after averaging and 0.962 after median filtering.

## Lab exercise

Open comparison.png after running the script. The PGM outputs contain the raw grayscale images. Inspect the edge and the unchanged border. Results depend on the noise model.
