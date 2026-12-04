%[text] # Homework 2c – Two pendulum springs coupled by a third spring
%[text] Hooks $A = (0, 0)$ and $B = (d, 0)$; $x$ is horizontal and $y$ points **down** (along gravity). Mass $m$ at $\\mathbf r\_1 = (x\_1, y\_1)$ hangs from $A$, mass $M$ at $\\mathbf r\_2 = (x\_2, y\_2)$ hangs from $B$. The hanging springs have constant $k$, the coupling spring has constant $k\_0$, and all three have natural length $d$.
clear; close all; clc;

% Figure 1 from the homework sheet (HW2c_figure1.png must be in the same folder)
fig = figure('Position', [100 100 900 600]);
theme(fig, 'light');
image(imread('HW2c_figure1.png'));
axis image off;
%[text] **Figure 1.** The system in a general (non-equilibrium) position. Both hanging springs have stiffness $k$, the coupling spring has stiffness $k\_0$; all three have natural length $d$.
%%
%[text] ## (a) Equations of motion
%[text] Spring lengths:
%[text] $\\ell\_1 = \\sqrt{x\_1^2 + y\_1^2},\\qquad \\ell\_2 = \\sqrt{(x\_2 - d)^2 + y\_2^2},\\qquad \\ell\_0 = \\sqrt{(x\_2 - x\_1)^2 + (y\_2 - y\_1)^2}$
%[text] A spring of length $\\ell$ and natural length $d$ pulls each end towards the other with a force of magnitude $k(\\ell - d)$. In vector form:
%[text] $m\\ddot{\\mathbf r}\_1 = -k(\\ell\_1 - d)\\frac{\\mathbf r\_1 - \\mathbf r\_A}{\\ell\_1} + k\_0(\\ell\_0 - d)\\frac{\\mathbf r\_2 - \\mathbf r\_1}{\\ell\_0} + m g\\,\\hat{\\mathbf y}$
%[text] $M\\ddot{\\mathbf r}\_2 = -k(\\ell\_2 - d)\\frac{\\mathbf r\_2 - \\mathbf r\_B}{\\ell\_2} - k\_0(\\ell\_0 - d)\\frac{\\mathbf r\_2 - \\mathbf r\_1}{\\ell\_0} + M g\\,\\hat{\\mathbf y}$
%[text] In components:
%[text] $m\\ddot x\_1 = -k\\left(1 - \\frac{d}{\\ell\_1}\\right)x\_1 + k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(x\_2 - x\_1)$
%[text] $m\\ddot y\_1 = -k\\left(1 - \\frac{d}{\\ell\_1}\\right)y\_1 + k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(y\_2 - y\_1) + m g$
%[text] $M\\ddot x\_2 = -k\\left(1 - \\frac{d}{\\ell\_2}\\right)(x\_2 - d) - k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(x\_2 - x\_1)$
%[text] $M\\ddot y\_2 = -k\\left(1 - \\frac{d}{\\ell\_2}\\right)y\_2 - k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(y\_2 - y\_1) + M g$
%%
%[text] ## (b) First-order system
%[text] With the velocities $u\_j = \\dot x\_j$ and $w\_j = \\dot y\_j$, the state $\\mathbf s = (x\_1, y\_1, x\_2, y\_2, u\_1, w\_1, u\_2, w\_2)$ has 8 components:
%[text] $\\dot x\_1 = u\_1,\\quad \\dot y\_1 = w\_1,\\quad \\dot x\_2 = u\_2,\\quad \\dot y\_2 = w\_2$
%[text] $\\dot u\_1 = \\frac{1}{m}\\left[-k\\left(1 - \\frac{d}{\\ell\_1}\\right)x\_1 + k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(x\_2 - x\_1)\\right]$
%[text] $\\dot w\_1 = \\frac{1}{m}\\left[-k\\left(1 - \\frac{d}{\\ell\_1}\\right)y\_1 + k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(y\_2 - y\_1)\\right] + g$
%[text] $\\dot u\_2 = \\frac{1}{M}\\left[-k\\left(1 - \\frac{d}{\\ell\_2}\\right)(x\_2 - d) - k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(x\_2 - x\_1)\\right]$
%[text] $\\dot w\_2 = \\frac{1}{M}\\left[-k\\left(1 - \\frac{d}{\\ell\_2}\\right)y\_2 - k\_0\\left(1 - \\frac{d}{\\ell\_0}\\right)(y\_2 - y\_1)\\right] + g$
%[text] This is implemented in `rhs` at the end of the file. The system is conservative, so the total energy
%[text] $E = \\tfrac12 m|\\dot{\\mathbf r}\_1|^2 + \\tfrac12 M|\\dot{\\mathbf r}\_2|^2 + \\tfrac12 k(\\ell\_1 - d)^2 + \\tfrac12 k(\\ell\_2 - d)^2 + \\tfrac12 k\_0(\\ell\_0 - d)^2 - m g y\_1 - M g y\_2$
%[text] must stay constant, which is used below to check the numerical solution.

