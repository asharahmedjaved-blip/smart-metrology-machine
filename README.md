# Smart Metrology Machine

A bridge-type coordinate measuring machine built at NUST, Islamabad. Our four-person team received the 2024 Rector’s Gold Medal for the best mechanical engineering project.

[View the case study](https://asharahmedjaved-blip.github.io/smm.html) · [Measurements](measurements.csv) · [Analysis](analyse.py)

![Bridge assembly](bridge.jpg)

## My contribution

I co-designed the bridge and baseplate. We chose powder-coated mild steel for the 3 × 3 ft base because it was cheaper and easier to source than granite. The target working volume was 2 × 2 × 2 ft.

| Base and guides | Ball screw drive |
|---|---|
| ![Base](baseplate.jpg) | ![Drive](drive.jpg) |

Stepper motors drive the axes. Encoders track position and the team used LabVIEW to collect probe readings.

## How close was the prototype?

The [static model](static-analysis.jpg) predicted 0.0032 mm of Z deflection for a 100 × 100 mm I-beam under the modelled load. The complete machine also depends on alignment, probe motion and capture timing.

We measured a BK 17 ball screw support four times against a caliper reference of 85.89 mm. Run `python3 analyse.py` from this directory to reproduce the comparison using the Python standard library.

```text
Trial 1: +0.587 mm
Trial 2: +0.476 mm
Trial 3: +0.647 mm
Trial 4: +0.408 mm
Mean difference: +0.5295 mm
Reading range: 0.239 mm
```

All four readings exceeded the reference. The prototype missed the 0.01 mm target. Four readings on one component cannot establish accuracy throughout the working volume. A follow-up test could vary approach speed and log probe contact and encoder capture times separately.

**Source** · *Development of a Smart Metrology Machine*, NUST, May 2024, Tables 1 and 5. Ezaz Ul Haq, Muhammad Ukasha, Hafiz Abd Ur Rafay and Ashar Ahmed Javed. The script is a new analysis of the reported measurements.
