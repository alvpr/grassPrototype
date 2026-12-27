% Figure 1. Phase drift under Rayleigh fading, equation (4).
% Run this script in MATLAB R2020b or later. Each trial sends one T-slot block.
rng(2026,'twister')
folder = fileparts(mfilename('fullpath'));
N = 2;
snrDB = 0:2:26;
batch = 10000;
minBlocks = 1e5;  % Keep the high-SER portions of the curves smooth.
targetErrors = 500;
maxBlocks = 5e7;  % At SER = 1e-6 this gives about 50 errors on average.

% The caption and text specify L=4 for the circles. The PDF legend says
% L=2 in error. Set sizes(1) to 2 to explore the two-point constellation.
sizes = [4 16];
thetaDeg = [0 10 15 20];
SER = nan(numel(sizes),numel(thetaDeg),numel(snrDB));
errors = zeros(size(SER));
blocks = zeros(size(SER));

for a = 1:numel(sizes)
    L = sizes(a);
    data = load(fullfile(folder,sprintf('C_T4_M2_L%d.mat',L)));
    C = data.(sprintf('Cg%d',L));
    [T,M,~] = size(C);
    % Stack the conjugate transposes of all candidate codewords.
    D = reshape(permute(conj(C),[2 3 1]),M*L,T);
    for b = 1:numel(thetaDeg)
        fprintf('L = %d, phase increment = %g degrees\n',L,thetaDeg(b))
        phase = exp(1i*(0:T-1)'*deg2rad(thetaDeg(b)));
        for s = 1:numel(snrDB)
            rho = 10^(snrDB(s)/10);
            n = 0;
            err = 0;
            while n < maxBlocks && (n < minBlocks || err < targetErrors)
                B = min(batch,maxBlocks-n);
                tx = randi(L,1,B);
                H = (randn(M,N,B) + 1i*randn(M,N,B))/sqrt(2);
                W = (randn(T,N,B) + 1i*randn(T,N,B))/sqrt(2);
                % Multiplying each time slot by its phase applies F to XH.
                Y = sqrt(T/M)*phase.*pagemtimes(C(:,:,tx),H) + W/sqrt(rho);

                % Noncoherent decision: maximize ||C_l^H Y||_F^2 over l.
                Z = reshape(D*reshape(Y,T,[]),M,L,N,B);
                metric = reshape(sum(abs(Z).^2,[1 3]),L,B);
                [~,rx] = max(metric,[],1);
                err = err + nnz(rx ~= tx);
                n = n + B;
            end
            blocks(a,b,s) = n;
            errors(a,b,s) = err;
            SER(a,b,s) = err/n;
            % Stop once the curve is well below the displayed range.
            if err/n < 3e-7 && n >= 1e7
                break
            end
        end
    end
end

figure('Color','w')
colors = 'rbmg';
markers = 'ov';
set(gca,'YScale','log')
hold on
for a = 1:numel(sizes)
    plot(nan,nan,['k--' markers(a)],'DisplayName',sprintf('L = %d',sizes(a)))
end
for b = 1:numel(thetaDeg)
    plot(nan,nan,[colors(b) '--'],'DisplayName', ...
        sprintf('\\theta_d = %g^\\circ',thetaDeg(b)))
    for a = 1:numel(sizes)
        y = squeeze(SER(a,b,:));
        y(y==0) = NaN;  % Zero observed errors have no log coordinate.
        plot(snrDB,y,[colors(b) '--' markers(a)],'HandleVisibility','off')
    end
end
grid on
grid minor
xlim([0 25])
ylim([1e-6 1])
xlabel('SNR (dB)')
ylabel('SER')
title('T = 4, M = N = 2')
legend('Location','southwest')
hold off