p.d  = 0.5;     % hook distance = natural length of every spring [m]
p.k  = 40;      % hanging springs [N/m]
p.k0 = 20;      % coupling spring [N/m]
p.m  = 0.5;     % left mass [kg]
p.M  = 1.0;     % right mass [kg]
p.g  = 9.81;    % [m/s^2]
%%
%[text] ### Equilibrium
%[text] Setting all accelerations to zero gives 4 nonlinear equations for $(x\_1, y\_1, x\_2, y\_2)$, solved with Newton's method. The starting guess has each mass straight below its hook, with the spring stretched by its own weight.
F = @(q) forces(q, p);
q = [0; p.d + p.m*p.g/p.k; p.d; p.d + p.M*p.g/p.k];
for it = 1:30
    dq = -numjac_fd(F, q) \ F(q);
    q = q + dq;
    if norm(dq) < 1e-14, break; end
end
q_eq = q;
fprintf('equilibrium (Newton, %d iterations): m at (%.4f, %.4f) m,  M at (%.4f, %.4f) m\n', it, q_eq);
fprintf('coupling spring length at equilibrium: %.4f m (natural length %.2f m)\n', ...
    norm(q_eq(3:4) - q_eq(1:2)), p.d);
%[text] Because $m \\ne M$, the heavier mass hangs lower. The coupling spring is then slightly stretched, which pulls the two masses a little towards each other.
%%
%[text] ### Motion from a displaced initial state
%[text] Mass $m$ is pulled 0.15 m to the left and mass $M$ 0.10 m down, then both are released from rest.
s0 = [q_eq + [-0.15; 0; 0; 0.10]; zeros(4,1)];
opts = odeset('RelTol', 1e-10, 'AbsTol', 1e-12);
[t, S] = ode45(@(t,s) rhs(t, s, p), [0 20], s0, opts);
E = energy(S, p);
fprintf('relative energy drift over 20 s: %.2e\n', max(abs(E - E(1)))/abs(E(1)));

