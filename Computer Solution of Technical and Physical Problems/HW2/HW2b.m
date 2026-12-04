%[text] # Homework 2b – Hanging chain of masses and springs in three dimensions
%[text] $N$ masses $m$, $N$ springs with constant $k$ and natural length $a = L/N$. Coordinates: $P$ is the origin, $x$ and $y$ are horizontal, $z$ points **down** (along gravity). Position of mass $i$: $\\mathbf r\_i = (x\_i, y\_i, z\_i)$, and $\\mathbf r\_0 = P = (0,0,0)$.
clear; close all; clc;

% Figure 1 from the homework sheet (HW2b_figure1.png must be in the same folder)
fig = figure('Position', [100 100 900 470]);
theme(fig, 'light');
image(imread('HW2b_figure1.png'));
axis image off;
%[text] **Figure 1.** Left: the chain moves in space; the $z$ axis points downward, and the position of a mass is $(x\_i, y\_i, z\_i)$. Right: the end is held at distance $L$ from $P$, at angle $\\pi/4$ to the vertical. The $x$ axis is chosen so that the held end lies in the plane $y = 0$; part (d) asks you to show that the whole chain then settles into this plane.
%%
%[text] ## (a) Equations of motion
%[text] Spring $i$ connects mass $i-1$ and mass $i$ ($i = 1 \\dots N$):
%[text] $\\mathbf d\_i = \\mathbf r\_i - \\mathbf r\_{i-1},\\quad \\ell\_i = |\\mathbf d\_i| = \\sqrt{(x\_i-x\_{i-1})^2 + (y\_i-y\_{i-1})^2 + (z\_i-z\_{i-1})^2},\\quad T\_i = k(\\ell\_i - a)$
%[text] It is convenient to write $T\_i\\mathbf e\_i = T\_i\\mathbf d\_i/\\ell\_i = \\kappa\_i\\mathbf d\_i$ with $\\kappa\_i = k\\left(1 - \\frac{a}{\\ell\_i}\\right)$. For $i = 1 \\dots N$, with $\\kappa\_{N+1} = 0$:
%[text] $m\\ddot{\\mathbf r}\_i = -\\kappa\_i(\\mathbf r\_i - \\mathbf r\_{i-1}) + \\kappa\_{i+1}(\\mathbf r\_{i+1} - \\mathbf r\_i) + m g\\,\\hat{\\mathbf z} - \\gamma\\dot{\\mathbf r}\_i$
%[text] In components:
%[text] $m\\ddot x\_i = -\\kappa\_i(x\_i - x\_{i-1}) + \\kappa\_{i+1}(x\_{i+1} - x\_i) - \\gamma\\dot x\_i$
%[text] $m\\ddot y\_i = -\\kappa\_i(y\_i - y\_{i-1}) + \\kappa\_{i+1}(y\_{i+1} - y\_i) - \\gamma\\dot y\_i$
%[text] $m\\ddot z\_i = -\\kappa\_i(z\_i - z\_{i-1}) + \\kappa\_{i+1}(z\_{i+1} - z\_i) + m g - \\gamma\\dot z\_i$
%%
%[text] ## (b) First-order system
%[text] With the velocities $\\mathbf v\_i = \\dot{\\mathbf r}\_i$, the state $\\mathbf s = (\\mathbf r\_1..\\mathbf r\_N, \\mathbf v\_1..\\mathbf v\_N)$ has $6N$ components:
%[text] $\\dot{\\mathbf r}\_i = \\mathbf v\_i$
%[text] $\\dot{\\mathbf v}\_i = \\frac{1}{m}\\left[-\\kappa\_i(\\mathbf r\_i - \\mathbf r\_{i-1}) + \\kappa\_{i+1}(\\mathbf r\_{i+1} - \\mathbf r\_i)\\right] + g\\,\\hat{\\mathbf z} - \\frac{\\gamma}{m}\\mathbf v\_i,\\qquad i = 1 \\dots N$
%[text] This is implemented in `chain_rhs` at the end of the file and integrated with `ode45`.

