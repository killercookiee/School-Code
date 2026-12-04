%% Task 6 - Eddy-current signal calibration with wafers of known resistivity
% sigma_sh = W / rho  (sheet conductance, S)  -- "1/(Resistivity/Thickness)"
% V_eddy   = (Vdc - V_background) * 2000/3
clear; clc; close all;

%% ---- Measured data (from lab_notes.m) ----------------------------------
Vbg   = 1.206;                                   % background Vdc (V)
Vmin  = [1.210 1.209 1.210 1.217 1.249];          % Vdc min (V)
Vmax  = [1.210 1.210 1.212 1.220 1.253];          % Vdc max (V)
rho   = [20.62 13.79 6.28 3.28 0.701];            % resistivity (Ohm cm)
W_um  = [346.68 266.74 249.62 273.79 250.58];     % thickness (um)

subtractBackground = true;   % set false to use raw Vdc
gain     = 2000/3;           % V_eddy = Vdc * 2000/3
Vres     = 0.5e-3;           % half of the 1 mV display digit (V)
polyOrd  = 2;                % polynomial order of the fit

%% ---- Calculations -------------------------------------------------------
Vdc  = (Vmin + Vmax)/2;                          % mean reading (V)
dVdc = max((Vmax - Vmin)/2, Vres);               % reading uncertainty (V)

if subtractBackground
    Vdc = Vdc - Vbg;
end
Veddy  = Vdc  * gain;
dVeddy = dVdc * gain;

W     = W_um * 1e-4;                             % um -> cm
sigma = W ./ rho;                                % sheet conductance (S)
sigma_mS = sigma * 1e3;

T = table((1:numel(rho))', Vdc', dVdc', Veddy', dVeddy', rho', W_um', sigma_mS', ...
    'VariableNames', {'Wafer','Vdc_V','dVdc_V','Veddy','dVeddy', ...
                      'rho_Ohmcm','W_um','sigma_sh_mS'});
disp(T)

%% ---- Polynomial fit: sigma_sh(V_eddy) ------------------------------------
[p, S] = polyfit(Veddy, sigma_mS, polyOrd);
[~, delta] = polyval(p, Veddy, S);               % 1-sigma prediction band at data
dp = sqrt(diag(inv(S.R)*inv(S.R)') * S.normr^2 / S.df)';   % coefficient std. errors

sigma_fit = polyval(p, Veddy);
R2 = 1 - sum((sigma_mS - sigma_fit).^2) / sum((sigma_mS - mean(sigma_mS)).^2);

fprintf('\nsigma_sh(V_eddy) [mS] = ');
for k = 1:numel(p)
    fprintf('(%+.4g ± %.2g)·V^%d ', p(k), dp(k), numel(p)-k);
end
fprintf('\nR^2 = %.5f\n', R2);

%% ---- Plot ----------------------------------------------------------------
Vfine = linspace(0, max(Veddy)*1.05, 300);
[sfine, dfine] = polyval(p, Vfine, S);

figure('Color','w'); hold on; box on; grid on;
fill([Vfine fliplr(Vfine)], [sfine+dfine fliplr(sfine-dfine)], [0.85 0.9 1], ...
     'EdgeColor','none', 'DisplayName','1\sigma prediction band');
plot(Vfine, sfine, 'b-', 'LineWidth', 1.5, ...
     'DisplayName', sprintf('order-%d polynomial fit (R^2 = %.4f)', polyOrd, R2));
errorbar(Veddy, sigma_mS, [], [], dVeddy, dVeddy, 'ko', ...
     'MarkerFaceColor','k', 'LineWidth', 1, 'DisplayName','calibration wafers');
text(Veddy, sigma_mS, "  " + string(1:numel(rho)), 'VerticalAlignment','top');

if subtractBackground
    xlabel('V_{eddy} = (V_{dc} - V_{bg})\cdot2000/3');
else
    xlabel('V_{eddy} = V_{dc}\cdot2000/3');
end
ylabel('\sigma_{sh} = W/\rho  (mS)');
title('Task 6: eddy-current signal calibration');
legend('Location','northwest');

exportgraphics(gcf, 'task6_calibration.png', 'Resolution', 300);

% Calibration function for later tasks (V_eddy -> sigma_sh in mS)
sigmaFromVeddy = @(V) polyval(p, V);
save('task6_calibration.mat', 'p', 'S', 'sigmaFromVeddy', 'T', 'Vbg', 'gain', 'subtractBackground');