fig = figure('Position', [100 100 1200 450]); theme(fig, 'light');
tiledlayout(1, 2);
nexttile; hold on; axis equal; grid on; set(gca, 'YDir', 'reverse');
plot(S(:,1), S(:,2), 'Color', [0 0.45 0.74 0.5], 'DisplayName', 'mass m');
plot(S(:,3), S(:,4), 'Color', [0.85 0.33 0.1 0.5], 'DisplayName', 'mass M');
plot([0 p.d], [0 0], 'k^', 'MarkerFaceColor', 'k', 'DisplayName', 'hooks A, B');
% configuration at t = 0
plot([0 s0(1)], [0 s0(2)], 'k-', 'HandleVisibility', 'off');
plot([p.d s0(3)], [0 s0(4)], 'k-', 'HandleVisibility', 'off');
plot([s0(1) s0(3)], [s0(2) s0(4)], 'k:', 'HandleVisibility', 'off');
plot(s0(1), s0(2), 'o', 'MarkerSize', 9, 'MarkerFaceColor', [0 0.45 0.74], 'HandleVisibility', 'off');
plot(s0(3), s0(4), 's', 'MarkerSize', 11, 'MarkerFaceColor', [0.85 0.33 0.1], 'HandleVisibility', 'off');
xlabel('x [m]'); ylabel('y [m] (down)'); axis padded;
title('Trajectories (springs drawn at t = 0)'); legend('Location', 'southoutside', 'Orientation', 'horizontal');
nexttile;
plot(t, S(:,1:4) - q_eq', 'LineWidth', 1); grid on;
xlabel('t [s]'); ylabel('displacement from equilibrium [m]');
legend('x_1', 'y_1', 'x_2', 'y_2', 'Location', 'eastoutside');
title('Coordinates vs time');
%%
%[text] ### Small oscillations: normal modes
%[text] Linearising around the equilibrium, $\\mathbf M\\,\\ddot{\\mathbf q} = -\\mathbf K\\,\\delta\\mathbf q$ with $\\mathbf M = \\mathrm{diag}(m, m, M, M)$ and $\\mathbf K = -\\partial\\mathbf F/\\partial\\mathbf q$. The angular frequencies are $\\omega = \\sqrt{\\mathrm{eig}(\\mathbf M^{-1}\\mathbf K)}$.
Mmat = diag([p.m p.m p.M p.M]);
K = -numjac_fd(F, q_eq);
[Vm, W2] = eig(Mmat\K);
[w2, order] = sort(diag(W2));
f_modes = sqrt(w2)/(2*pi);
Vm = Vm(:, order);
for j = 1:4
    v = Vm(:,j)/max(abs(Vm(:,j)));
    fprintf('mode %d: f = %.3f Hz,  shape (x1, y1, x2, y2) = %s\n', j, f_modes(j), mat2str(round(v', 2)));
end
%[text] Check: a small-amplitude run (1 mm displacements) should oscillate only at these frequencies. The peaks of its spectrum are marked against the predicted values:
s0s = [q_eq + 1e-3*[-1; 0.5; 0.3; 1]; zeros(4,1)];
Tend = 200; fs = 50;
[ts, Ss] = ode45(@(t,s) rhs(t, s, p), 0:1/fs:Tend, s0s, opts);
X = Ss(:,1:4) - q_eq';
nf = numel(ts);
P = abs(fft(X .* hann(nf))).^2;
fax = (0:nf-1)'*fs/nf;
keep = fax < 3;

fig = figure; theme(fig, 'light'); semilogy(fax(keep), sum(P(keep,:), 2), 'LineWidth', 1); hold on; grid on;
for j = 1:4
    xline(f_modes(j), '--', sprintf('mode %d', j), 'Color', [0.85 0.33 0.1]);
end
xlabel('frequency [Hz]'); ylabel('power');
title('Spectrum of small oscillations vs predicted normal modes');
%[text] The four large peaks sit exactly at the predicted mode frequencies. The much smaller peaks (about $10^{-6}$ of the main ones) are sums and differences of the mode frequencies. They come from the nonlinearity of the system, which a 1 mm amplitude does not remove completely.
%%
%[text] ## Functions
function Fq = forces(q, p)
    % net force (springs + gravity) on the two masses, q = [x1; y1; x2; y2]
    r1 = q(1:2); r2 = q(3:4);
    A = [0; 0]; B = [p.d; 0];
    l1 = norm(r1 - A); l2 = norm(r2 - B); l0 = norm(r2 - r1);
    F12 = p.k0*(1 - p.d/l0)*(r2 - r1);          % force of the coupling spring on mass 1
    F1 = -p.k*(1 - p.d/l1)*(r1 - A) + F12 + [0; p.m*p.g];
    F2 = -p.k*(1 - p.d/l2)*(r2 - B) - F12 + [0; p.M*p.g];
    Fq = [F1; F2];
end

function ds = rhs(~, s, p)
    % first-order system, s = [x1 y1 x2 y2 u1 w1 u2 w2]
    Fq = forces(s(1:4), p);
    ds = [s(5:8); Fq ./ [p.m; p.m; p.M; p.M]];
end

function E = energy(S, p)
    x1 = S(:,1); y1 = S(:,2); x2 = S(:,3); y2 = S(:,4);
    l1 = hypot(x1, y1); l2 = hypot(x2 - p.d, y2); l0 = hypot(x2 - x1, y2 - y1);
    Ekin = 0.5*p.m*(S(:,5).^2 + S(:,6).^2) + 0.5*p.M*(S(:,7).^2 + S(:,8).^2);
    Espr = 0.5*p.k*((l1 - p.d).^2 + (l2 - p.d).^2) + 0.5*p.k0*(l0 - p.d).^2;
    Egrav = -p.g*(p.m*y1 + p.M*y2);
    E = Ekin + Espr + Egrav;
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

function w = hann(n)
    % Hann window (base MATLAB has no hann() without the Signal Processing Toolbox)
    w = 0.5 - 0.5*cos(2*pi*(0:n-1)'/(n-1));
end

%[appendix]{"version":"1.0"}
%---
%[metadata:view]
%   data: {"layout":"onright"}
%---