N     = 10;        % number of masses
L     = 1.0;       % unstretched chain length [m]
m     = 0.05;      % mass of one bead [kg]
k     = 500;       % spring constant [N/m]
g     = 9.81;      % [m/s^2]
gamma = 0.2;       % drag coefficient [kg/s]
a     = L/N;       % natural length of one spring
DIM   = 3;
opts  = odeset('RelTol', 1e-7, 'AbsTol', 1e-9);
%%
%[text] ### Check: free chain swinging in 3D
%[text] The chain starts horizontal along $x$ and the masses get a sideways velocity in $y$ (growing linearly along the chain), so it swings in all three directions. Damping makes it settle into the vertical free-hanging state, where $z\_i = \\sum\_{j\\le i}\\left(a + (N-j+1)mg/k\\right)$.
R0 = [(1:N)'*a, zeros(N,1), zeros(N,1)];
V0 = [zeros(N,1), (1:N)'/N * 2.0, zeros(N,1)];     % up to 2 m/s in y
s0 = [R0(:); V0(:)];
[t, S] = ode45(@(t,s) chain_rhs(t, s, N, DIM, m, k, a, g, gamma, false), [0 20], s0, opts);

fig = figure; theme(fig, 'light'); hold on; grid on; axis equal; view(35, 20);
set(gca, 'ZDir', 'reverse');
snap = [0 0.2 0.4 0.6 0.8 1.0 1.3 20];
cols = [lines(numel(snap)-1); 0 0 0];   % last snapshot (final hanging state) in black
for q = 1:numel(snap)
    [~, idx] = min(abs(t - snap(q)));
    R = reshape(S(idx, 1:N*DIM), N, DIM);
    plot3([0; R(:,1)], [0; R(:,2)], [0; R(:,3)], '-o', 'Color', cols(q,:), ...
        'MarkerSize', 4, 'DisplayName', sprintf('t = %.1f s', t(idx)));
end
plot3(0, 0, 0, 'k^', 'MarkerFaceColor', 'k', 'HandleVisibility', 'off');
xlabel('x [m]'); ylabel('y [m]'); zlabel('z [m] (down)');
title('Free chain swinging in 3D'); legend('Location', 'eastoutside');

R_end   = reshape(S(end, 1:N*DIM), N, DIM);
z_exact = cumsum(a + (N - (1:N)' + 1)*m*g/k);
fprintf('free hanging: max horizontal offset = %.2e m,  max |z_sim - z_exact| = %.2e m\n', ...
    max(vecnorm(R_end(:,1:2), 2, 2)), max(abs(R_end(:,3) - z_exact)));
%%
%[text] ## (c) Steady state with the last mass held fixed
%[text] Choose the $x$ axis so that the held end lies in the plane $y = 0$: $\\mathbf r\_N = (L\\sin\\frac{\\pi}{4},\\ 0,\\ L\\cos\\frac{\\pi}{4})$. In equilibrium all velocities and accelerations vanish, so for the free masses $i = 1 \\dots N-1$:
%[text] $0 = -\\kappa\_i(x\_i - x\_{i-1}) + \\kappa\_{i+1}(x\_{i+1} - x\_i)$
%[text] $0 = -\\kappa\_i(y\_i - y\_{i-1}) + \\kappa\_{i+1}(y\_{i+1} - y\_i)$
%[text] $0 = -\\kappa\_i(z\_i - z\_{i-1}) + \\kappa\_{i+1}(z\_{i+1} - z\_i) + m g$
%[text] with $\\kappa\_i = k(1 - a/\\ell\_i)$, $\\mathbf r\_0 = \\mathbf 0$ and $\\mathbf r\_N$ given. These are $3(N-1)$ nonlinear equations for the $3(N-1)$ unknown coordinates. The holding force is $\\mathbf F\_{hold} = \\kappa\_N(\\mathbf r\_N - \\mathbf r\_{N-1}) - m g\\,\\hat{\\mathbf z}$.
%[text] To solve them, deliberately start **out of the plane**: the initial chain bulges sideways in $y$. The damped motion with mass $N$ fixed is integrated until the chain stops moving, and Newton's method is then applied to the equations above.
theta = pi/4;
RN = L*[sin(theta), 0, cos(theta)];
s_par = (1:N)'/N;
R0 = s_par * RN;                                   % straight line P -> N
R0(:,2) = 0.3*sin(pi*s_par);                       % bulge out of the plane y = 0
s0 = [R0(:); zeros(N*DIM,1)];
[t, S] = ode45(@(t,s) chain_rhs(t, s, N, DIM, m, k, a, g, gamma, true), [0 30], s0, opts);
R_relax = reshape(S(end, 1:N*DIM), N, DIM);

F3 = @(z) equilibrium_residual(z, RN, N, DIM, m, k, a, g);
[R_eq, it] = newton_chain(F3, R_relax, N, DIM, RN);
fprintf('3D Newton: %d iterations, |residual| = %.2e N\n', it, norm(F3(reshape(R_eq(1:N-1,:), [], 1))));

[T, E] = spring_tensions(R_eq, k, a);
F_hold = T(N)*E(N,:) - m*g*[0 0 1];
fprintf('holding force: F = (%.3f, %.3f, %.3f) N, |F| = %.3f N\n', F_hold, norm(F_hold));
disp(array2table([(1:N)', R_eq, T], 'VariableNames', ["i", "x [m]", "y [m]", "z [m]", "T_i [N]"]))
%%
%[text] ## (d) The steady state lies in the vertical plane through $P$ and the held end
%[text] **Proof.** Take the $y$ equations of (c), $\\kappa\_{i+1}(y\_{i+1} - y\_i) = \\kappa\_i(y\_i - y\_{i-1})$ for $i = 1 \\dots N-1$. They say that the quantity
%[text] $H\_y = \\kappa\_i(y\_i - y\_{i-1})$
%[text] (the $y$ component of the tension in spring $i$) is the **same for every spring** $i = 1 \\dots N$. Therefore $y\_i - y\_{i-1} = H\_y/\\kappa\_i$, and summing over all springs:
%[text] $y\_N - y\_0 = H\_y\\sum\_{i=1}^{N}\\frac{1}{\\kappa\_i}$
%[text] Both ends are in the plane: $y\_0 = 0$ (point $P$) and $y\_N = 0$ (held end), so the left side is zero. Every spring is under tension ($T\_i \\gt 0$, so $\\ell\_i \\gt a$ and $\\kappa\_i \\gt 0$), so the sum is strictly positive. Hence $H\_y = 0$, so $y\_i - y\_{i-1} = 0$ for every $i$, and therefore $y\_i = 0$ for all masses. $\\blacksquare$
%[text] The $y$ equations then hold identically. The $x$ and $z$ equations are exactly the planar equations of HW2a (with $z$ in place of $y$), so the 3D problem reduces to the planar one. (The same argument applied to $x$ shows that the horizontal tension component $H\_x = \\kappa\_i(x\_i - x\_{i-1})$ is the same along the whole chain.)
%[text] **Numerical check.** The chain started 0.3 m out of the plane; its largest $|y|$ decays to zero during the relaxation, and the 3D equilibrium matches the planar (2D) solution:
yabs = max(abs(S(:, (N*1+1):(N*2))), [], 2);    % max |y_i| over the chain
fprintf('max |y_i| at t = 0: %.3f m,  in the 3D equilibrium: %.2e m\n', yabs(1), max(abs(R_eq(:,2))));
fprintf('minimum spring tension: %.3f N  (> 0, so every kappa_i > 0)\n', min(T));

% planar problem (HW2a) with the same parameters, solved with the same functions
RN2 = RN([1 3]);
F2  = @(z) equilibrium_residual(z, RN2, N, 2, m, k, a, g);
R2  = newton_chain(F2, R_relax(:, [1 3]), N, 2, RN2);
fprintf('max |(x,z)_3D - (x,y)_planar| = %.2e m\n', max(abs(R_eq(:, [1 3]) - R2), [], 'all'));

fig = figure('Position', [100 100 1100 420]); theme(fig, 'light');
tiledlayout(1, 2);
nexttile;
semilogy(t, yabs, 'LineWidth', 1.5); grid on;
xlabel('t [s]'); ylabel('max_i |y_i| [m]');
title('Out-of-plane displacement dies out');
nexttile; hold on; grid on; axis equal; view(25, 20);
set(gca, 'ZDir', 'reverse');
plot3([0; R0(:,1)], [0; R0(:,2)], [0; R0(:,3)], '--o', 'Color', [0.6 0.6 0.6], 'DisplayName', 'start (out of plane)');
plot3([0; R_eq(:,1)], [0; R_eq(:,2)], [0; R_eq(:,3)], 'b-o', 'MarkerFaceColor', 'b', 'DisplayName', 'equilibrium');
plot3(RN(1), RN(2), RN(3), 'rs', 'MarkerSize', 10, 'LineWidth', 2, 'DisplayName', 'held mass N');
[Xp, Zp] = meshgrid([-0.05 0.8], [0 0.8]);
surf(Xp, zeros(size(Xp)), Zp, 'FaceAlpha', 0.1, 'EdgeColor', 'none', 'FaceColor', [0.5 0.5 0.5], 'DisplayName', 'plane y = 0');
xlabel('x [m]'); ylabel('y [m]'); zlabel('z [m] (down)');
title('Equilibrium lies in the plane y = 0'); legend('Location', 'northeast');
%%
%[text] ## Functions
function ds = chain_rhs(~, s, N, dim, m, k, a, g, gamma, fixLast)
    % first-order system: s = [R(:); V(:)], R and V are N x dim
    R = reshape(s(1:N*dim), N, dim);
    V = reshape(s(N*dim+1:end), N, dim);
    A = spring_force(R, k, a)/m - gamma/m*V;
    A(:, end) = A(:, end) + g;          % gravity along the last axis (down)
    if fixLast
        A(N, :) = 0;                    % held mass does not move (V(N,:) stays 0)
    end
    ds = [V(:); A(:)];
end

function F = spring_force(R, k, a)
    % net spring force on every mass; row i of R is r_i, r_0 = P = origin
    D   = diff([zeros(1, size(R,2)); R]);       % d_i = r_i - r_{i-1}
    len = vecnorm(D, 2, 2);
    TE  = k*(len - a)./len .* D;                % kappa_i * d_i = T_i * e_i
    F   = -TE + [TE(2:end, :); zeros(1, size(R,2))];
end

function [T, E] = spring_tensions(R, k, a)
    D = diff([zeros(1, size(R,2)); R]);
    len = vecnorm(D, 2, 2);
    T = k*(len - a);
    E = D./len;
end

function res = equilibrium_residual(z, RN, N, dim, m, k, a, g)
    % force balance on masses 1..N-1 with mass N fixed at RN
    R = [reshape(z, N-1, dim); RN];
    Fs = spring_force(R, k, a);
    Fs(:, end) = Fs(:, end) + m*g;
    res = reshape(Fs(1:N-1, :), [], 1);
end

function [R, it] = newton_chain(F, Rguess, N, dim, RN)
    % Newton's method with a finite-difference Jacobian
    z = reshape(Rguess(1:N-1, :), [], 1);
    for it = 1:30
        dz = -numjac_fd(F, z) \ F(z);
        z = z + dz;
        if norm(dz) < 1e-13, break; end
    end
    R = [reshape(z, N-1, dim); RN];
end

function J = numjac_fd(F, z)
    % central-difference Jacobian
    n = numel(z); f0 = F(z);
    J = zeros(numel(f0), n);
    h = 1e-7;
    for j = 1:n
        e = zeros(n,1); e(j) = h;
        J(:, j) = (F(z + e) - F(z - e))/(2*h);
    end
end

%[appendix]{"version":"1.0"}
%---
%[metadata:view]
%   data: {"layout":"onright"}
%---
