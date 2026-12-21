# Fourier epicycles drawing approximation

desmos drawing tool

## Features

- **Freehand drawing**
- **Image backgrounds.** Drag an image from files onto the window to trace over
- **Desmos export.** Press `D` to print the drawing as a parametric equation you can paste into desmos
- **RGB circles**
---

<img width="800" height="600" alt="DFT-DrawingDemo" src="https://github.com/user-attachments/assets/df856519-7939-4459-b91d-9ec4434e7b59" />

<sub> click and hold to draw after dropping your optional image </sub>

<img width="800" height="600" alt="DFT-BananaDemo" src="https://github.com/user-attachments/assets/8f955726-acff-407e-b63f-23353c7f0887" />

<sub> epicycles approximate traced curve </sub>

<img width="800" height="600" alt="image" src="https://github.com/user-attachments/assets/b28e6122-176f-45ec-b593-5a51033e4247" />

<sub> after copying the equation to the clipboard by pressing 'D' in the program, paste into desmos (color not included) </sub>

<img width="800" height="600" alt="image" src="https://github.com/user-attachments/assets/f9ac3913-80d2-4580-a734-b12c9c29c53a" />

<sub> layering multiple equations lets you create more sophisticated drawings </sub>

## Boring Math

Each drawn point $(x_n, y_n)$ converts to the complex number $z_n = x_n + i y_n$ at time $t_n = 2\pi n/N$.

By Euler's formula, $c\,e^{ikt}$ is a point spinning around a circle:
- radius $|c|$
- starting angle $\arg(c)$
- $k$ turns per cycle

A chain of circles from tip to tail is their sum:

$$
\text{tip}(t) = \sum_m c_m e^{imt}
$$


Now we want to choose the $c_m$ part so that the tip passes through every point $z_n = \sum_m c_m e^{imt_n}$.

Solving for $c_k$ we multiply both sides by $e^{-ikt_n}$ and average over all $n$:

$$
\frac{1}{N}\sum_n z_n e^{-ikt_n} = \sum_m c_m \frac{1}{N}\sum_n e^{i(m-k)t_n}
$$

The important thing to note here is that the inner average $\frac{1}{N}\sum_n e^{i(m-k)t_n}$ on the right hand side is either 1 or 0, depending on whether m is equal to k:

- **If m = k:** every term is $e^0 = 1$, so the average is 1.
- **If m ≠ k:** it's a finite geometric series with ratio $r = e^{i(m-k)2\pi/N}$, so the sum is $\frac{1 - r^N}{1 - r}$. Since $r^N = e^{i(m-k)2\pi} = 1$, the numerator is 0, and the whole sum is 0. (Geometrically, you can think about this as if the terms are N points spaced evenly around a circle)

Every circle except circle k drops out, leaving

$$
c_k = \frac{1}{N}\sum_{n=0}^{N-1} z_n\, e^{-ikt_n}
$$

Essentially, multiplying by $e^{-ikt}$ stops circle $k$ from spinning, and every other circle averages out to zero.

## Important observation

The epicycles start performing terribly the more disconnected your lines are:

<img width="800" height="600" alt="DFT-LineDemo" src="https://github.com/user-attachments/assets/6e5a5237-5156-4b69-878e-d9408a7184dd" />

Near a sharp jump/discontinuity, the approximated curve overshoots before wobbling closer to a more accurate line in the middle. In fact, the curve overshoots by about 9% of the jump distance near the discontinuity. (Gibbs phenomenon)

## Note

Copy to clipboard probably doesn't work on Mac/Linux
