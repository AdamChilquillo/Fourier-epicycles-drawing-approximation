# Fourier epicycles drawing approximation

Spinning circles + calculus = desmos drawing tool

## Features

- **Freehand drawing.**
- **Image backgrounds.** Drag an image onto the window to trace over
- **Desmos export.** Press `D` to print the drawing as a parametric equation you can paste into desmos
- **RGB**
  
<img width="795" height="598" alt="DFT-BananaDemo" src="https://github.com/user-attachments/assets/8f955726-acff-407e-b63f-23353c7f0887" />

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
